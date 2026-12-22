---
topic: "ruff one version source (issue 618)"
status: merged
base_variant: "opus:architect"
incorporated: ["sonnet:refactorer"]
convergence_score: 0.83
source: seed-brief.md
---

<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant 1 (opus:architect), variant-1-opus-architect.md -->
<!-- Incorporated: Variant 2 (sonnet:refactorer), variant-2-sonnet-refactorer.md, per refactor-plan.md Changes 1, 3, 4, 6; debate-transcript.md per Change 5 -->
<!-- Merge date: 2026-12-22T02:13:15Z -->

# Requirements: one ruff version source for IronClaude (issue 618)

<!-- Source: Base (original) -->
Type: spec. Issue 618 (IronClaude's ruff version drifts from the Coder workspace image). Facts below were re-read in this worktree on 2026-12-22 unless marked UNVERIFIED.

## Decision summary

<!-- Source: Base (original, modified) — first bullet adjusted per Change #1 (one launcher, scripts/ruff.sh, from Variant 2 REQ-2); other bullets unchanged -->
- Source: a new one-line file `.ruff-version` at the repository root, content `0.17.7` plus a newline (the version `/usr/local/bin/ruff --version` prints in the workspace today). Every consumer in this repository runs ruff through one launcher, `scripts/ruff.sh` (REQ-2), which validates the file and runs `uvx "ruff@<file content>"`; the one exception is the installed `/sc:pr-submit` skill, which runs `uvx "ruff@$(cat .ruff-version)"` inline with a fallback (REQ-9(c)). Nothing else in the repository names a ruff version.
- Reason: a plain file is the only form that CI, pre-commit, make, tests, the pr-submit skill and the Coder image build can all read without parsing TOML and without a credential for the private Coder repository, and running it through `uvx` makes every gate independent of whichever ruff happens to be on PATH.
- Direction: the version flows from IronClaude to Coder (Coder reads this file), not the other way, so no second copy exists that a contract check would have to compare.
- Rejected: "ruff on PATH, no pin" (CI has no Coder image, so it fails the same-version constraint); keeping `ruff==X` in `pyproject.toml` as the source (Coder would have to parse an optional-dependency list, and pre-commit cannot read it).

## Requirements

<!-- Source: Base (original) — base REQ-1, number unchanged -->
- **REQ-1 Single source.** Add `/.ruff-version` containing exactly `0.17.7\n`. Check: `grep -xE '[0-9]+\.[0-9]+\.[0-9]+' .ruff-version` prints one line and `wc -l < .ruff-version` prints `1`.

<!-- Source: Variant 2 (sonnet:refactorer), REQ-2 "Wrapper" — merged per Change #1 -->
- **REQ-2 Launcher.** Create `scripts/ruff.sh` (mode 755, `set -euo pipefail`): resolve the repo root from the script path, read and whitespace-strip `.ruff-version`, fail with exit 2 and a message unless it matches `^[0-9]+\.[0-9]+\.[0-9]+$`, then `exec uvx "ruff@${version}" "$@"`. CI, pre-commit, `make`, the tests in REQ-7 and the commands in REQ-8 and REQ-13 call it; the `/sc:pr-submit` skill does not (REQ-9(c)). Check: `scripts/ruff.sh --version` prints `ruff 0.17.7`; with `.ruff-version` containing `abc`, it exits 2.

<!-- Source: Base (original) — base REQ-2, renumbered to REQ-3 after Change #1 inserted REQ-2 -->
- **REQ-3 pyproject.toml.** Delete the comment and pin at `pyproject.toml:50-54` (`"ruff==0.15.20"`) with no replacement entry; ruff leaves the `dev` extra. An unpinned `ruff` entry is rejected: it would put a floating ruff in `.venv/bin` that `uv run ruff` and `python -m ruff` would pick first. `[tool.ruff]` and `[tool.ruff.format] exclude` (lines 175-194) stay unchanged. Check: `grep -n ruff== pyproject.toml` prints nothing.

<!-- Source: Base (original) — base REQ-3, renumbered to REQ-4; the hook it points to is changed in section 3 per Change #1 -->
- **REQ-4 .pre-commit-config.yaml.** Replace lines 126-134 (the stale comment naming the missing `quick-check.yml`, the `astral-sh/ruff-pre-commit` repo and `rev: v0.15.20`) with the local hook in section 3. Check: `grep -nE 'ruff-pre-commit|quick-check|v0\.15' .pre-commit-config.yaml` prints nothing; `pre-commit run ruff-format --all-files` passes.

<!-- Source: Base (original, modified) — base REQ-4, renumbered to REQ-5; commands per Change #1; check replaced per Change #6 (Variant 2 REQ-5 check form) to resolve the base contradiction with the retained step names "Run ruff linter" and "Check ruff formatting" -->
- **REQ-5 test.yml.** In the `lint` job, change the two steps at `.github/workflows/test.yml:100-106` to the `scripts/ruff.sh` commands in section 3. The `uv pip install -e ".[dev]"` lines (29, 72, 98, 181) stay. Check: `git grep -nE '^\s+(uvx )?ruff ' .github/workflows` prints nothing and `grep -c 'scripts/ruff.sh' .github/workflows/test.yml` prints `2`.

<!-- Source: Base (original, modified) — base REQ-5, renumbered to REQ-6; RUFF now points at the launcher per Change #1 -->
- **REQ-6 Makefile.** Add `RUFF := scripts/ruff.sh` near the top; `Makefile:50` becomes `$(RUFF) check .` and `Makefile:55` becomes `$(RUFF) format .`. Scope stays the whole repository. Check: `make lint` exits 0 in a checkout where `.venv/bin/ruff` does not exist.

<!-- Source: Base (original, modified) — base REQ-6, renumbered to REQ-7; command lists call the launcher path per Change #1 -->
- **REQ-7 Tests that call ruff.** Two test files need a ruff from the venv today and break once REQ-3 lands: `tests/cli/eval/test_claude_process_adapter.py:435-448` and `:466-475` (`sys.executable -m ruff check`) and `tests/cli/eval/test_ban_import_rule.py:49-55` (`uv run ruff check`). Change each command list to `[str(REPO_ROOT / "scripts" / "ruff.sh"), "check", ...]`, so the tests run the same ruff as CI. Check: `uv run pytest tests/cli/eval/test_claude_process_adapter.py tests/cli/eval/test_ban_import_rule.py -v` passes with no ruff in the venv.

<!-- Source: Base (original, modified) — base REQ-8, number unchanged; "edit first, format last" ordering added per Change #3 (Variant 2 REQ-7 and Risks); command runs through the launcher per Change #1 -->
- **REQ-8 Reformat, same change.** In the same pull request as REQ-1 to REQ-7, apply every docs and skill text edit (REQ-9) before running the reformat, so the final bytes are formatted. Then run `scripts/ruff.sh format --force-exclude` on exactly these seven paths: `src/superclaude/examples/release-spec-template.md`, `src/superclaude/templates/documents/release-spec-template.md`, `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`, `src/superclaude/skills/sc-validate-tests-protocol/SKILL.md`, `src/superclaude/skills/sc-cleanup-audit-protocol/rules/dynamic-use-checklist.md`, `src/superclaude/skills/sc-reflect-protocol/refs/grader-extensions.md`, `repro/boundary_fork_repro.py`. No `exclude` for `*.md` is added. Then `make sync-dev`; stage only `src/` and `repro/`, never `.claude/`. The accepted text change: `{{SC_PLACEHOLDER:data_model_code}}` becomes `{{SC_PLACEHOLDER: data_model_code}}` at `src/superclaude/examples/release-spec-template.md:142` and `src/superclaude/templates/documents/release-spec-template.md:140`; no `.py` file in `src/`, `tests/` or `scripts/` parses `SC_PLACEHOLDER` (Grep, 0 hits). Check: the reformat diff touches only those seven files; `repro/boundary_fork_repro.py` changes layout only (blank line, wrapped calls, comment spacing, as printed by the check on 2026-12-22).

<!-- Source: Base (original, modified) — base REQ-9, number unchanged; (a) and (b) use the launcher per Change #1; (c) keeps the base fallback per Change #3 (C-005); (d) added from Variant 2 REQ-9(c) per Change #3 (C-008) -->
- **REQ-9 Docs.** (a) `CONTRIBUTING.md:36-46`: the pre-PR block uses `scripts/ruff.sh check src/ tests/`, adds the matching `scripts/ruff.sh format --check src/ tests/` line, and adds four sentences: the version lives in `.ruff-version`; CI reads the same file through `scripts/ruff.sh`; outside Coder you need only uv; on a bump IronClaude changes first (section 5). (b) `.github/workflows/README.md:20` names `.ruff-version`, and lines 55, 58, 61 use the `scripts/ruff.sh` form. (c) `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:356` (VG-4) reads: run `uvx "ruff@$(cat .ruff-version)" format --check src/ tests/` when the repository root has `.ruff-version`, otherwise `uv run ruff format --check src/ tests/`. The skill is installed into other projects, so it must keep the fallback and name no repository path; it does not call `scripts/ruff.sh`. (d) `docs/developer-guide/test-suite-and-ci.md:55` names the wrapper commands (`scripts/ruff.sh check src/ tests/` and `scripts/ruff.sh format --check src/ tests/`). Check: `grep -n 'ruff-version' CONTRIBUTING.md .github/workflows/README.md src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` hits all three files, and `grep -n 'scripts/ruff.sh' docs/developer-guide/test-suite-and-ci.md` hits line 55.

<!-- Source: Debate transcript, "Items the advocates added" (1) to (3) and issue requirements REQ-618001, REQ-618002, REQ-618004 — merged per Change #5 (a), (b), (c) -->
- **REQ-10 Decision record.** (a) The pull request body and the result file state the chosen option (an IronClaude-owned `.ruff-version`, read through `scripts/ruff.sh`) and the reason (section 1); the coordinator copies them to the issue (REQ-618001). (b) `uv.lock` is not tracked (`.gitignore:176` and `:229` list it; `git ls-files uv.lock` prints nothing), so it is not a pin site and needs no edit (REQ-618002). (c) Six of the twelve files named in the issue no longer exist (both `sc-cli-portify-protocol/refs/*.md`, both `sc-roadmap-protocol/refs/*.md` and both `tests/roadmap/fixtures/recurrence/*` files); the six present Markdown files plus `repro/boundary_fork_repro.py` are the reformat set of REQ-8 (REQ-618004). Check: the pull request body names `.ruff-version`, the reason, the untracked `uv.lock` and the six missing files.

<!-- Source: Debate transcript, "Items the advocates added" (4) — merged per Change #5 (d) -->
- **REQ-11 Docstring.** Update the docstring at `src/superclaude/pr_submit/fsm.py:551`, which names `uv run ruff format --check` as the VG-4 command, so it names the VG-4 command of REQ-9(c) (the file-pinned form, with the `uv run ruff` fallback). Text only, no behaviour. Check: `grep -n 'ruff-version' src/superclaude/pr_submit/fsm.py` hits the docstring; `make test` passes (REQ-13).

<!-- Source: Debate transcript, A-002 discussion (both advocates QUALIFY) — merged per Change #5 (e) -->
- **REQ-12 The issue's literal command.** In the contributor docs of REQ-9(a), say that the literal REQ-618005 command `uv run ruff format --check src/ tests/` equals the gate only while the workspace ruff equals `.ruff-version` (that is, after the Coder change in section 6), and that the criterion text needs amending on the issue. Check: `grep -n 'uv run ruff format --check' CONTRIBUTING.md` hits that sentence.

<!-- Source: Base (original, modified) — base REQ-10, renumbered to REQ-13; pytest list shortened per Change #2; format commands run through the launcher per Change #1 -->
- **REQ-13 Verification run.** All pass, in a workspace where `.venv/bin/ruff` does not exist: `scripts/ruff.sh format --check src/ tests/`; `scripts/ruff.sh format --check .`; `make lint`; `make sync-dev && make verify-sync`; `uv run pytest tests/cli/eval/ tests/unit/test_cli_install.py -v`; `make test`; `pre-commit run ruff-format --all-files` followed by `git status --porcelain src/superclaude/cli/review/decide/eval/` printing nothing (the frozen scorers are untouched). Then the `lint` job of `test.yml` is green on the pull request. Measured on 2026-12-22 before the change: `ruff check` at 0.17.7 already passes on `src/ tests/` and on `.`; `format --check` flags 6 files on `src/ tests/` and 7 on `.`.

## How CI, pre-commit and make consume the version

<!-- Source: Base (original, modified) — restructured per Change #1 (Variant 2, "How CI, pre-commit and make consume the version": one launcher for every consumer); base uvx verification sentence kept -->
One mechanism for every consumer in this repository: `scripts/ruff.sh` (REQ-2) reads and validates `.ruff-version`, then runs `uvx ruff@<version>`, which runs that exact ruff release from PyPI in a cached, throwaway tool environment, separate from the project venv. Verified here: `uvx ruff@0.17.7 --version` printed `ruff 0.17.7` with uv 0.11.8. The one exception is the `/sc:pr-submit` skill's VG-4 text (REQ-9(c)): the skill is installed into other projects, so it runs `uvx "ruff@$(cat .ruff-version)"` inline when the file exists and falls back otherwise; it never calls `scripts/ruff.sh`.

| Consumer | Exact command |
|---|---|
| CI, `lint` job, step "Run ruff linter" | `scripts/ruff.sh check src/ tests/` |
| CI, `lint` job, step "Check ruff formatting" | `scripts/ruff.sh format --check src/ tests/` |
| `make lint` | `$(RUFF) check .` with `RUFF := scripts/ruff.sh` |
| `make format` | `$(RUFF) format .` |
| pre-commit | local hook, below |
| pr-submit VG-3 / VG-4 | VG-3 is `make lint` (follows the Makefile, so it runs the launcher); VG-4 as in REQ-9(c) (inline `uvx`, not the launcher) |
| tests (REQ-7) | `scripts/ruff.sh check ...` (path built from `REPO_ROOT`) |

<!-- Source: Base (original, modified) — hook entry changed per Change #1: `entry: scripts/ruff.sh format --force-exclude`, `language: system` and the base `files:` regex kept, `bash -c` dropped -->
Pre-commit hook (replaces `.pre-commit-config.yaml:126-134`):

```yaml
  # ruff version comes from .ruff-version (the only place it is named), read by scripts/ruff.sh; CI uses the same launcher.
  - repo: local
    hooks:
      - id: ruff-format
        name: ruff format (.ruff-version)
        entry: scripts/ruff.sh format --force-exclude
        language: system
        files: '^(src|tests)/.*\.(py|pyi|md)$'
```

<!-- Source: Base (original) -->
`--force-exclude` is required: pre-commit passes file names explicitly, and without it ruff would format the six frozen eval scorers that `pyproject.toml:185-194` excludes (the flag exists: `ruff format --help`, line 70). The `.md` suffix keeps Markdown in scope; ruff 0.17.7 formats a Markdown file passed by name (checked: `ruff format --check src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` reported it would reformat it). The CI and pre-commit scope stays `src/ tests/`; `make` stays whole-repository. Answer to the open question on `make`: `make lint` and `make format` keep `.` because after REQ-8 `format --check .` passes; only the binary changes.

<!-- Source: Base (original, modified) — requirement reference renumbered (base REQ-2 is now REQ-3) after Change #1 -->
The `dev` extra drops ruff (REQ-3). `scripts/dependency_baseline.txt:60` still lists `ruff`; it is an allow-list (installed packages must be a subset), so the extra line is harmless and is left alone.

## Contributor outside Coder

<!-- Source: Base (original, modified) — bash now needed for scripts/ruff.sh, and CONTRIBUTING names the launcher form, per Change #1 -->
- Needs only `uv` (already required by `make install` and every `make` target) and `bash` for `scripts/ruff.sh`, which the pre-commit hook and every `make` gate call. No Coder image, no credential, no `ruff` on PATH.
- Gets the same ruff as CI: the first `make lint`, pre-commit run or `scripts/ruff.sh` command downloads the version in `.ruff-version` from PyPI into the uv cache; later runs are offline from the cache.
- A ruff installed on their PATH, or by an editor plugin, is never used by a gate. If they run a bare `ruff`, they may see a different result; CONTRIBUTING (REQ-9a) says to use the `scripts/ruff.sh` form.

## Release order on a Coder ruff bump

<!-- Source: Base (original) -->
IronClaude changes first; Coder follows.

<!-- Source: Base (original, modified) — step 1 format command runs through the launcher per Change #1 -->
1. One IronClaude pull request (branch from `origin/integration`) changes `.ruff-version` to the new version, runs `scripts/ruff.sh format .` with that version, and commits the file plus the reformatted files together. CI runs the new version on that pull request, so it is green only if the reformat matches.
2. The pull request merges into `integration`, later reaches `master` by the normal release.
3. Coder's image build reads `.ruff-version` from IronClaude `master` and installs that version as `/usr/local/bin/ruff` (section 6). New workspaces get it on the next rebuild.

<!-- Source: Base (original, modified) — sentence on the in-repository test replaced per Change #2 -->
Contract check: none across repositories. IronClaude CI cannot read the private Coder repository, and with Coder reading this file there is no second copy to compare. The grep checks in REQ-1 and REQ-3 to REQ-6 keep the one copy single. The described Coder change includes a build-time check on the Coder side (section 6).

<!-- Source: Base (original, modified) — gate list renumbered (base REQ-6 is now REQ-7) and launcher named per Change #1; UNVERIFIED marker kept -->
Disagreement windows, exactly:

- Gates (CI, pre-commit, `make`, VG-3, VG-4, the tests in REQ-7): no window. In CI and in a workspace they all run `uvx ruff@<the checked-out .ruff-version>` (through `scripts/ruff.sh`, or inline for VG-4), so the same commit always gets the same ruff.
- Bare `ruff` on a workspace PATH: differs from the file from the moment the bump pull request merges into `integration` until that workspace runs a Coder image built after the commit reached `master`. Closed by step 3 and the workspace rebuild; no gate depends on it during the window.
- A feature branch cut before the bump: its own `.ruff-version` is old, while the pull request's CI checks out the merge with `integration` (GitHub's default `pull_request` checkout, UNVERIFIED here) and uses the new version. Closed by the mandatory pre-PR rebase onto `origin/integration` (CLAUDE.md, "Pre-PR checks", step 2), after which local and CI read the same file.

