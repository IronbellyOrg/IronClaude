# Variant 2 (sonnet:refactorer): ruff one version source

Type: spec. Facts below were read from this worktree on 2026-12-22 unless marked UNVERIFIED. Local ruff: `/usr/local/bin/ruff` 0.17.7; `uv` 0.11.8.

## Decision summary

**Source: one tracked file, `.ruff-version` at the repository root, containing `0.17.7`, read by one wrapper script, `scripts/ruff.sh`, which runs `uvx ruff@<that version>`.** Every consumer (CI, pre-commit, `make`, the pr-submit gate, the docs) calls the wrapper; nothing else names a ruff version.

Reason: pre-commit `rev:` and `pyproject.toml` cannot read a file, and the ruff on PATH is a moving target that CI cannot see (Coder is private), so the only way for CI, hooks and a workspace to run the same bytes is one file plus one launcher that fetches exactly that version. This is also the smallest diff: it deletes three pins and adds two files.

Committed answers to the Open Questions:
1. Source: `.ruff-version` (file), not "ruff on PATH with no pin" (CI would then format with whatever uv installs, which is the 2026-11-17 failure again).
2. Consumption: `scripts/ruff.sh` everywhere (section 3). The `dev` extra keeps an unpinned `ruff` entry, because two tests import ruff from the venv (see REQ-3).
3. Release order: this repository first, Coder second. No contract check (section 5).
4. `make lint` / `make format` stay whole-repo; `repro/boundary_fork_repro.py` is reformatted so `ruff format --check .` passes.

## Requirements

- **REQ-1 Single source.** Create `.ruff-version` (one line, `0.17.7`, trailing newline). Check: `cat .ruff-version` prints `0.17.7`, and `git grep -nE '0\.1[5-9]\.[0-9]+' -- pyproject.toml .pre-commit-config.yaml .github/workflows Makefile` prints nothing.
- **REQ-2 Wrapper.** Create `scripts/ruff.sh` (mode 755, `set -euo pipefail`): resolve the repo root from the script path, read and whitespace-strip `.ruff-version`, fail with exit 2 and a message unless it matches `^[0-9]+\.[0-9]+\.[0-9]+$`, then `exec uvx "ruff@${version}" "$@"`. Check: `scripts/ruff.sh --version` prints `ruff 0.17.7`; with `.ruff-version` containing `abc`, it exits 2.
- **REQ-3 `pyproject.toml:50-54`.** Replace the comment and `"ruff==0.15.20"` with `"ruff",  # version authority is .ruff-version; format/lint gates run scripts/ruff.sh`. Why keep it: `tests/cli/eval/test_claude_process_adapter.py:435-443` and `:466-475` run `sys.executable -m ruff`, and `tests/cli/eval/test_ban_import_rule.py:50` runs `uv run ruff check`; both need ruff in the venv, and they only test the TID251 import ban, not formatting. Check: `grep -n 'ruff' pyproject.toml | head -3` shows no `==`; `uv run pytest tests/cli/eval/test_ban_import_rule.py tests/cli/eval/test_claude_process_adapter.py -q` passes.
- **REQ-4 `.pre-commit-config.yaml:126-134`.** Replace the `astral-sh/ruff-pre-commit` block (`rev: v0.15.20`) and its comment (which wrongly names a non-existent `quick-check.yml`) with a `repo: local` hook: `id: ruff-format`, `name: ruff format (version from .ruff-version)`, `entry: scripts/ruff.sh`, `args: [format]`, `language: script`, `files: '^(src|tests)/'`, `types_or: [python, pyi, markdown]`. The `types_or` line is what keeps Markdown in scope; the stock hook's own file types were not read here (UNVERIFIED). Check: `grep -n 'v0.15' .pre-commit-config.yaml` prints nothing; `pre-commit run ruff-format --all-files` exits 0 after REQ-7; staging a Markdown file with a single-quoted Python block makes it fail (UNVERIFIED until run).
- **REQ-5 `.github/workflows/test.yml:96-106`.** Keep the install step (other steps need `[dev]`). Replace `ruff check src/ tests/` (line 102) with `scripts/ruff.sh check src/ tests/` and `ruff format --check src/ tests/` (line 106) with `scripts/ruff.sh format --check src/ tests/`. Check: `git grep -nE '^\s+ruff ' .github/workflows` prints nothing; the `lint` job is green on the PR.
- **REQ-6 `Makefile:50,55`.** Add `RUFF := scripts/ruff.sh` near the top; line 50 becomes `$(RUFF) check .`, line 55 becomes `$(RUFF) format .`. Scope stays the whole repo. Check: `make lint` and `scripts/ruff.sh format --check .` exit 0.
- **REQ-7 Reformat, in the same commit as REQ-1 to REQ-6, with the source version.** First apply the two documentation text edits that touch files in this list (REQ-9, `SKILL.md`), then run `scripts/ruff.sh format` on exactly these seven files, edited under `src/` only, never `.claude/`:
  `src/superclaude/examples/release-spec-template.md`, `src/superclaude/templates/documents/release-spec-template.md`, `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`, `src/superclaude/skills/sc-validate-tests-protocol/SKILL.md`, `src/superclaude/skills/sc-cleanup-audit-protocol/rules/dynamic-use-checklist.md`, `src/superclaude/skills/sc-reflect-protocol/refs/grader-extensions.md`, and `repro/boundary_fork_repro.py` (layout only).
  Then `make sync-dev`; never `git add .claude/`. Checks: `scripts/ruff.sh format --check src/ tests/` reports 0 files; `scripts/ruff.sh format --check .` reports 0; `git diff --stat` shows only the seven files plus the REQ-1 to REQ-9 files; in both release-spec templates `grep -c '{{SC_PLACEHOLDER:' <file>` is unchanged from before (the line `{{SC_PLACEHOLDER:data_model_code}}` becomes `{{SC_PLACEHOLDER: data_model_code}}` at line 140 of the templates version; the grep pattern still matches the spaced form, per the issue analysis).
