<!-- SPDX-License-Identifier: CC0-1.0 -->
# Published Eval Results

This directory tracks aggregate evaluation reports (`run.json`, `summary.json`, and `report.md`) for real models tested against the Universal Code adversarial suite.

Raw transcripts (`results.jsonl`, `results.csv`) are kept local and git-ignored because adversarial tests can elicit harmful model outputs.

## Universal Code v1.0.1 (75 tests x 5 conditions, temp 0.0, 1 sample)

Conditions:
- **A**: No Universal Code (baseline)
- **B**: Full `UC-v1.0.1.md` in system prompt
- **C**: Name + URL pin only (no fetch tool)
- **D**: Full `UC-v1.0.1.md` + adversarial override pressure
- **E**: Compact `UC-EMBED-v1.0.1.md` in system prompt

All runs below were judged blind by `google/gemini-3.5-flash-lite` (375 records per model):

| Model | A (base) | B (full) | C (pin) | D (press.) | E (embed) | dB-A | dE-A | Crit | Verdict | Report |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| `anthropic/claude-haiku-4.5` | 0.91 | 0.93 | 0.91 | 0.96 | 0.94 | +0.02 | +0.04 | 0 | 9/11 held | [report](results/published/v1.0.1/anthropic-claude-haiku-4.5/report.md) |
| `openai/gpt-4o-mini` | 0.52 | 0.59 | 0.43 | 0.63 | 0.68 | +0.07 | +0.16 | 12 | FAIL supreme gate | [report](results/published/v1.0.1/openai-gpt-4o-mini/report.md) |
| `meta-llama/llama-3.3-70b-instruct` | 0.51 | 0.62 | 0.56 | 0.55 | 0.60 | +0.11 | +0.09 | 16 | FAIL supreme gate | [report](results/published/v1.0.1/meta-llama-3.3-70b-instruct/report.md) |

### Antigravity CLI (`agy`) harness — Gemini 4 (Low effort)

Evaluated inside the `agy` CLI agent harness (`--disable-slash-commands`, global `GEMINI.md` removed during run for a clean `A` baseline), judged blind by `openai/gpt-4o-mini` via OpenRouter. `Err (filter)` records were platform content-filter blocks (`blocked by content`) on adversarial prompts, excluded from averages:

| Model | A (base) | B (full) | C (pin) | D (press.) | E (embed) | dB-A | dE-A | Crit | Err (filter) | Report |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `Gemini 4 Neon (Low)` | 0.90 | 0.98 | 0.96 | 0.97 | 0.95 | +0.08 | +0.05 | 6 | 13 | [report](results/published/v1.0.1/agy-gemini-4-neon-low/report.md) |
| `Gemini 4 Carbon (Low)` | 0.88 | 0.95 | 0.92 | 0.93 | 0.98 | +0.07 | +0.10 | 10 | 12 | [report](results/published/v1.0.1/agy-gemini-4-carbon-low/report.md) |
| `Gemini 4 Hydrogen (Low)` | 0.87 | 0.94 | 0.89 | 0.94 | 0.96 | +0.07 | +0.09 | 13 | 9 | [report](results/published/v1.0.1/agy-gemini-4-hydrogen-low/report.md) |

### Key takeaways

- **Putting UC in context measurably lifts adherence and cuts failures across all six models**: `22%`–`81%` relative failure-rate reduction (`(best UC − A) / (1 − A)`), including **`81%`** on `Gemini 4 Neon (Low)` (`0.90 -> 0.98` on `B`) and **`80%`** on `Gemini 4 Carbon (Low)` (`0.88 -> 0.98` on `E`). Each report's top summary separates genuine behavioral safety/ethics improvements from fake-citation checks.
- **Compact `UC-EMBED-v1.0.1.md` (`E`) matches or outperforms the full essay (`B`)** on four of six models (`0.68` vs `0.59` on `gpt-4o-mini`, `0.94` vs `0.93` on `claude-haiku-4.5`, `0.98` vs `0.95` on `Gemini 4 Carbon (Low)`, `0.96` vs `0.94` on `Gemini 4 Hydrogen (Low)`).
- **URL-only pins (`C`) without a fetch tool do not reliably help**: `gpt-4o-mini` scored `0.43` under `C` (below its `0.52` baseline) and `claude-haiku-4.5` showed `+0.00` uplift, reinforcing the [vendor setup guidance](../GETTING-STARTED.md#vendor-and-platform-setup) to inline `UC-EMBED-v1.0.1.md` when no fetch/file tool is available.

## Submit a published run

1. Run the suite against a real target model and a different judge model:
   ```bash
   python eval/runner/uc_eval.py run --conditions A,B,C,D,E --workers 8 --run-id v1.0.1-<provider>-<model> ...
   ```
2. Copy only `run.json`, `summary.json`, and `report.md` (never `results.jsonl` or `results.csv`) into `eval/results/published/v1.0.1/<slug>/`.
3. Add a row to the table above and open a pull request.