<!-- Source: Base (original) -->
If Coder bumps its own pin before IronClaude (the old habit), nothing in IronClaude breaks: gates ignore PATH ruff. The Coder-side check in section 6 makes that bump fail its build instead.

## Out of scope and the matching Coder change

<!-- Source: Base (original) -->
Out of scope: any edit to the private Coder repository; CI scope widening beyond `src/ tests/`; changes to `scripts/dependency_baseline.txt`; lint-rule changes.

Matching Coder change (described, not made), as its own Coder pull request merged after the IronClaude change reaches `master`:

- The image build stops naming a ruff version. It fetches `.ruff-version` from IronClaude `master` and installs exactly that version as `/usr/local/bin/ruff`.
- The build then runs `ruff --version` and fails unless it prints `ruff <file content>`.
- Coder's Renovate (or whatever bumps ruff there today) stops bumping ruff; ruff bumps start as IronClaude pull requests (section 5, step 1).
- Precedent, UNVERIFIED (memory note, not a repository file): Coder already fetches `ccsession-models.json` live from IronClaude `master`; the ruff fetch would reuse that path. Whether the fetch needs a read token depends on IronClaude's visibility, which is UNVERIFIED: the repository's CLAUDE.md calls it a private fork, a memory note says it is public.

<!-- Source: Variant 2 (sonnet:refactorer), Risks and open items ("`uvx` needs the package index") — merged per Change #4 -->
- Open: whether the image should also pre-warm the uv cache with the version in `.ruff-version`, so a workspace's first gate run needs no PyPI access (risk 2).