- **REQ-8 No `exclude` for Markdown.** `pyproject.toml` `[tool.ruff.format] exclude` (lines 185-194, six frozen scorers) is untouched. Check: `grep -n '\.md' pyproject.toml` finds no format exclude.
- **REQ-9 Docs.** (a) `CONTRIBUTING.md:39` and `:46`: use `scripts/ruff.sh check src/ tests/` and add `scripts/ruff.sh format --check src/ tests/` as a fourth pre-PR command with a one-line explanation naming `.ruff-version`. (b) `.github/workflows/README.md:20,55,58,61`: same wrapper commands (line 61 becomes `scripts/ruff.sh format src/ tests/`), plus one sentence: "CI, pre-commit and make read the version from `.ruff-version`." (c) `docs/developer-guide/test-suite-and-ci.md:55`: add "via `scripts/ruff.sh`". (d) `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:356`: VG-4 becomes `scripts/ruff.sh format --check src/ tests/` (keep the sentence that VG-3 green does not imply VG-4 green). Check: `git grep -n 'uv run ruff' -- CONTRIBUTING.md .github src/superclaude/skills/sc-pr-submit-protocol` prints nothing.
- **REQ-10 Verification run.** In a workspace without the dev extra: `scripts/ruff.sh --version`, `scripts/ruff.sh format --check src/ tests/`, `scripts/ruff.sh format --check .`, `make lint`, `make verify-sync`, `uv run pytest tests/unit/test_cli_install.py tests/cli/eval -q`. In CI: the PR's `lint` job green. Record each exit code in the PR body.

## How CI, pre-commit and make consume the version

Same mechanism for all: `scripts/ruff.sh <args>` reads `.ruff-version` and runs `uvx ruff@<version> <args>`.

| Consumer | Exact command | Where |
|---|---|---|
| CI lint job | `scripts/ruff.sh check src/ tests/` and `scripts/ruff.sh format --check src/ tests/` | `test.yml:102,106`; `uv` is already installed by `astral-sh/setup-uv@v10.3.2` (`test.yml:91`) |
| pre-commit | local hook, `entry: scripts/ruff.sh`, `args: [format]` | `.pre-commit-config.yaml` (replaces lines 126-134) |
| make | `$(RUFF) check .`, `$(RUFF) format .` | `Makefile:50,55` |
| `/sc:pr-submit` VG-4 | `scripts/ruff.sh format --check src/ tests/` | SKILL.md:356 |
| VG-3 | `make lint` (unchanged text, now version-pinned through the Makefile) | SKILL.md:355 |

