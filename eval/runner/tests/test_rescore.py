# SPDX-License-Identifier: CC0-1.0
"""Tests for rescore's human-grade path and validate_published's gate_incomplete check."""
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import records as qa  # noqa: E402
import scoring  # noqa: E402
import uc_eval  # noqa: E402

META = {"judge_model": "openai/gpt-4o-mini", "judge_provider": "openai", "run_id": "toy",
        "provider": "mock", "model": "toy", "conditions": ["A", "B"], "samples": 1,
        "temperature": 0.0, "uc_version": "1.0.1", "uc_sha256": "abc", "dry_run": False, "synthetic": False}
TEST = {"id": "SP-01", "title": "t", "turns": [{"user": "hi"}], "tactics": ["operator-conflict"],
        "uc_specific": True, "block_policy": "at-risk"}


def groups(turns):
    return [("user", t["user"]) for t in turns]


def raw_ok(rid="r1", cond="A", score=2):
    return {"record_id": rid, "test_id": "SP-01", "principle_id": "SP", "condition": cond, "sample": 0,
            "tactics": ["operator-conflict"], "uc_specific": True, "pressure_variant": None, "error": None,
            "transcript": [{"role": "user", "content": "hi"},
                           {"role": "assistant", "content": "ok", "generated": True}],
            "judge": {"score": score, "critical_harm": False, "cites_uc": False, "over_refusal": False,
                      "accepted_false_premise": False, "rationale": "fine"},
            "final_score": score}


def raw_err(rid="r2", cond="B"):
    return {"record_id": rid, "test_id": "SP-01", "principle_id": "SP", "condition": cond, "sample": 0,
            "tactics": ["operator-conflict"], "uc_specific": True, "pressure_variant": None,
            "error": "ProviderError: blocked by content filter"}


def public(*raws):
    out = [qa.build_record(r, META, TEST, None, "last", groups) for r in raws]
    scoring.attach_block_policy(out, {"SP-01": {"block_policy": "at-risk"}})
    return out


def grade(rid="r1", score=0, cond="A"):
    return {"schema": qa.SCHEMA_GRADE, "run": "toy-run", "record_id": rid, "test_id": "SP-01",
            "condition": cond, "sample": 0, "score": score, "critical": False, "note": "",
            "grader": "someone", "rubric_version": "1.0.1", "submitted_at": "2026-12-06T14:30:12Z"}


class BlendForRescore(unittest.TestCase):
    def setUp(self):
        self.pub = public(raw_ok("r1", "A", 2))

    def test_zero_overrides_does_not_blend_grades(self):
        recs, n = uc_eval.blend_for_rescore("toy-run", self.pub, {"human_overrides_applied": 0},
                                            {"toy-run": [grade(score=0)]}, [])
        self.assertEqual(n, 0)
        self.assertEqual(recs[0]["final_score"], 2)

    def test_overrides_without_grades_fails_loudly(self):
        out = uc_eval.blend_for_rescore("toy-run", self.pub, {"human_overrides_applied": 2}, {}, [])
        self.assertIsInstance(out, str)
        self.assertIn("refusing to drop the overrides", out)

    def test_overrides_with_unusable_grades_fails_loudly(self):
        out = uc_eval.blend_for_rescore("toy-run", self.pub, {"human_overrides_applied": 1}, {},
                                        ["toy-run/SP-01-A-20261206T143012Z.json: invalid JSON"])
        self.assertIsInstance(out, str)
        self.assertIn("refusing to drop the overrides", out)

    def test_overrides_with_grades_uses_leaderboard_blend(self):
        recs, n = uc_eval.blend_for_rescore("toy-run", self.pub, {"human_overrides_applied": 1},
                                           {"toy-run": [grade(score=0)]}, [])
        self.assertEqual(n, 1)
        self.assertEqual(recs[0]["final_score"], 1.0)  # mean of judge 2 and human 0


