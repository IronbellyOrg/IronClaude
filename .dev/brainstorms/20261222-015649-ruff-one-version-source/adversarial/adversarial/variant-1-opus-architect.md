# Variant 1 (opus:architect): ruff one version source

Type: spec. Issue 618 (IronClaude's ruff version drifts from the Coder workspace image). Facts below were re-read in this worktree on 2026-12-22 unless marked UNVERIFIED.

## Decision summary

- Source: a new one-line file `.ruff-version` at the repository root, content `0.17.7` plus a newline (the version `/usr/local/bin/ruff --version` prints in the workspace today). Every consumer runs ruff as `uvx "ruff@$(cat .ruff-version)"`; nothing else in the repository names a ruff version.
- Reason: a plain file is the only form that CI, pre-commit, make, tests, the pr-submit skill and the Coder image build can all read without parsing TOML and without a credential for the private Coder repository, and running it through `uvx` makes every gate independent of whichever ruff happens to be on PATH.
- Direction: the version flows from IronClaude to Coder (Coder reads this file), not the other way, so no second copy exists that a contract check would have to compare.
- Rejected: "ruff on PATH, no pin" (CI has no Coder image, so it fails the same-version constraint); keeping `ruff==X` in `pyproject.toml` as the source (Coder would have to parse an optional-dependency list, and pre-commit cannot read it).

## Requirements

- **REQ-1 Single source.** Add `/.ruff-version` containing exactly `0.17.7\n`. Check: `grep -xE '[0-9]+\.[0-9]+\.[0-9]+' .ruff-version` prints one line and `wc -l < .ruff-version` prints `1`.
- **REQ-2 pyproject.toml.** Delete the comment and pin at `pyproject.toml:50-54` (`"ruff==0.15.20"`) with no replacement entry; ruff leaves the `dev` extra. An unpinned `ruff` entry is rejected: it would put a floating ruff in `.venv/bin` that `uv run ruff` and `python -m ruff` would pick first. `[tool.ruff]` and `[tool.ruff.format] exclude` (lines 175-194) stay unchanged. Check: `grep -n ruff== pyproject.toml` prints nothing.
- **REQ-3 .pre-commit-config.yaml.** Replace lines 126-134 (the stale comment naming the missing `quick-check.yml`, the `astral-sh/ruff-pre-commit` repo and `rev: v0.15.20`) with the local hook in section 3. Check: `grep -nE 'ruff-pre-commit|quick-check|v0\.15' .pre-commit-config.yaml` prints nothing; `pre-commit run ruff-format --all-files` passes.
- **REQ-4 test.yml.** In the `lint` job, change the two steps at `.github/workflows/test.yml:100-106` to the commands in section 3. The `uv pip install -e ".[dev]"` lines (29, 72, 98, 181) stay. Check: `grep -n 'ruff' .github/workflows/test.yml` shows only lines that contain `.ruff-version`.
- **REQ-5 Makefile.** Add `RUFF := uvx ruff@$(shell cat .ruff-version)` near the top; `Makefile:50` becomes `$(RUFF) check .` and `Makefile:55` becomes `$(RUFF) format .`. Scope stays the whole repository. Check: `make lint` exits 0 in a checkout where `.venv/bin/ruff` does not exist.
- **REQ-6 Tests that call ruff.** Two test files need a ruff from the venv today and break once REQ-2 lands: `tests/cli/eval/test_claude_process_adapter.py:435-448` and `:466-475` (`sys.executable -m ruff check`) and `tests/cli/eval/test_ban_import_rule.py:49-55` (`uv run ruff check`). Change each command list to `["uvx", f"ruff@{RUFF_VERSION}", "check", ...]`, with `RUFF_VERSION = (REPO_ROOT / ".ruff-version").read_text().strip()`. Check: `uv run pytest tests/cli/eval/test_claude_process_adapter.py tests/cli/eval/test_ban_import_rule.py -v` passes with no ruff in the venv.
- **REQ-7 Guard test.** Add `tests/test_ruff_version_source.py` (one file, three asserts): `.ruff-version` matches REQ-1; none of `pyproject.toml`, `.pre-commit-config.yaml`, `.github/workflows/test.yml`, `Makefile` contains `ruff==`, `ruff@0`, `ruff@1` or `ruff-pre-commit`; each of the last three contains the string `.ruff-version`. This is the in-repository contract check that keeps "one place" true. Check: the test passes, and fails if `"ruff==0.17.7"` is put back into `pyproject.toml`.
- **REQ-8 Reformat, same change.** In the same pull request as REQ-1 to REQ-7, run `uvx "ruff@$(cat .ruff-version)" format --force-exclude` on exactly these seven paths: `src/superclaude/examples/release-spec-template.md`, `src/superclaude/templates/documents/release-spec-template.md`, `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`, `src/superclaude/skills/sc-validate-tests-protocol/SKILL.md`, `src/superclaude/skills/sc-cleanup-audit-protocol/rules/dynamic-use-checklist.md`, `src/superclaude/skills/sc-reflect-protocol/refs/grader-extensions.md`, `repro/boundary_fork_repro.py`. No `exclude` for `*.md` is added. Then `make sync-dev`; stage only `src/` and `repro/`, never `.claude/`. The accepted text change: `{{SC_PLACEHOLDER:data_model_code}}` becomes `{{SC_PLACEHOLDER: data_model_code}}` at `src/superclaude/examples/release-spec-template.md:142` and `src/superclaude/templates/documents/release-spec-template.md:140`; no `.py` file in `src/`, `tests/` or `scripts/` parses `SC_PLACEHOLDER` (Grep, 0 hits). Check: the reformat diff touches only those seven files; `repro/boundary_fork_repro.py` changes layout only (blank line, wrapped calls, comment spacing, as printed by the check on 2026-12-22).
- **REQ-9 Docs.** (a) `CONTRIBUTING.md:36-46`: the pre-PR block uses `uvx "ruff@$(cat .ruff-version)" check src/ tests/`, adds the matching `format --check src/ tests/` line, and adds four sentences: the version lives in `.ruff-version`; CI reads the same file; outside Coder you need only uv; on a bump IronClaude changes first (section 5). (b) `.github/workflows/README.md:20` names `.ruff-version`, and lines 55, 58, 61 use the `uvx` form. (c) `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:356` (VG-4) reads: run `uvx "ruff@$(cat .ruff-version)" format --check src/ tests/` when the repository root has `.ruff-version`, otherwise `uv run ruff format --check src/ tests/`. The skill is installed into other projects, so it must keep the fallback and name no repository path. Check: `grep -n 'ruff-version' CONTRIBUTING.md .github/workflows/README.md src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` hits all three files.
- **REQ-10 Verification run.** All pass, in a workspace where `.venv/bin/ruff` does not exist: `uvx "ruff@$(cat .ruff-version)" format --check src/ tests/`; `uvx "ruff@$(cat .ruff-version)" format --check .`; `make lint`; `make sync-dev && make verify-sync`; `uv run pytest tests/test_ruff_version_source.py tests/cli/eval/ tests/unit/test_cli_install.py -v`; `make test`; `pre-commit run ruff-format --all-files` followed by `git status --porcelain src/superclaude/cli/review/decide/eval/` printing nothing (the frozen scorers are untouched). Then the `lint` job of `test.yml` is green on the pull request. Measured on 2026-12-22 before the change: `ruff check` at 0.17.7 already passes on `src/ tests/` and on `.`; `format --check` flags 6 files on `src/ tests/` and 7 on `.`.

## How CI, pre-commit and make consume the version

One mechanism for every consumer: `uvx ruff@<version>` runs that exact ruff release from PyPI in a cached, throwaway tool environment, separate from the project venv. Verified here: `uvx ruff@0.17.7 --version` printed `ruff 0.17.7` with uv 0.11.8.

| Consumer | Exact command |
|---|---|
| CI, `lint` job, step "Run ruff linter" | `uvx "ruff@$(cat .ruff-version)" check src/ tests/` |
| CI, `lint` job, step "Check ruff formatting" | `uvx "ruff@$(cat .ruff-version)" format --check src/ tests/` |
| `make lint` | `$(RUFF) check .` with `RUFF := uvx ruff@$(shell cat .ruff-version)` |
| `make format` | `$(RUFF) format .` |
| pre-commit | local hook, below |
| pr-submit VG-3 / VG-4 | VG-3 is `make lint` (follows the Makefile); VG-4 as in REQ-9(c) |
| tests (REQ-6) | `uvx ruff@<file content> check ...` |

Pre-commit hook (replaces `.pre-commit-config.yaml:126-134`):

```yaml
  # ruff version comes from .ruff-version (the only place it is named); CI uses the same file.
  - repo: local
    hooks:
      - id: ruff-format
        name: ruff format (.ruff-version)
        entry: bash -c 'exec uvx "ruff@$(cat .ruff-version)" format --force-exclude "$@"' --
        language: system
        files: '^(src|tests)/.*\.(py|pyi|md)$'
```

`--force-exclude` is required: pre-commit passes file names explicitly, and without it ruff would format the six frozen eval scorers that `pyproject.toml:185-194` excludes (the flag exists: `ruff format --help`, line 70). The `.md` suffix keeps Markdown in scope; ruff 0.17.7 formats a Markdown file passed by name (checked: `ruff format --check src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` reported it would reformat it). The CI and pre-commit scope stays `src/ tests/`; `make` stays whole-repository. Answer to the open question on `make`: `make lint` and `make format` keep `.` because after REQ-8 `format --check .` passes; only the binary changes.

The `dev` extra drops ruff (REQ-2). `scripts/dependency_baseline.txt:60` still lists `ruff`; it is an allow-list (installed packages must be a subset), so the extra line is harmless and is left alone.

## Contributor outside Coder

- Needs only `uv` (already required by `make install` and every `make` target) and `bash` for the pre-commit hook. No Coder image, no credential, no `ruff` on PATH.
- Gets the same ruff as CI: the first `make lint`, pre-commit run or `uvx` command downloads the version in `.ruff-version` from PyPI into the uv cache; later runs are offline from the cache.
- A ruff installed on their PATH, or by an editor plugin, is never used by a gate. If they run a bare `ruff`, they may see a different result; CONTRIBUTING (REQ-9a) says to use the `uvx` form.

## Release order on a Coder ruff bump

IronClaude changes first; Coder follows.

1. One IronClaude pull request (branch from `origin/integration`) changes `.ruff-version` to the new version, runs `uvx "ruff@$(cat .ruff-version)" format .` with that version, and commits the file plus the reformatted files together. CI runs the new version on that pull request, so it is green only if the reformat matches.
2. The pull request merges into `integration`, later reaches `master` by the normal release.
3. Coder's image build reads `.ruff-version` from IronClaude `master` and installs that version as `/usr/local/bin/ruff` (section 6). New workspaces get it on the next rebuild.

Contract check: none across repositories. IronClaude CI cannot read the private Coder repository, and with Coder reading this file there is no second copy to compare. The in-repository guard (REQ-7) keeps the one copy single. The described Coder change includes a build-time check on the Coder side (section 6).

Disagreement windows, exactly:

- Gates (CI, pre-commit, `make`, VG-3, VG-4, the tests in REQ-6): no window. In CI and in a workspace they all run `uvx ruff@<the checked-out .ruff-version>`, so the same commit always gets the same ruff.
- Bare `ruff` on a workspace PATH: differs from the file from the moment the bump pull request merges into `integration` until that workspace runs a Coder image built after the commit reached `master`. Closed by step 3 and the workspace rebuild; no gate depends on it during the window.
- A feature branch cut before the bump: its own `.ruff-version` is old, while the pull request's CI checks out the merge with `integration` (GitHub's default `pull_request` checkout, UNVERIFIED here) and uses the new version. Closed by the mandatory pre-PR rebase onto `origin/integration` (CLAUDE.md, "Pre-PR checks", step 2), after which local and CI read the same file.

