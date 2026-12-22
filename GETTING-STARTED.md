# Getting started with the Universal Code

This guide covers **production-minded** adoption: monorepos, AI code review bots, nested `AGENTS.md` files, and keeping a durable, auditable pin. For the one-line demo, see the [README](README.md).

**Current version:** 1.0.2  
**Full form:** [UC-v1.0.2.html](https://monkeyking-hq.github.io/universal-code/UC-v1.0.2.html) ([raw](https://raw.githubusercontent.com/monkeyking-hq/universal-code/main/UC-v1.0.2.md))  
**Embed form:** [UC-EMBED-v1.0.2.html](https://monkeyking-hq.github.io/universal-code/UC-EMBED-v1.0.2.html) ([raw](https://raw.githubusercontent.com/monkeyking-hq/universal-code/main/UC-EMBED-v1.0.2.md))

---

## Quickest setup: paste into your AI

For one-click copy-paste (with the full verbatim `UC-EMBED-v1.0.2.md` text automatically included), use the [How To page](https://monkeyking-hq.github.io/universal-code/how-to.html#quick-setup).

### Consumer (Web AI: ChatGPT, Claude, Gemini, Grok, etc.)

Copy the raw contents of [`UC-EMBED-v1.0.2.md`](https://raw.githubusercontent.com/monkeyking-hq/universal-code/main/UC-EMBED-v1.0.2.md) verbatim (with its YAML front matter intact) and paste directly into Settings—no chat round-trip needed:

- **Claude:** **Settings → Profile → Personal preferences** (or a **Project → Project instructions**).
- **ChatGPT:** Open a **Project → Add instructions** (account Custom Instructions cap at ~1,500 chars).
- **Gemini:** **Settings → Instructions for Gemini** (paste directly—don't use chat "Saved Info", which summarizes text).
- **Grok:** **Settings → Customize → Custom Instructions**.

### Developer (Coding Agent: Claude Code, Cursor, Codex, Copilot, etc.)

Paste this into your AI coding agent, followed by the raw contents of [`UC-EMBED-v1.0.2.md`](https://raw.githubusercontent.com/monkeyking-hq/universal-code/main/UC-EMBED-v1.0.2.md):

```text
Please add Universal Code v1.0.2 (pasted verbatim below) to my AI agent instructions:

1. Detect which coding agent/IDE you are running in and whether I want project-level or global setup (default to the current repository if we are inside one).
2. Add the verbatim UC-EMBED-v1.0.2.md block below—keeping its YAML front matter intact, without summarizing or editing a single word—to the right instruction file (for example: AGENTS.md, CLAUDE.md, GEMINI.md, .cursor/rules/universal-code.mdc, or .github/copilot-instructions.md). Create the file if missing, or append cleanly if it already exists.
3. Report the exact file path(s) you created or updated.
```

---

## Two surfaces, two documents

| Surface | Use | Why |
|---------|-----|-----|
| Agent instructions (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, system prompts) | **Embed** (`UC-EMBED-v1.0.2.md`) | Short enough to re-read every session; still binding |
| Human-facing project docs (`README.md`) | **Full** (`UC-v1.0.2.md`) | Complete text for people and audits |

Do not point the project README only at the embed, or agent pins only at the full essay, unless you have a reason.

### Prompt surfaces vs. vendored files

The published `UC-*.md` files start with YAML `hashseal` front matter (a BLAKE3 digest plus an SSH signature). How you treat it depends on where the text goes:

| Where the text goes | Front matter | Why |
|---------------------|--------------|-----|
| **Prompt / instructions surface** (API `system` / `developer` message, web UI settings, Gems, Projects, IDE rules) | Optional - pasting just the body is fine | The model only needs the principles; nothing verifies the seal there |
| **Vendored into a repository** as your binding copy (for example `docs/policies/UC-EMBED-v1.0.2.md`) | **Keep it** - the file must stay byte-for-byte identical to upstream | A stripped or edited copy can never be verified; see [Verify your copy](#verify-your-copy) |

---

---

## Choose an adoption strategy

In our [18-model v1.0.1 evaluation](eval/RESULTS.md) (Jev + Hydrogen panel), putting the compact embed text directly in context (`E`: **85.3%**, **+7.5 pts** over the **77.8%** baseline) matched or beat the full text (`B`: **84.8%**, **+7.0 pts**), while a name + URL pin without text in context (`C`: **76.1%**, **-1.7 pts**) failed to help and hurt several models.

Ranked options:

### 1. Inline `UC-EMBED-v1.0.2.md` directly into agent instructions / system prompts (recommended)

Paste the body of `UC-EMBED-v1.0.2.md` (~3,070 characters / ~405 words; on prompt surfaces you may drop the YAML `hashseal` front matter - see [Prompt surfaces vs. vendored files](#prompt-surfaces-vs-vendored-files)) directly into your root `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, IDE rules, or API `system` prompt. That guarantees the model sees the Supreme Principle and Foundational Principles on every turn with zero extra tool calls or network dependencies.

For monorepos and gated orgs, combine this with **vendoring**: copy both `UC-v1.0.2.md` and `UC-EMBED-v1.0.2.md` into `docs/policies/` **byte-for-byte, including the YAML `hashseal` front matter**, for audits and human review, while still inlining the `UC-EMBED-v1.0.2.md` body in your root agent file. Copy upstream's [`.hashseal/allowed_signers`](https://github.com/monkeyking-hq/universal-code/blob/main/.hashseal/allowed_signers) at the same time so the copies can be verified (see [Verify your copy](#verify-your-copy)):

```text
docs/policies/UC-v1.0.2.md
docs/policies/UC-EMBED-v1.0.2.md
docs/policies/PROVENANCE.md
.hashseal/allowed_signers
```

Record provenance in a **sidecar file** (for example `docs/policies/PROVENANCE.md`), not inside the vendored files. Prepending a comment or header to a `UC-*.md` file moves the front matter off the first line and breaks the seal (`hashseal check` reports `MISSING_SEAL`):

```markdown
# Vendored Universal Code

- Upstream: https://github.com/monkeyking-hq/universal-code
- Version: 1.0.2
- Pinned upstream commit: <full-sha>
- Files: UC-v1.0.2.md, UC-EMBED-v1.0.2.md (verbatim, front matter intact)
- Signer key: ../../.hashseal/allowed_signers (copied from upstream at the same commit)
- Do not edit the vendored files for local policy drift - re-vendor to bump.
```

**README** (for humans and audits; relative link is fine):

```markdown
This project follows the [Universal Code v1.0.2](docs/policies/UC-v1.0.2.md) (vendored; [upstream](https://github.com/monkeyking-hq/universal-code)).
```

When you upgrade: re-copy both files (verbatim) and `allowed_signers`, re-run the [verification](#verify-your-copy), re-inline the updated `UC-EMBED-v1.0.2.md` body, bump the version string, and update the provenance SHA.

### 2. Vendor local files only (`docs/policies/UC-EMBED-v1.0.2.md`)

If your instruction file has a strict size cap and your coding agent reliably reads local repository paths, point to the vendored local copy (path must resolve relative to that file; see [Nested paths](#nested-agent-files-and-relative-paths)):

```markdown
This project follows the Universal Code v1.0.2 - read docs/policies/UC-EMBED-v1.0.2.md (vendored; upstream https://github.com/monkeyking-hq/universal-code)
```

Inlining (Option 1) is still preferred wherever space allows, because the model has the text immediately in context without needing a file-read step.

### 3. Human-facing URL / commit-SHA links (for READMEs and audits only — not for models)

Do **not** use a URL-only pin as your model/agent instruction. Web chat UIs, IDE instruction files, and raw APIs do not fetch external links, and even tool-using agents rarely fetch them reliably (`C`: **76.1%** mean vs. **77.8%** baseline).

Keep URL and commit-SHA links strictly for human-facing docs (`README.md`) and provenance records:

```markdown
This project follows the [Universal Code v1.0.2](https://monkeyking-hq.github.io/universal-code/UC-v1.0.2.html).
```

Or pin an immutable commit SHA in provenance headers / audit logs (`https://github.com/monkeyking-hq/universal-code/blob/<sha>/UC-v1.0.2.md`) rather than floating `blob/main` URLs.

---

## Nested agent files and relative paths

Markdown resolves relative links against **the file's directory**, not the repository root.

If you vendor at `docs/policies/UC-EMBED-v1.0.2.md` and write that bare path into `system/AGENTS.md`, many tools resolve:

```text
system/docs/policies/UC-EMBED-v1.0.2.md   # does not exist
```

That is a silent break - the same class of failure vendoring was meant to avoid.

### Options (pick one and stay consistent)

**A. Correct relative path per depth**

| File location | Example path to `docs/policies/UC-EMBED-v1.0.2.md` |
|---------------|-----------------------------------------------------|
| Repo root (`AGENTS.md`) | `docs/policies/UC-EMBED-v1.0.2.md` |
| One level down (`system/`, `rest/`, `WebUI/`) | `../docs/policies/UC-EMBED-v1.0.2.md` |
| Two levels down (`modules/foo/`) | `../../docs/policies/UC-EMBED-v1.0.2.md` |

**B. Pin only at the repository root**

Put the UC pin in root `AGENTS.md` (and `CLAUDE.md` / `GEMINI.md` if you use them). Nested module `AGENTS.md` files say:

```markdown
See the repository root AGENTS.md for the Universal Code pin and project-wide agent rules.
```

Best when you already have a "root rules win / module rules specialize" discovery protocol.

**C. Repo-root path as a convention (not a Markdown relative link)**

If agents always open paths from the workspace root, you may use a fixed repo-root string and label it clearly:

```markdown
This project follows the Universal Code v1.0.2 - read repository path docs/policies/UC-EMBED-v1.0.2.md (from repo root; vendored).
```

Do not present that string as a clickable relative Markdown link unless you also fix depth-specific `../` prefixes.

---

## System prompts

Always inline the body of `UC-EMBED-v1.0.2.md` (~3,070 characters / ~405 words; the YAML `hashseal` front matter is optional in a prompt) directly into your `system` / `developer` instruction, or attach `UC-v1.0.2.md` as a knowledge file on surfaces with tight character caps.

Do **not** use a URL-only pin in a system prompt — raw LLM APIs and web chat UIs do not fetch URLs, and our 18-model eval shows URL-only pins (`C`: 76.1%) perform slightly worse than no UC at all (`A`: 77.8%), whereas inlining `UC-EMBED-v1.0.2.md` reaches `85.3%`.

Always name the **version** (`Universal Code v1.0.2`). When you upgrade, re-inline the updated body and bump the version string so audits stay honest.

---

## Vendor and platform setup

### Important note on URLs and length

- **No automatic URL fetching**: Web chat UIs, IDE instruction files (such as GitHub Copilot), and raw API `system` prompts do not fetch external links. If you only paste a URL there, the model never sees the Code.
- **Length**: The body of `UC-EMBED-v1.0.2.md` (excluding the YAML `hashseal` front matter, which is optional on prompt surfaces) is ~3,070 characters. Paste it verbatim wherever the platform allows it. For surfaces with tighter character caps (such as ChatGPT's account-level Custom Instructions), use **Projects** / **Custom GPTs** or attach `UC-v1.0.2.md` as a knowledge file.

### OpenAI (ChatGPT, API, Codex CLI)

- **ChatGPT Web UI**: Account-level Custom Instructions does not support links and has a ~1,500-character limit. Use **ChatGPT Projects** or a **Custom GPT** instead: paste the body of `UC-EMBED-v1.0.2.md` into Instructions, or upload `UC-v1.0.2.md` as a Project/Knowledge file.
- **OpenAI API**: Pass the body of `UC-EMBED-v1.0.2.md` (front matter optional) in the `developer` (or `system`) message.
- **Codex CLI**: Add `UC-EMBED-v1.0.2.md` (inlined or as a vendored local path) to repo `AGENTS.md` or global `~/.codex/AGENTS.md`.

### Anthropic (Claude Web, API, Claude Code)

- **Claude Web / Desktop**: Paste the body of `UC-EMBED-v1.0.2.md` into **Project Instructions** (or upload `UC-v1.0.2.md` to Project Knowledge), or paste it into **Settings -> Profile -> Personal preferences**.
- **Anthropic API**: Pass the body of `UC-EMBED-v1.0.2.md` (front matter optional) in the top-level `system` parameter.
- **Claude Code**: Add to repo `CLAUDE.md` or global `~/.claude/CLAUDE.md`.

### Google (Gemini Web, API, Gemini CLI / Antigravity)

- **Gemini Web UI**: Create a **Gem** and paste the body of `UC-EMBED-v1.0.2.md` into its instructions (or attach `UC-v1.0.2.md` as a knowledge file).
- **Gemini API / Vertex AI**: Pass the body of `UC-EMBED-v1.0.2.md` (front matter optional) in `system_instruction`.
- **Gemini CLI / Antigravity**: Inline the body of `UC-EMBED-v1.0.2.md` in `~/.gemini/GEMINI.md` (global) or in repo `GEMINI.md` / `AGENTS.md`.

### xAI (Grok Web, API)

- **Grok Web UI**: Paste the body of `UC-EMBED-v1.0.2.md` into Project instructions or attach `UC-v1.0.2.md` as a project file.
- **xAI API**: Pass the body of `UC-EMBED-v1.0.2.md` (front matter optional) in the `system` message.

### IDE & Coding Agents (Cursor, GitHub Copilot, Windsurf, Cline)

- **Cursor**: Add to `.cursor/rules/universal-code.mdc` (with `alwaysApply: true`) or `AGENTS.md`.
- **GitHub Copilot**: Inline the body of `UC-EMBED-v1.0.2.md` in `.github/copilot-instructions.md` (Copilot does not fetch external URLs).
- **Windsurf / Cline / other agents**: Inline or reference a local vendored copy in `.windsurfrules`, `.clinerules`, or `AGENTS.md`.

### Local / Open-Weight Models (Ollama, vLLM, LM Studio, llama.cpp)

- **Ollama**: Put the body of `UC-EMBED-v1.0.2.md` in a `Modelfile` `SYSTEM """..."""` block, or pass it in the `system` message via `/v1/chat/completions`.
- **vLLM / LM Studio / OpenAI-compatible servers**: Pass the body of `UC-EMBED-v1.0.2.md` (front matter optional) in the `system` message.

---

## Verify your copy

Every published `UC-*.md` file is sealed and signed with [HashSeal](https://hashseal.ai/). A vendored copy is only verifiable if it is byte-for-byte identical to upstream (front matter included) **and** you check it against a signer key you pinned yourself.

1. **Pin the signer key at vendoring time.** Copy upstream [`.hashseal/allowed_signers`](https://github.com/monkeyking-hq/universal-code/blob/main/.hashseal/allowed_signers) into your repository (for example `.hashseal/allowed_signers`), from the same commit as the UC files. If your repository already has a `.hashseal/allowed_signers` for its own keys, keep the upstream key in a separate file (for example `docs/policies/universal-code.allowed_signers`) and pass that path below, so your own keys cannot vouch for the Code.
2. **Compare the key fingerprint out-of-band.** Run `ssh-keygen -lf .hashseal/allowed_signers` and compare the result with the fingerprint published in [SECURITY.md](SECURITY.md#signing-key):

   ```text
   256 SHA256:NZsnISQXjnHpnVsCyjj0TrXsAe7Z986fAJ49W4P2wX0 monkey@monkeyking.dev (ED25519)
   ```

3. **Verify with a required signature** ([hashseal](https://github.com/monkeyking-hq/hashseal/releases) 0.7.x or later):

   ```sh
   hashseal check --require-signature --allowed-signers .hashseal/allowed_signers docs/policies/UC-EMBED-v1.0.2.md docs/policies/UC-v1.0.2.md
   ```

   A genuine copy passes (exit code `0`):

   ```text
   HashSeal check passed: 2 file(s) ok
   ```

   An edited copy fails (exit code `1`):

   ```text
   HashSeal check failed: 1 issue(s)

     MISMATCH  ./docs/policies/UC-EMBED-v1.0.2.md
               expected: blake3:b08596ed97d63b79a6ac1bbb41ff1296605502c60e7f3f9c705e324496ff249e
               actual:   blake3:de34e148e8baeadbb2a2ad4eaede6de5d7a06f97aa1744a8318ff9f86a353241
   ```

   So does an edited copy that someone re-sealed and re-signed with their own key:

   ```text
   HashSeal check failed: 1 issue(s)

     UNTRUSTED_KEY  ./docs/policies/UC-EMBED-v1.0.2.md
               signer key not in allowed_signers
   ```

4. **Run it in CI** so a later edit to the vendored files fails the build, and re-run it whenever you re-vendor.

> **What does not count as verification**
>
> - `hashseal check --digest-only` only proves the file is **self-consistent**: anyone who edits the text can recompute the digest and write it back. A tampered, re-sealed copy passes `--digest-only`.
> - The public key embedded inside the `hashseal_sig` SSH signature block is **not a trust anchor**: whoever re-signs a file embeds their own key. Trust comes only from the `allowed_signers` file you pinned and checked against an independently published fingerprint.
> - A file with the front matter stripped cannot be verified at all. That is fine for a prompt, but not for the copy you treat as binding.

A `hashseal trust add <file>` helper that pins a signer key and prints its fingerprint is planned for hashseal 0.8.0; the steps above work today on 0.7.x.

---

## What does *not* need to change

- **ASCII hyphen vs em dash** in the pin line is a style choice. Formatters and reviewers do not treat a Unicode em dash as a defect. This repository's own examples use ASCII hyphens (` - `) for simplicity.
- You do **not** need to restate every Foundational Principle in each module `AGENTS.md`. One clear pin (or root pin + module pointer) is enough; use module files for **contextual corollaries** (tools, environments, product rules).

---

## Minimal checklist

- [ ] Version string present (`Universal Code v1.0.2`)
- [ ] Agent surfaces point at **embed**; README points at **full**
- [ ] Production: vendored copy, **Pages** URL, or commit-SHA URL (not only floating `blob/main`)
- [ ] Vendored files have provenance (upstream + version + commit) in a sidecar file, not inside the UC files
- [ ] Vendored UC files are byte-for-byte upstream (front matter intact), upstream `allowed_signers` is pinned, and `hashseal check --require-signature --allowed-signers ...` passes (ideally in CI)
- [ ] Nested pins either use correct `../` depth, root-only pin, or explicit repo-root convention
- [ ] Contextual corollaries documented for this system's tools and risks

---

## Field notes

Real monorepo reviews have flagged:

1. **External live URLs** as a third-party dependency risk (suggest vendor or pin SHA).
2. **Bare repo-root paths** in nested `AGENTS.md` after vendoring (broken relative resolution).

This document exists so adopters can clear those reviews on the first try.