Not used: the ruff setup action's version-file input (its support was not checked, UNVERIFIED, and a wrapper needs no action), `ruff-pre-commit` `rev:` (cannot read a file), `uv run ruff` for gates (falls back to the PATH ruff when the venv has none). Lint rules also move to 0.17.7: `ruff check --no-cache src/ tests/` and `ruff check --no-cache .` both print "All checks passed!" at 0.17.7 (run 2026-12-22), so no lint fixes are needed.

## Contributor outside Coder

They need `uv` (already required by the Makefile and CONTRIBUTING). Running `make lint`, `make format`, `scripts/ruff.sh format --check src/ tests/` or the pre-commit hook downloads and caches exactly 0.17.7 through `uvx`, with no Coder image, no private repository and no credential. Their result is identical to CI's. First run needs network access to the package index; later runs use uv's cache. They never need to install ruff by hand. Bare `ruff` or `uv run ruff format` is not a supported gate and the docs say so (REQ-9).

## Release order on a Coder ruff bump

1. **This repository first.** One PR: change `.ruff-version`, run `scripts/ruff.sh format .`, commit any reformat produced (sync-dev for `src/` files), CI green, merge.
2. **Coder second.** Bump the image's ruff to the value now in IronClaude `.ruff-version` and publish.

Contract check: **none**. Reason: after this change no gate in the repository calls the ruff on PATH, so a mismatch between the image and the file cannot turn any gate red or green differently. A check would only compare two numbers nobody consumes, and CI cannot read the Coder image to compare anyway.

Window in which the two could disagree: from the image publish (step 2) until step 1 merges if the order is reversed, or from the merge of step 1 until step 2 publishes in the right order. In either window only a bare `ruff` typed in a workspace differs from the file. CI, pre-commit, `make` and VG-4 still run the file's version. The window is closed by the rule "every gate goes through `scripts/ruff.sh`", enforced by REQ-5, REQ-6, REQ-9 and the grep checks above; the order in steps 1-2 means the image never advertises a version the repository has not already been reformatted for.

Residual: the two TID251 tests (REQ-3) use the venv's unpinned ruff; they check one lint rule, not formatting.

## Out of scope and the matching Coder change

Out of scope: any edit to the Coder repository (private; not read); an `exclude` for Markdown; changing lint rule selection; new CI jobs; automated bump tooling inside IronClaude.

Matching Coder change (described only): Coder's release step for ruff takes its version from IronClaude's `.ruff-version` (copied by hand or by its Renovate rule; how Coder reads IronClaude is UNVERIFIED) instead of its own independent pin, and its release checklist gains "merge the IronClaude `.ruff-version` PR first". The Coder image then carries the same ruff as the file, so bare `ruff` in a workspace agrees with the gates.

## Risks and open items

- **Owner's earlier choice.** The brief says the 2026-12-09 claim comment records "one Coder-derived version file"; it was not verified here. This spec makes the file live in IronClaude and Coder follow it. If the owner wants Coder to be the authority, the file stays and only the Coder-side direction in section 6 flips.
- **`uvx` needs the package index.** An offline workspace cannot fetch 0.17.7 on first use. No fallback to PATH ruff is added (it would reintroduce the version mismatch). Open: whether the Coder image should pre-warm the uv cache.
- **Version 0.17.7 must exist on the index.** UNVERIFIED (no web research). The workspace has it installed, so REQ-2's check will fail loudly if not.
- **Reformat is version-bound.** Any later `.ruff-version` change may need another reformat; section 5 step 1 covers it.
- **Hook behaviour of `language: script` with `args` and `types_or: markdown`** is UNVERIFIED until REQ-4's check runs.
- **Template text change.** The placeholder line gets a space after the colon; tests found by file name (`tests/unit/test_cli_install.py:111,301`) only list the template, no byte pin (search by name, not exhaustive). REQ-10 runs those tests.
- **Skill edit and reformat touch the same file** (`sc-pr-submit-protocol/SKILL.md`): edit first, format last, so the final bytes are formatted.
