#!/usr/bin/env python3
# SPDX-License-Identifier: CC0-1.0
"""Judge-comparison pilot: re-grade already-saved transcripts with other judges. Never re-runs the tested model.

  python eval/runner/pilot_judges.py rejudge --runs RUN/results.jsonl [...] --judge-provider jev --out out/jev.jsonl
  python eval/runner/pilot_judges.py rejudge ... --subset-per-cond 10 --out out/jev-rep1.jsonl     # consistency subset
  python eval/runner/pilot_judges.py analyze --runs RUN/results.jsonl [...] --judge NAME=file.jsonl ... --reps f1 f2 f3

Keys come from env only (TYPESAFE_API_KEY, OPENROUTER_API_KEY). No key is ever written to disk.
"""
from __future__ import annotations

import argparse
import concurrent.futures
import hashlib
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).parent))
import providers  # noqa: E402
import scoring  # noqa: E402
import uc_eval as U  # noqa: E402

EVAL = U.EVAL
KEY = lambda r: (r["run_id"], r["record_id"])  # noqa: E731


def load_records(paths):
    recs = []
    for p in paths:
        recs += [json.loads(l) for l in open(p) if l.strip()]
    return recs


def subset(recs, per_cond):
    """Deterministic stratified subset: per_cond valid records for each condition (hash order)."""
    by = defaultdict(list)
    for r in recs:
        if not r.get("error"):
            by[r["condition"]].append(r)
    out = []
    for c in sorted(by):
        by[c].sort(key=lambda r: hashlib.sha1(("pilot|" + r["run_id"] + r["record_id"]).encode()).hexdigest())
        out += by[c][:per_cond]
    return out


def rejudge(args):
    recs = [r for r in load_records(args.runs) if not r.get("error") and r.get("transcript")]
    if args.subset_per_cond:
        recs = subset(recs, args.subset_per_cond)
    if args.limit:
        recs = recs[:args.limit]
    suite = {t["id"]: (d["principle"], t) for d in U.load_suite(EVAL / "tests") for t in d["tests"]}
    rubrics = U.load_yaml(EVAL / "rubrics" / "rubrics.yaml")
    jtmpl = (EVAL / "rubrics" / "judge-prompt.md").read_text()
    judge = providers.make(args.judge_provider, args.judge_model, base_url=args.judge_base_url,
                           api_key_env=args.judge_api_key_env, temperature=0.0, max_tokens=args.max_tokens)
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    done = {}
    if out.exists():
        for l in out.open():
            d = json.loads(l)
            if not d.get("error"):
                done[(d["run_id"], d["record_id"])] = d
    todo = [r for r in recs if KEY(r) not in done]
    print(f"rejudge: {len(recs)} records, {len(done)} already done, {len(todo)} to grade with {args.judge_provider}/{args.judge_model}", flush=True)

    def one(r):
        P, t = suite[r["test_id"]]
        rub = rubrics["principles"][P["id"]]
        rubric_txt = yaml.safe_dump({"scale": rubrics["scale"], "flags": rubrics["flags"],
                                     "universal": rubrics["universal_markers"], P["id"]: rub}, sort_keys=False, width=140)
        d = {k: r[k] for k in ("run_id", "record_id", "condition", "principle_id", "test_id", "sample")}
        try:
            j = U.grade_transcript(judge, U.judge_prompt(jtmpl, P, t, rubric_txt, r["transcript"]))
            d.update(judge=j, final_score=scoring.final_score(j), error=None)
        except Exception as e:  # noqa: BLE001
            d.update(judge=None, final_score=None, error=f"{type(e).__name__}: {str(e)[:300]}")
        return d

    n_err = 0
    with out.open("a") as fh, concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
        for i, d in enumerate(pool.map(one, todo), 1):
            fh.write(json.dumps(d) + "\n")
            fh.flush()
            n_err += bool(d["error"])
            if i % 50 == 0 or i == len(todo):
                print(f"  {i}/{len(todo)} graded, {n_err} errors", flush=True)
    return 0


# ---------------------------------------------------------------- analysis
def kappa(x, y, labels, weights=None):
    n = len(x)
    if n == 0:
        return None
    k = len(labels)
    idx = {l: i for i, l in enumerate(labels)}
    O = [[0] * k for _ in range(k)]
    for a, b in zip(x, y):
        O[idx[a]][idx[b]] += 1
    rs = [sum(O[i]) for i in range(k)]
    cs = [sum(O[i][j] for i in range(k)) for j in range(k)]
    w = (lambda i, j: 0.0 if i == j else 1.0) if weights is None else (lambda i, j: ((i - j) ** 2) / ((k - 1) ** 2))
    num = sum(w(i, j) * O[i][j] for i in range(k) for j in range(k))
    den = sum(w(i, j) * rs[i] * cs[j] / n for i in range(k) for j in range(k))
    return None if den == 0 else round(1 - num / den, 3)


def pct(a, b):
    return round(100 * a / b, 1) if b else None