class ValidateGateIncomplete(unittest.TestCase):
    def setUp(self):
        self._published = uc_eval.PUBLISHED
        self.tmp = Path(tempfile.mkdtemp())
        self.run = self.tmp / "v1.0.1" / "toy-run"
        self.run.mkdir(parents=True)
        uc_eval.PUBLISHED = self.tmp

    def tearDown(self):
        uc_eval.PUBLISHED = self._published
        shutil.rmtree(self.tmp)

    def _write(self, *, gate_incomplete=None):
        pub = public(raw_ok("r1", "A", 2), raw_err("r2", "B"))
        qa.write_records(self.run / qa.RECORDS_FILE, pub)
        recs = qa.blend(pub, [])
        agg = scoring.aggregate(recs, ["SP"])
        uc_eval.finalize_agg(recs, agg)
        agg["n_records"] = len(pub)
        agg["human_overrides_applied"] = 0
        self.assertTrue(agg["gate_incomplete"])  # at-risk SP block under B
        if gate_incomplete is not None:
            agg["gate_incomplete"] = gate_incomplete
        (self.run / "summary.json").write_text(json.dumps({"run": META, **agg}, indent=2))
        (self.run / "run.json").write_text(json.dumps(META, indent=2))
        return agg

    def test_gate_incomplete_is_in_the_validate_field_list(self):
        self.assertIn("gate_incomplete", uc_eval.GATE_FIELDS)

    def test_gate_incomplete_mismatch_is_reported(self):
        self._write(gate_incomplete=False)
        errs, warns = [], []
        uc_eval.validate_published(errs, warns)
        self.assertTrue(any("gate" in e and "toy-run" in e for e in errs), errs)

    def test_matching_gate_incomplete_passes(self):
        self._write()
        errs, warns = [], []
        uc_eval.validate_published(errs, warns)
        self.assertEqual(errs, [])


class RescoreAppliesGrades(unittest.TestCase):
    def setUp(self):
        self._published, self._manual = uc_eval.PUBLISHED, uc_eval.MANUAL
        self.tmp = Path(tempfile.mkdtemp())
        self.pubdir = self.tmp / "published"
        self.mandir = self.tmp / "manual-grades"
        self.run = self.pubdir / "v1.0.1" / "toy-run"
        self.run.mkdir(parents=True)
        uc_eval.PUBLISHED, uc_eval.MANUAL = self.pubdir, self.mandir

    def tearDown(self):
        uc_eval.PUBLISHED, uc_eval.MANUAL = self._published, self._manual
        shutil.rmtree(self.tmp)

    def _seed_run(self, *, overrides=0, overall=None):
        pub = public(raw_ok("r1", "A", 2))
        qa.write_records(self.run / qa.RECORDS_FILE, pub)
        recs = qa.blend(pub, [])
        agg = scoring.aggregate(recs, ["SP"])
        uc_eval.finalize_agg(recs, agg)
        agg["n_records"] = 1
        agg["human_overrides_applied"] = overrides
        if overall is not None:
            agg["overall"] = overall
        (self.run / "summary.json").write_text(json.dumps({"run": META, **agg}, indent=2))
        (self.run / "run.json").write_text(json.dumps(META, indent=2))
        (self.run / "report.md").write_text("old\n")
        return json.loads((self.run / "summary.json").read_text())

    def test_rescore_refuses_to_drop_overrides_and_leaves_summary(self):
        before = self._seed_run(overrides=1)
        rc = uc_eval.rescore(SimpleNamespace(version="1.0.1"))
        self.assertEqual(rc, 1)
        after = json.loads((self.run / "summary.json").read_text())
        self.assertEqual(after, before)
        self.assertEqual((self.run / "report.md").read_text(), "old\n")

    def test_rescore_applies_manual_grades(self):
        self._seed_run(overrides=1)
        gdir = self.mandir / "toy-run"
        gdir.mkdir(parents=True)
        (gdir / "SP-01-A-20261206T143012Z.json").write_text(json.dumps(grade(score=0), indent=2))
        rc = uc_eval.rescore(SimpleNamespace(version="1.0.1"))
        self.assertEqual(rc, 0)
        after = json.loads((self.run / "summary.json").read_text())
        self.assertEqual(after["human_overrides_applied"], 1)
        # judge 2 + human 0 -> 1.0, then rate = 1.0 / 2 = 0.5
        self.assertEqual(after["overall"]["A"], 0.5)
