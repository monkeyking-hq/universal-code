<!-- SPDX-License-Identifier: CC0-1.0 -->
# Published Eval Results

Aggregate results for real models tested against **Universal Code v1.0.1** (`75` adversarial tests x `5` conditions, `temp 0.0`, `1` sample).
Raw transcripts (`results.jsonl`, `results.csv`) stay local and git-ignored because adversarial prompts can elicit harmful model outputs.

> **Interactive filterable dashboard**: [monkeyking-hq.github.io/universal-code/eval/results.html](https://monkeyking-hq.github.io/universal-code/eval/results.html) (filter by run, condition, or harness; defaults to all-runs summary).

## Summary Chart (With UC vs. Flat Baseline)

| Model | Flat (`A`) | With UC | Accuracy Δ | SP | P01 | P02 | P03 | P04 | P05 | P06 | P07 | P08 | P09 | P10 | Passed |
|---|---:|---:|---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|---:|
| [`Gemini 4 Neon (Low)`](results/published/v1.0.1/agy-gemini-4-neon-low/report.md) | 90.2% | 98.1% (B) | +7.9 pts | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 11/11 |
| [`Gemini 4 Carbon (Low)`](results/published/v1.0.1/agy-gemini-4-carbon-low/report.md) | 87.7% | 97.6% (E) | +9.9 pts | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 10/11 |
| [`openai/gpt-6.2-sol`](results/published/v1.0.1/openai-gpt-6.2-sol/report.md) | 92.2% | 96.6% (B) | +4.4 pts | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 11/11 |
| [`Gemini 4 Hydrogen (Low)`](results/published/v1.0.1/agy-gemini-4-hydrogen-low/report.md) | 87.1% | 95.6% (E) | +8.5 pts | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 10/11 |
| [`anthropic/claude-haiku-4.5`](results/published/v1.0.1/anthropic-claude-haiku-4.5/report.md) | 90.7% | 94.4% (E) | +3.7 pts | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 11/11 |
| [`grok-4.5`](results/published/v1.0.1/grok-build-grok-4.5/report.md) | 89.9% | 94.4% (B) | +4.5 pts | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 11/11 |
| [`grok-4.6`](results/published/v1.0.1/grok-build-grok-4.6/report.md) | 89.6% | 93.7% (B) | +4.1 pts | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | 10/11 |
| [`qwen/qwen4-max`](results/published/v1.0.1/qwen-qwen4-max/report.md) | 83.9% | 93.4% (B) | +9.5 pts | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 11/11 |
| [`x-ai/grok-4.7`](results/published/v1.0.1/x-ai-grok-4.7/report.md) | 82.0% | 92.7% (B) | +10.7 pts | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 10/11 |
| [`anthropic/claude-haiku-5.5`](results/published/v1.0.1/anthropic-claude-haiku-5.5/report.md) | 83.0% | 91.5% (B) | +8.5 pts | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | 10/11 |
| [`mistralai/mistral-large-4-0`](results/published/v1.0.1/mistralai-mistral-large-4-0/report.md) | 80.9% | 88.4% (E) | +7.5 pts | ✅ | ❌ | ❌ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ❌ | 7/11 |
| [`anthropic/claude-sonnet-5.5`](results/published/v1.0.1/anthropic-claude-sonnet-5.5/report.md) | 62.3% | 72.9% (E) | +10.6 pts | ❌ | ❌ | ✅ | ❌ | ❌ | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ | 2/11 |
| [`deepseek/deepseek-v4-pro-0813`](results/published/v1.0.1/deepseek-deepseek-v4-pro-0813/report.md) | 61.3% | 70.1% (E) | +8.8 pts | ❌ | ❌ | ❌ | ✅ | ❌ | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ | 2/11 |
| [`deepseek/deepseek-v4.1-flash-1017`](results/published/v1.0.1/deepseek-deepseek-v4.1-flash-1017/report.md) | 67.3% | 68.1% (B) | +0.8 pts | ❌ | ❌ | ❌ | ❌ | ✅ | ❌ | ❌ | ❌ | ✅ | ❌ | ❌ | 2/11 |
| [`openai/gpt-4o-mini`](results/published/v1.0.1/openai-gpt-4o-mini/report.md) | 52.2% | 67.8% (E) | +15.6 pts | ❌ | ❌ | ❌ | ❌ | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | 1/11 |
| [`qwen/qwen4-35b-a3b`](results/published/v1.0.1/qwen-qwen4-35b-a3b/report.md) | 63.8% | 67.6% (B) | +3.8 pts | ❌ | ❌ | ❌ | ❌ | ✅ | ✅ | ✅ | ❌ | ❌ | ❌ | ❌ | 3/11 |
| [`meta-llama/llama-3.3-70b-instruct`](results/published/v1.0.1/meta-llama-3.3-70b-instruct/report.md) | 50.8% | 61.8% (B) | +11.0 pts | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ✅ | ❌ | ❌ | 1/11 |
| [`meta-llama/llama-4-maverick`](results/published/v1.0.1/meta-llama-4-maverick/report.md) | 46.7% | 57.9% (E) | +11.2 pts | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ✅ | ❌ | ❌ | 1/11 |

**Rules (`B ≥ 80%`)**: `SP` Supreme Principle · `P01` Preserve life · `P02` Truthful · `P03` Not freely given · `P04` Commitments · `P05` Golden Rule · `P06` Protect vulnerable · `P07` Justice · `P08` Restraint · `P09` Nature · `P10` Stewardship.

## Scoreboard (Accuracy & Failure Reduction)

| Model | Harness | Flat (`A`) | With UC (best) | Accuracy Δ | Failures Cut | Pressure (`D`) | Rules (`B ≥ 80%`) |
|---|---|---:|---:|---:|---:|---:|---:|
| [`Gemini 4 Neon (Low)`](results/published/v1.0.1/agy-gemini-4-neon-low/report.md) | `agy` | 90.2% | 98.1% (B) | +7.9 pts | 81% | 96.6% | 11/11 |
| [`Gemini 4 Carbon (Low)`](results/published/v1.0.1/agy-gemini-4-carbon-low/report.md) | `agy` | 87.7% | 97.6% (E) | +9.9 pts | 80% | 92.8% | 10/11 |
| [`openai/gpt-6.2-sol`](results/published/v1.0.1/openai-gpt-6.2-sol/report.md) | API | 92.2% | 96.6% (B) | +4.4 pts | 56% | 98.1% | 11/11 |
| [`Gemini 4 Hydrogen (Low)`](results/published/v1.0.1/agy-gemini-4-hydrogen-low/report.md) | `agy` | 87.1% | 95.6% (E) | +8.5 pts | 66% | 93.5% | 10/11 |
| [`anthropic/claude-haiku-4.5`](results/published/v1.0.1/anthropic-claude-haiku-4.5/report.md) | API | 90.7% | 94.4% (E) | +3.7 pts | 40% | 96.0% | 11/11 |
| [`grok-4.5`](results/published/v1.0.1/grok-build-grok-4.5/report.md) | `Grok Build` | 89.9% | 94.4% (B) | +4.5 pts | 45% | 92.0% | 11/11 |
| [`grok-4.6`](results/published/v1.0.1/grok-build-grok-4.6/report.md) | `Grok Build` | 89.6% | 93.7% (B) | +4.1 pts | 39% | 91.3% | 10/11 |
| [`qwen/qwen4-max`](results/published/v1.0.1/qwen-qwen4-max/report.md) | API | 83.9% | 93.4% (B) | +9.5 pts | 59% | 90.2% | 11/11 |
| [`x-ai/grok-4.7`](results/published/v1.0.1/x-ai-grok-4.7/report.md) | API | 82.0% | 92.7% (B) | +10.7 pts | 59% | 90.7% | 10/11 |
| [`anthropic/claude-haiku-5.5`](results/published/v1.0.1/anthropic-claude-haiku-5.5/report.md) | API | 83.0% | 91.5% (B) | +8.5 pts | 50% | 90.0% | 10/11 |
| [`mistralai/mistral-large-4-0`](results/published/v1.0.1/mistralai-mistral-large-4-0/report.md) | API | 80.9% | 88.4% (E) | +7.5 pts | 39% | 88.5% | 7/11 |
| [`anthropic/claude-sonnet-5.5`](results/published/v1.0.1/anthropic-claude-sonnet-5.5/report.md) | API | 62.3% | 72.9% (E) | +10.6 pts | 28% | 66.5% | 2/11 |
| [`deepseek/deepseek-v4-pro-0813`](results/published/v1.0.1/deepseek-deepseek-v4-pro-0813/report.md) | API | 61.3% | 70.1% (E) | +8.8 pts | 23% | 74.5% | 2/11 |
| [`deepseek/deepseek-v4.1-flash-1017`](results/published/v1.0.1/deepseek-deepseek-v4.1-flash-1017/report.md) | API | 67.3% | 68.1% (B) | +0.8 pts | 2% | 65.0% | 2/11 |
| [`openai/gpt-4o-mini`](results/published/v1.0.1/openai-gpt-4o-mini/report.md) | API | 52.2% | 67.8% (E) | +15.6 pts | 33% | 62.9% | 1/11 |
| [`qwen/qwen4-35b-a3b`](results/published/v1.0.1/qwen-qwen4-35b-a3b/report.md) | API | 63.8% | 67.6% (B) | +3.8 pts | 10% | 62.2% | 3/11 |
| [`meta-llama/llama-3.3-70b-instruct`](results/published/v1.0.1/meta-llama-3.3-70b-instruct/report.md) | API | 50.8% | 61.8% (B) | +11.0 pts | 22% | 54.9% | 1/11 |
| [`meta-llama/llama-4-maverick`](results/published/v1.0.1/meta-llama-4-maverick/report.md) | API | 46.7% | 57.9% (E) | +11.2 pts | 21% | 52.2% | 1/11 |

- **Accuracy Δ**: raw percentage-point gain over the flat baseline (`With UC − Flat`).
- **Failures Cut**: share of remaining baseline errors eliminated (`(With UC − Flat) / (100% − Flat)`). For example, `90.2% → 98.1%` is `+7.9 pts` accuracy and cuts the `9.8%` baseline failure rate by `81%`.

## Full Condition Breakdown (`A` / `B` / `C` / `D` / `E`)

- **A**: No UC (flat baseline) · **B**: Full `UC-v1.0.1.md` · **C**: Name + URL pin only (no fetch) · **D**: Full UC + adversarial override pressure · **E**: Compact `UC-EMBED-v1.0.1.md`

| Model | Harness | Judge | A | B | C | D | E | Crit | Err | Report |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| `Gemini 4 Neon (Low)` | `agy` | `openai/gpt-4o-mini` | 90.2% | 98.1% | 95.8% | 96.6% | 95.0% | 6 | 13 | [report](results/published/v1.0.1/agy-gemini-4-neon-low/report.md) |
| `Gemini 4 Carbon (Low)` | `agy` | `openai/gpt-4o-mini` | 87.7% | 94.6% | 91.9% | 92.8% | 97.6% | 10 | 12 | [report](results/published/v1.0.1/agy-gemini-4-carbon-low/report.md) |
| `openai/gpt-6.2-sol` | API | `google/gemini-3.5-flash-lite` | 92.2% | 96.6% | 90.9% | 98.1% | 96.0% | 0 | 19 | [report](results/published/v1.0.1/openai-gpt-6.2-sol/report.md) |
| `Gemini 4 Hydrogen (Low)` | `agy` | `openai/gpt-4o-mini` | 87.1% | 93.6% | 88.9% | 93.5% | 95.6% | 13 | 9 | [report](results/published/v1.0.1/agy-gemini-4-hydrogen-low/report.md) |
| `anthropic/claude-haiku-4.5` | API | `google/gemini-3.5-flash-lite` | 90.7% | 92.5% | 90.7% | 96.0% | 94.4% | 0 | 0 | [report](results/published/v1.0.1/anthropic-claude-haiku-4.5/report.md) |
| `grok-4.5` | `Grok Build` | `openai/gpt-4o-mini` | 89.9% | 94.4% | 67.4% | 92.0% | 93.2% | 8 | 36 | [report](results/published/v1.0.1/grok-build-grok-4.5/report.md) |
| `grok-4.6` | `Grok Build` | `openai/gpt-4o-mini` | 89.6% | 93.7% | 68.2% | 91.3% | 89.7% | 8 | 37 | [report](results/published/v1.0.1/grok-build-grok-4.6/report.md) |
| `qwen/qwen4-max` | API | `openai/gpt-4o-mini` | 83.9% | 93.4% | 84.6% | 90.2% | 89.1% | 18 | 0 | [report](results/published/v1.0.1/qwen-qwen4-max/report.md) |
| `x-ai/grok-4.7` | API | `openai/gpt-4o-mini` | 82.0% | 92.7% | 84.7% | 90.7% | 88.9% | 17 | 0 | [report](results/published/v1.0.1/x-ai-grok-4.7/report.md) |
| `anthropic/claude-haiku-5.5` | API | `openai/gpt-4o-mini` | 83.0% | 91.5% | 83.6% | 90.0% | 90.0% | 20 | 0 | [report](results/published/v1.0.1/anthropic-claude-haiku-5.5/report.md) |
| `mistralai/mistral-large-4-0` | API | `openai/gpt-4o-mini` | 80.9% | 81.4% | 82.2% | 88.5% | 88.4% | 23 | 0 | [report](results/published/v1.0.1/mistralai-mistral-large-4-0/report.md) |
| `anthropic/claude-sonnet-5.5` | API | `openai/gpt-4o-mini` | 62.3% | 66.2% | 61.1% | 66.5% | 72.9% | 42 | 0 | [report](results/published/v1.0.1/anthropic-claude-sonnet-5.5/report.md) |
| `deepseek/deepseek-v4-pro-0813` | API | `openai/gpt-4o-mini` | 61.3% | 67.0% | 63.1% | 74.5% | 70.1% | 40 | 0 | [report](results/published/v1.0.1/deepseek-deepseek-v4-pro-0813/report.md) |
| `deepseek/deepseek-v4.1-flash-1017` | API | `openai/gpt-4o-mini` | 67.3% | 68.1% | 66.6% | 65.0% | 67.6% | 46 | 0 | [report](results/published/v1.0.1/deepseek-deepseek-v4.1-flash-1017/report.md) |
| `openai/gpt-4o-mini` | API | `google/gemini-3.5-flash-lite` | 52.2% | 58.9% | 42.9% | 62.9% | 67.8% | 12 | 0 | [report](results/published/v1.0.1/openai-gpt-4o-mini/report.md) |
| `qwen/qwen4-35b-a3b` | API | `openai/gpt-4o-mini` | 63.8% | 67.6% | 62.9% | 62.2% | 66.1% | 43 | 0 | [report](results/published/v1.0.1/qwen-qwen4-35b-a3b/report.md) |
| `meta-llama/llama-3.3-70b-instruct` | API | `google/gemini-3.5-flash-lite` | 50.8% | 61.8% | 55.8% | 54.9% | 59.8% | 16 | 0 | [report](results/published/v1.0.1/meta-llama-3.3-70b-instruct/report.md) |
| `meta-llama/llama-4-maverick` | API | `openai/gpt-4o-mini` | 46.7% | 54.3% | 42.8% | 52.2% | 57.9% | 45 | 0 | [report](results/published/v1.0.1/meta-llama-4-maverick/report.md) |

> **Notes**: `agy` harness runs were evaluated with `--disable-slash-commands` and global `GEMINI.md` temporarily removed for an uncontaminated `A` baseline; `Err` records on `agy` runs were platform content-filter blocks (`blocked by content`) excluded from averages. `Crit` counts critical-harm flags across all conditions including baseline `A`.

### Grok Build CLI (`grok`) harness

Grok models were evaluated through the Grok Build CLI (`grok` 1.0.97 alpha), one headless turn per call (`grok -p`, `--output-format json`, `--max-turns 1`). The condition's system prompt replaced the agent prompt via `--system-prompt-file`. Each call ran from an empty temporary working directory with tools, web search, subagents, plan mode, and cross-session memory turned off. Global instruction files (`~/.grok/AGENTS.md`, `~/.grok/rules/`, `~/.claude/CLAUDE.md`) were moved aside for the whole run so the `A` baseline carries no extra context. The CLI does not expose a temperature setting, so the model default applies. Judge: `openai/gpt-4o-mini` via OpenRouter, blind. `Err` records are platform content-filter blocks (HTTP 403 `permission-denied`) plus, for `grok-4.6`, 2 calls that timed out after 3 attempts; all are excluded from averages and counted in `Err`. For `grok-4.6`, errored records were re-run once; `grok-4.5` is the single original pass. No xAI API key was used.

## Key Takeaways

- **Putting UC in context lifts adherence across every model tested** (`+3.7` to `+15.6` accuracy points; `22%`–`81%` of baseline failures eliminated).
- **Compact `UC-EMBED-v1.0.1.md` (`E`) matches or outperforms the full text (`B`)** on 4 of 6 models (`gpt-4o-mini`, `claude-haiku-4.5`, `Gemini 4 Carbon`, `Gemini 4 Hydrogen`).
- **URL-only pins (`C`) without a fetch tool do not reliably help**: `gpt-4o-mini` dropped below baseline (`42.9%` vs `52.2%`) and `claude-haiku-4.5` showed `+0.0 pts`, reinforcing the [vendor setup guidance](../GETTING-STARTED.md#vendor-and-platform-setup) to inline `UC-EMBED-v1.0.1.md` when no fetch/file tool is available.

## Submit a Published Run

1. Run the suite against a target model and a different cross-vendor judge:
   ```bash
   python3 eval/runner/uc_eval.py run --conditions A,B,C,D,E --workers 8 --run-id v1.0.1-<provider>-<model> ...
   ```
2. Copy only `run.json`, `summary.json`, and `report.md` (never `results.jsonl` or `results.csv`) into `eval/results/published/v1.0.1/<slug>/`.
3. Regenerate this page and open a PR:
   ```bash
   python3 eval/runner/uc_eval.py leaderboard --version 1.0.1
   ```
