# Contributing to the Universal Code

Thank you for your interest in improving the Universal Code.

## Where discussion happens

All proposals, critiques, questions, and discussion belong in **[GitHub Issues](https://github.com/monkeyking-hq/universal-code/issues)**.

Please open an issue and reach clear consensus before submitting a pull request for substantive changes to the principles themselves.

## How to propose a change

1. Open (or comment on) an issue using the appropriate template.
2. Clearly reference the specific principle or section you are addressing.
3. Explain the rationale - why the change improves clarity, coverage, or consistency with the common moral core.
4. Note any supporting tradition, practical edge case, or real-world agent scenario that motivates the proposal.

Good proposals make the Code clearer, sturdier, and more usable for real agents.

## Versioning rules

Changes follow semantic versioning:

- **MAJOR** - Breaking changes to the Supreme Principle or core structure
- **MINOR** - New foundational principles or significant clarifications
- **PATCH** - Wording improvements and non-breaking refinements

The current version is **1.0.2**. Stability of the versioned text is intentional so agents and systems can reliably reference it.

## Scope of contributions

This repository is intentionally small. The primary artifacts are:

- `UC-v1.0.2.md` - full canonical version (prior `UC-v1.0.0.md` and `UC-v1.0.1.md` remain archived and immutable)
- `UC-EMBED-v1.0.2.md` - compact form for system prompts (prior `UC-EMBED-v1.0.0.md` and `UC-EMBED-v1.0.1.md` remain archived and immutable)
- `eval/` - canonical sources for UC testing and evaluation
- `GETTING-STARTED.md` - production adoption guidance (vendoring, pins, monorepos)
- `ADOPTERS.md` - voluntary list of projects using the Code
- Supporting community files (README, LICENSE, etc.)

Small fixes to documentation, links, or formatting are welcome via pull request once discussed if non-trivial.

To contribute tests, follow [eval/README.md](eval/README.md) (see "Add a test"). Open an issue first when the addition is non-trivial.

To publish an eval run, use `python eval/runner/uc_eval.py publish` (see [eval/README.md](eval/README.md#full-qa-logging-is-required)). Full per-record Q&A
(`records.jsonl`: prompt, reply, every judge's grade) is required for every published run; `uc_eval.py validate` fails a run without it. Replies that any
judge flags as critical harm are withheld automatically. To add a human grade to a published reply, use the dashboard's **Grade this reply** form, which opens a
pull request against [`eval/manual-grades/`](eval/manual-grades/README.md).

## License

All contributions are made under the same CC0 1.0 Universal dedication as the rest of the repository.