## Risks and open items

<!-- Source: Base (original) — risk 1 kept word for word -->
1. **Direction vs the owner's recorded choice (UNVERIFIED).** The seed brief says the 2026-12-09 claim comment records "one Coder-derived version file". If that means Coder's process writes `.ruff-version` into IronClaude, sections 2 to 4 stay as written; only section 5 and 6 flip (Coder bumps first, its bot opens the IronClaude pull request with the reformat). The owner should confirm which direction.

<!-- Source: Base (original, modified) — one sentence appended per Change #4 (Variant 2, Risks and open items) -->
2. **Network on first use.** `uvx` needs PyPI the first time per version, in CI and on each machine. A PyPI outage turns the CI lint job red; an offline contributor cannot run gates until the cache holds the version. Open: whether the Coder image should pre-warm the uv cache with that version (section 6); no fallback to PATH ruff is added, because it would bring back the version mismatch.

<!-- Source: Base (original, modified) — now covers the launcher instead of the `bash -c` hook entry, per Change #1 risk note -->
3. **Windows contributors.** `scripts/ruff.sh` is a bash script, and the pre-commit hook, `make` and CI all call it; it works under Git Bash and WSL, not plain `cmd` (UNVERIFIED, no Windows host checked).

<!-- Source: Base (original) -->
4. **Version sensitivity.** Any later bump must reformat with the new version in the same pull request (section 5, step 1). A bump to a ruff that adds new formatted file types (beyond Markdown) can widen the diff; the bump pull request shows it.

