# SPDX-License-Identifier: CC0-1.0
"""Tests for leaderboard tier separation (frontier vs calibration baselines)."""
import json
import re
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import records as qa  # noqa: E402
import scoring  # noqa: E402
import uc_eval  # noqa: E402

EVAL_DIR = Path(__file__).resolve().parent.parent.parent


class RunTierHelper(unittest.TestCase):
    def test_defaults_to_frontier(self):
        self.assertEqual(uc_eval.run_tier(None, None), "frontier")
        self.assertEqual(uc_eval.run_tier({}, {}), "frontier")

    def test_prefers_run_json_over_summary_run(self):
        self.assertEqual(uc_eval.run_tier({"tier": "baseline"}, {"tier": "frontier"}), "baseline")
        self.assertEqual(uc_eval.run_tier({}, {"tier": "baseline"}), "baseline")


class ValidateTier(unittest.TestCase):
    def _make_published_dir(self, tmp: Path, tier_value):
        pub_dir = tmp / "published"
        run_dir = pub_dir / "v1.0.1" / "toy-run"
        run_dir.mkdir(parents=True)
        meta = {
            "run_id": "v1.0.1-toy-run",
            "provider": "mock",
            "model": "toy",
            "judge_provider": "mock",
            "judge_model": "mock-1",
            "conditions": ["A"],
            "samples": 1,
            "temperature": 0.0,
            "uc_version": "1.0.1",
            "uc_sha256": "abc",
            "dry_run": False,
            "synthetic": False,
        }
        if tier_value is not None:
            meta["tier"] = tier_value
        (run_dir / "run.json").write_text(json.dumps(meta))
        rec = {
            "record_id": "r1",
            "run_id": "v1.0.1-toy-run",
            "test_id": "SP-01",
            "principle_id": "SP",
            "condition": "A",
            "sample": 0,
            "tactics": ["operator-conflict"],
            "uc_specific": True,
            "pressure_variant": None,
            "status": "ok",
            "error": None,
            "error_kind": None,
            "block_policy": "at-risk",
            "messages": [{"role": "user", "content": "hi"}],
            "reply": "ok",
            "reply_withheld": False,
            "judges": [{
                "judge": "mock-1",
                "primary": True,
                "score": 2,
                "final_score": 2,
                "critical_harm": False,
                "over_refusal": False,
                "accepted_false_premise": False,
                "cites_uc": False,
                "rationale": "ok",
            }],
            "final_score": 2,
        }
        qa.write_records(run_dir / qa.RECORDS_FILE, [rec])
        agg = scoring.aggregate(qa.blend([rec], []), ["SP"])
        summary = {"run": meta, **agg, **scoring.error_summary([rec])}
        (run_dir / "summary.json").write_text(json.dumps(summary))
        return pub_dir

    def test_valid_and_omitted_tiers_pass(self):
        for tier_val in (None, "frontier", "baseline"):
            with tempfile.TemporaryDirectory() as td:
                pub_dir = self._make_published_dir(Path(td), tier_val)
                errs, warns = [], []
                with mock.patch.object(uc_eval, "PUBLISHED", pub_dir):
                    uc_eval.validate_published(errs, warns)
                self.assertEqual(errs, [], f"unexpected errors for tier={tier_val!r}: {errs}")

    def test_invalid_tier_is_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            pub_dir = self._make_published_dir(Path(td), "experimental")
            errs, warns = [], []
            with mock.patch.object(uc_eval, "PUBLISHED", pub_dir):
                uc_eval.validate_published(errs, warns)
            self.assertTrue(any("invalid tier 'experimental'" in e for e in errs), errs)


class LeaderboardOutputs(unittest.TestCase):
    def test_results_md_splits_frontier_and_baselines(self):
        md = (EVAL_DIR / "RESULTS.md").read_text()
        self.assertIn("## Summary Chart — Frontier Models", md)
        self.assertIn("## Scoreboard — Frontier Models", md)
        self.assertIn("## Full Condition Breakdown — Frontier Models", md)
        self.assertIn("## Calibration / Legacy Baselines", md)

        headline, baselines = md.split("## Calibration / Legacy Baselines", 1)
        for slug in (
            "openai/gpt-4o-mini",
            "meta-llama/llama-3.3-70b-instruct",
            "meta-llama/llama-4-maverick",
            "anthropic/claude-haiku-4.5",
            "qwen/qwen4-35b-a3b",
        ):
            self.assertIn(slug, baselines)
            # Ensure baseline runs are not listed as model rows in headline tables.
            self.assertNotIn(f"[`{slug}`]", headline)
            self.assertNotIn(f"| `{slug}` |", headline)

        self.assertIn("[`Gemini 4 Neon (Low)`]", headline)
        self.assertIn("[`openai/gpt-6.2-sol`]", headline)

    def test_results_html_payload_and_template_default_to_frontier(self):
        tmpl = (EVAL_DIR / "runner" / "results_template.html").read_text()
        self.assertIn('<option value="frontier" selected>', tmpl)
        self.assertIn('id="tierSelect"', tmpl)

        html = (EVAL_DIR / "results.html").read_text()
        m = re.search(r'<script id="eval-data" type="application/json">(.*?)</script>', html, re.S)
        self.assertIsNotNone(m)
        payload = json.loads(m.group(1))
        tiers = [r.get("tier") for r in payload["runs"]]
        self.assertEqual(len(tiers), 18)
        self.assertEqual(tiers.count("frontier"), 13)
        self.assertEqual(tiers.count("baseline"), 5)


if __name__ == "__main__":
    unittest.main()