If Coder bumps its own pin before IronClaude (the old habit), nothing in IronClaude breaks: gates ignore PATH ruff. The Coder-side check in section 6 makes that bump fail its build instead.

## Out of scope and the matching Coder change

Out of scope: any edit to the private Coder repository; CI scope widening beyond `src/ tests/`; changes to `scripts/dependency_baseline.txt`; lint-rule changes.

Matching Coder change (described, not made), as its own Coder pull request merged after the IronClaude change reaches `master`:

- The image build stops naming a ruff version. It fetches `.ruff-version` from IronClaude `master` and installs exactly that version as `/usr/local/bin/ruff`.
- The build then runs `ruff --version` and fails unless it prints `ruff <file content>`.
- Coder's Renovate (or whatever bumps ruff there today) stops bumping ruff; ruff bumps start as IronClaude pull requests (section 5, step 1).
- Precedent, UNVERIFIED (memory note, not a repository file): Coder already fetches `ccsession-models.json` live from IronClaude `master`; the ruff fetch would reuse that path. Whether the fetch needs a read token depends on IronClaude's visibility, which is UNVERIFIED: the repository's CLAUDE.md calls it a private fork, a memory note says it is public.

## Risks and open items

1. **Direction vs the owner's recorded choice (UNVERIFIED).** The seed brief says the 2026-12-09 claim comment records "one Coder-derived version file". If that means Coder's process writes `.ruff-version` into IronClaude, sections 2 to 4 stay as written; only section 5 and 6 flip (Coder bumps first, its bot opens the IronClaude pull request with the reformat). The owner should confirm which direction.
2. **Network on first use.** `uvx` needs PyPI the first time per version, in CI and on each machine. A PyPI outage turns the CI lint job red; an offline contributor cannot run gates until the cache holds the version.
3. **Windows contributors.** The pre-commit hook uses `bash -c`; it works under Git Bash and WSL, not plain `cmd` (UNVERIFIED, no Windows host checked).
4. **Version sensitivity.** Any later bump must reformat with the new version in the same pull request (section 5, step 1). A bump to a ruff that adds new formatted file types (beyond Markdown) can widen the diff; the bump pull request shows it.
5. **Hidden ruff callers.** The search for callers that need ruff in the venv was a Grep of `tests/` for `pre-commit-config`, `ruff==` and `"ruff"`; it found the two files in REQ-6. A caller built from a different string would only show up as a failure in REQ-10's `make test`.
6. **Template text change.** The space added inside `{{SC_PLACEHOLDER: data_model_code}}` is in an installed template; the template's own `grep -c '{{SC_PLACEHOLDER:'` still matches it, and no Python parser of the placeholder exists (Grep, 0 hits). A user who copied the old template is not affected.
7. **Workspace version drift before merge.** If Coder moves past 0.17.7 before this lands, set `.ruff-version` to whatever the workspace prints at implementation time and rerun REQ-8 with it; the seven files may differ.