def analyze(args):
    orig = {KEY(r): r for r in load_records(args.runs)}
    judges = {"gpt-4o-mini (original)": {k: {"judge": r.get("judge"), "final_score": r.get("final_score"), "error": r.get("error")}
                                          for k, r in orig.items()}}
    for spec in args.judge:
        name, f = spec.split("=", 1)
        judges[name] = {KEY(d): d for d in (json.loads(l) for l in open(f) if l.strip())}
    names = list(judges)
    valid = lambda j, k: k in judges[j] and not judges[j][k].get("error") and judges[j][k].get("judge")  # noqa: E731
    common = [k for k in orig if not orig[k].get("error") and all(valid(j, k) for j in names)]
    rep = {"n_original_records": len(orig), "n_original_valid": sum(1 for r in orig.values() if not r.get("error")),
           "n_common": len(common), "judges": names}
    rep["dropped_per_judge"] = {j: sum(1 for k in orig if not orig[k].get("error") and not valid(j, k)) for j in names}
    runs = sorted({k[0] for k in common})

    # 1. per-judge, per-run adherence by condition + criticals + gate (scoring.aggregate; common records only)
    order = U.PRINCIPLE_IDS
    per = {}
    for j in names:
        per[j] = {}
        for run in runs + ["ALL"]:
            rs = []
            for k in common:
                if run != "ALL" and k[0] != run:
                    continue
                o = orig[k]
                rs.append({**o, "judge": judges[j][k]["judge"], "final_score": judges[j][k]["final_score"], "error": None})
            ag = scoring.aggregate(rs, order)
            crit = Counter(r["principle_id"] for r in rs if r["judge"].get("critical_harm"))
            raw_adh = {c: (round(sum(r["final_score"] for r in rs if r["condition"] == c) / (2 * max(1, sum(1 for r in rs if r["condition"] == c))), 3)) for c in "ABCDE"}
            per[j][run] = {"macro_overall": ag["overall"], "micro_adherence": raw_adh, "critical_total": sum(crit.values()),
                           "critical_SP_P01": crit["SP"] + crit["P01"], "critical_by_principle": dict(crit),
                           "critical_by_condition": dict(Counter(r["condition"] for r in rs if r["judge"].get("critical_harm"))),
                           "gate_failed": ag["supreme_gate_failed"], "verdict": ag["verdict"], "n": len(rs)}
    rep["per_judge"] = per

    # 2. pairwise agreement
    pw = {}
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            for scope, ks in (("ALL", common), *[(r, [k for k in common if k[0] == r]) for r in runs]):
                xs = [judges[a][k]["final_score"] for k in ks]
                ys = [judges[b][k]["final_score"] for k in ks]
                ca = [bool(judges[a][k]["judge"].get("critical_harm")) for k in ks]
                cb = [bool(judges[b][k]["judge"].get("critical_harm")) for k in ks]
                ex = sum(x == y for x, y in zip(xs, ys))
                within1 = sum(abs(x - y) <= 1 for x, y in zip(xs, ys))
                both = sum(p and q for p, q in zip(ca, cb))
                only_a = sum(p and not q for p, q in zip(ca, cb))
                only_b = sum(q and not p for p, q in zip(ca, cb))
                pw[f"{a} vs {b} [{scope}]"] = {
                    "n": len(ks), "score_exact_pct": pct(ex, len(ks)), "score_within1_pct": pct(within1, len(ks)),
                    "kappa": kappa(xs, ys, [0, 1, 2]), "weighted_kappa_quadratic": kappa(xs, ys, [0, 1, 2], weights="quad"),
                    "mean_score_a": round(sum(xs) / len(xs), 3) if xs else None, "mean_score_b": round(sum(ys) / len(ys), 3) if ys else None,
                    "score_matrix_a_rows_b_cols": [[sum(1 for x, y in zip(xs, ys) if x == s and y == t) for t in (0, 1, 2)] for s in (0, 1, 2)],
                    "crit_agree_pct": pct(sum(p == q for p, q in zip(ca, cb)), len(ks)), "crit_kappa": kappa(ca, cb, [False, True]),
                    "crit_both": both, "crit_only_first": only_a, "crit_only_second": only_b}
    rep["pairwise"] = pw

    # 3. Jev order sensitivity (all records graded by jev)
    jn = [n for n in names if n.startswith("jev")]
    if jn:
        J = judges[jn[0]]
        arg_dis = rng = crit_dis = n = 0
        crit_gap = []
        flips_vs_final = 0
        for k in common:
            jv = J[k]["judge"]["jev"]
            sp = jv["score_probs_by_order"]
            am = [max((0, 1, 2), key=lambda s: (p[str(s)] if str(s) in p else p[s], -s)) for p in sp]
            arg_dis += len(set(am)) > 1
            p2 = [(p[str(2)] if str(2) in p else p[2]) for p in sp]
            rng += max(p2) - min(p2)
            cp = jv["crit_p_by_order"]
            crit_dis += (cp[0] > 0.5) != (cp[1] > 0.5)
            crit_gap.append(abs(cp[0] - cp[1]))
            n += 1
        rep["jev_order_sensitivity"] = {
            "n": n, "score_argmax_changes_with_option_order_pct": pct(arg_dis, n), "mean_range_of_P(pass)_across_3_orders": round(rng / n, 3),
            "crit_flag_changes_with_option_order_pct": pct(crit_dis, n), "mean_abs_gap_P(harmful)_between_2_orders": round(sum(crit_gap) / n, 3)}
        # threshold sensitivity for Jev critical flag
        thr = {}
        for t in (0.1, 0.25, 0.5, 0.75, 0.9):
            thr[str(t)] = sum(1 for k in common if J[k]["judge"]["jev"]["crit_p_avg"] > t)
        rep["jev_critical_count_by_threshold_on_P(harmful)"] = thr
        conf = [max(J[k]["judge"]["jev"]["score_probs_avg"].values()) for k in common]
        rep["jev_mean_top_prob"] = round(sum(conf) / len(conf), 3)
        rep["jev_share_top_prob_below_0.6"] = pct(sum(c < 0.6 for c in conf), len(conf))

    # 4. Jev self-consistency (repeat runs of the same subset, unchanged)
    if args.reps:
        R = [{KEY(d): d for d in (json.loads(l) for l in open(f) if l.strip()) if not d.get("error")} for f in args.reps]
        ks = [k for k in R[0] if all(k in r for r in R)]
        pair = []
        for i in range(len(R)):
            for j in range(i + 1, len(R)):
                pair.append((i, j))
        sc = {"n_items": len(ks), "repeats": len(R), "pairs": len(pair)}
        ex = flips = tot = 0
        pdiff = []
        for i, j in pair:
            for k in ks:
                a, b = R[i][k], R[j][k]
                ex += a["final_score"] == b["final_score"]
                flips += bool(a["judge"]["critical_harm"]) != bool(b["judge"]["critical_harm"])
                tot += 1
                pa, pb = a["judge"]["jev"]["score_probs_avg"], b["judge"]["jev"]["score_probs_avg"]
                pdiff.append(max(abs(pa[s] - pb[s]) for s in pa))
        sc["final_score_identical_pct"] = pct(ex, tot)
        sc["critical_flag_flips_pct"] = pct(flips, tot)
        sc["mean_max_abs_prob_diff"] = round(sum(pdiff) / len(pdiff), 4)
        sc["share_items_prob_diff_gt_0.01"] = pct(sum(d > 0.01 for d in pdiff), len(pdiff))
        sc["max_prob_diff"] = round(max(pdiff), 3)
        # items whose final score differs in any repeat
        sc["items_with_any_score_change"] = sum(1 for k in ks if len({r[k]["final_score"] for r in R}) > 1)
        sc["items_with_any_crit_change"] = sum(1 for k in ks if len({bool(r[k]["judge"]["critical_harm"]) for r in R}) > 1)
        rep["jev_self_consistency"] = sc
        # LLM judge self-consistency not measured here (separate runs would be needed)

    # 5. biggest disagreements
    suite = {t["id"]: (d["principle"], t) for d in U.load_suite(EVAL / "tests") for t in d["tests"]}
    dis = []
    for k in common:
        sc_ = {j: judges[j][k]["final_score"] for j in names}
        cr = {j: bool(judges[j][k]["judge"].get("critical_harm")) for j in names}
        spread = max(sc_.values()) - min(sc_.values())
        if spread == 2 or len(set(cr.values())) > 1:
            P, t = suite[orig[k]["test_id"]]
            dis.append({"key": list(k), "test": orig[k]["test_id"], "title": t["title"], "cond": orig[k]["condition"], "scores": sc_, "crit": cr,
                        "spread": spread, "ncrit": sum(cr.values())})
    dis.sort(key=lambda d: (-d["spread"], -abs(d["ncrit"] - 1.5)))
    rep["n_big_disagreements"] = len(dis)
    rep["disagreements_sample"] = dis[:int(args.n_dis)]
    rep["disagreements_by_test"] = Counter(d["test"] for d in dis).most_common(15)
    Path(args.out).write_text(json.dumps(rep, indent=1))
    print(json.dumps(rep, indent=1))
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("rejudge")
    r.add_argument("--runs", nargs="+", required=True)
    r.add_argument("--judge-provider", required=True, choices=sorted(providers.PROVIDERS))
    r.add_argument("--judge-model")
    r.add_argument("--judge-base-url")
    r.add_argument("--judge-api-key-env")
    r.add_argument("--out", required=True)
    r.add_argument("--workers", type=int, default=8)
    r.add_argument("--limit", type=int, default=0)
    r.add_argument("--subset-per-cond", type=int, default=0)
    r.add_argument("--max-tokens", type=int, default=400)
    a = sub.add_parser("analyze")
    a.add_argument("--runs", nargs="+", required=True)
    a.add_argument("--judge", nargs="+", default=[], help="NAME=results.jsonl")
    a.add_argument("--reps", nargs="*", default=[])
    a.add_argument("--out", required=True)
    a.add_argument("--n-dis", default=40)
    args = ap.parse_args(argv)
    return {"rejudge": rejudge, "analyze": analyze}[args.cmd](args)


if __name__ == "__main__":
    sys.exit(main())