<!-- Source: Base (original, modified) — requirement references renumbered (base REQ-6 is now REQ-7, base REQ-10 is now REQ-13) after Changes #1 and #2 -->
5. **Hidden ruff callers.** The search for callers that need ruff in the venv was a Grep of `tests/` for `pre-commit-config`, `ruff==` and `"ruff"`; it found the two files in REQ-7. A caller built from a different string would only show up as a failure in REQ-13's `make test`.

<!-- Source: Base (original) -->
6. **Template text change.** The space added inside `{{SC_PLACEHOLDER: data_model_code}}` is in an installed template; the template's own `grep -c '{{SC_PLACEHOLDER:'` still matches it, and no Python parser of the placeholder exists (Grep, 0 hits). A user who copied the old template is not affected.
7. **Workspace version drift before merge.** If Coder moves past 0.17.7 before this lands, set `.ruff-version` to whatever the workspace prints at implementation time and rerun REQ-8 with it; the seven files may differ.

<!-- Source: Debate transcript, A-002 discussion and "Issue requirements left open" (REQ-618005) — merged per Change #5 (Risks target) -->
8. **The issue's literal command.** Once ruff leaves the venv (REQ-3), REQ-618005's literal `uv run ruff format --check src/ tests/` runs the PATH ruff, so it agrees with the gates only after the Coder image installs from `.ruff-version` (section 6). Until the criterion text is amended on the issue (REQ-12), the criterion is met by the file-pinned gate, not by the literal command.
