# Diff Analysis: spec Comparison

## Metadata
- Generated: 2026-12-22T02:04:00Z
- Variants compared: 2 (V1 = opus:architect, V2 = sonnet:refactorer)
- Total differences found: 22 (plus 3 promoted shared assumptions)
- Categories: structural (3), content (9), contradictions (3), unique (7), shared assumptions (5 listed, 3 promoted: A-001, A-002, A-004)

Both variants choose the same core: a root `.ruff-version` file holding `0.17.7`, run through `uvx ruff@<version>`, IronClaude changed first and Coder second, the same seven files reformatted, no Markdown `exclude`, `make` kept whole-repo. They differ in the launcher, the `dev` extra, the pre-commit hook, the skill text, guard tests and docs scope. Facts checked against the worktree for this analysis: placeholder lines are `examples/release-spec-template.md:142` and `templates/documents/release-spec-template.md:140`; `ruff format --help` lists `--force-exclude`; `tests/cli/eval/test_ban_import_rule.py:50` runs `uv run ruff check`; `docs/developer-guide/test-suite-and-ci.md:55` names the ruff commands; `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:356` is VG-4 (`uv run ruff format --check src/ tests/`).

## Structural Differences

| # | Area | Variant 1 (opus:architect) | Variant 2 (sonnet:refactorer) | Severity |
|---|------|----------------------------|-------------------------------|----------|
| S-001 | Section set and order | Same 7 H2 sections, same order | Same 7 H2 sections, same order | Low (no difference) |
| S-002 | Requirement numbering and count | REQ-1 to REQ-10; REQ-6 (tests) and REQ-7 (guard test) have no V2 counterpart | REQ-1 to REQ-10; REQ-2 (wrapper) has no V1 counterpart | Low |
| S-003 | Concrete artifacts shown | Includes the pre-commit YAML block inline and a consumer table | Consumer table only; hook described in prose | Low |

## Content Differences

| # | Topic | Variant 1 | Variant 2 | Severity |
|---|-------|-----------|-----------|----------|
| C-001 | Launcher | Inline `uvx "ruff@$(cat .ruff-version)"` everywhere; Makefile variable `RUFF := uvx ruff@$(shell cat .ruff-version)` | New file `scripts/ruff.sh` (mode 755) that reads and format-validates `.ruff-version`, then `exec uvx ruff@<v>`; all consumers call it | Medium |
| C-002 | `dev` extra | Ruff removed from the extra entirely (REQ-2) | Unpinned `"ruff"` kept, so two tests that need ruff in the venv keep working (REQ-3) | High |
| C-003 | Tests that call ruff | Two test files edited to call `uvx ruff@<file version>` (REQ-6) | Left unchanged | Medium |
| C-004 | pre-commit hook | `repo: local`, `language: system`, `bash -c 'exec uvx ... format --force-exclude "$@"'`, `files: '^(src\|tests)/.*\.(py\|pyi\|md)$'` | `repo: local`, `language: script`, `entry: scripts/ruff.sh`, `args: [format]`, `files: '^(src\|tests)/'`, `types_or: [python, pyi, markdown]`; no `--force-exclude` | High |
| C-005 | pr-submit VG-4 text | Conditional: use the `uvx` form when the repository root has `.ruff-version`, otherwise the old `uv run ruff format --check src/ tests/` | Replaces the command with `scripts/ruff.sh format --check src/ tests/` unconditionally | High |
| C-006 | Guard against a second pin | New `tests/test_ruff_version_source.py` (3 asserts) | Grep checks listed in each REQ's acceptance line only; no test file | Medium |
| C-007 | Coder-side change | Coder's image build fetches `.ruff-version` from IronClaude `master`, installs that version, fails the build if `ruff --version` differs; Coder's Renovate stops bumping ruff | Coder's release step takes its version from the file "by hand or by its Renovate rule"; how Coder reads IronClaude is UNVERIFIED; adds a checklist line | Medium |
| C-008 | Docs scope | `CONTRIBUTING.md`, `.github/workflows/README.md`, the VG-4 skill line | Same three plus `docs/developer-guide/test-suite-and-ci.md:55` | Low |
| C-009 | Verification run | Requires a workspace with no `.venv/bin/ruff`; runs `make test`, the whole-repo check and pre-commit plus a check that the six frozen scorers are untouched | Runs `scripts/ruff.sh` checks, `make lint`, `make verify-sync`, and two targeted test folders; no full `make test`, no pre-commit run on the frozen scorers | Medium |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact |
|---|-------------------|--------------------|--------------------|--------|
| X-001 | Should an unpinned ruff stay in the `dev` extra? | "An unpinned `ruff` entry is rejected: it would put a floating ruff in `.venv/bin` that `uv run ruff` and `python -m ruff` would pick first." | "The `dev` extra keeps an unpinned `ruff` entry, because two tests import ruff from the venv." | High |
| X-002 | Does the pre-commit hook need `--force-exclude`? | "`--force-exclude` is required: pre-commit passes file names explicitly, and without it ruff would format the six frozen eval scorers that `pyproject.toml:185-194` excludes." | The hook passes no `--force-exclude` and claims `pyproject.toml` exclude (lines 185-194) is untouched and enough (REQ-8). | High |
| X-003 | Can the `/sc:pr-submit` skill text name a repository-only path? | Keeps a fallback and "names no repository path" because "the skill is installed into other projects". | VG-4 becomes `scripts/ruff.sh format --check src/ tests/`, a path that exists only in this repository. | High |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|-------------|-----------------|
| U-001 | V1 | `--force-exclude` in the hook, with the reason (frozen-scorer hashes) and the check that `git status --porcelain src/superclaude/cli/review/decide/eval/` stays empty | High |
| U-002 | V1 | VG-4 fallback so the installed skill still works in projects without `.ruff-version` | High |
| U-003 | V1 | Release-order window analysis for a feature branch cut before a bump (rebase rule) and for bare `ruff` on PATH | Medium |
| U-004 | V1 | Guard test `tests/test_ruff_version_source.py` as the in-repository contract check | Medium (adds a file; not asked for by the issue) |
| U-005 | V1 | Notes `scripts/dependency_baseline.txt:60` allow-list is harmless; Windows `bash -c` risk | Low |
| U-006 | V2 | Wrapper validates the version format and exits 2 on a malformed file | Medium |
| U-007 | V2 | Offline first-use risk of `uvx` and the open item to pre-warm the uv cache in the Coder image | Medium |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Impact | Classification | Status |
|-------|------------|------------------|--------|----------------|--------|
| A-001 | Moving the authority into IronClaude (`.ruff-version`) and having Coder follow it satisfies the issue's two options ("ruff on PATH" or "derive from Coder's `RUFF_VERSION`") and REQ-618003 ("same ruff as a current Coder workspace") | Both choose a file in IronClaude and release order IronClaude first | High: the owner's recorded 2026-12-09 choice is a "Coder-derived" file; both flag it UNVERIFIED but proceed | UNSTATED as an acceptance interpretation (the direction is stated, the fit to the criteria is not) | Promoted, [SHARED-ASSUMPTION] |
| A-002 | REQ-618005's literal command `uv run ruff format --check src/ tests/` may be replaced by a `uvx`-based gate and still count as "local and CI agree" | Both change every gate away from `uv run ruff` | High: in a fresh workspace the literal command falls back to PATH ruff 0.17.7, which equals the file only while the image and the file agree | UNSTATED | Promoted |
| A-003 | `uvx ruff@0.17.7` resolves from the package index in CI and in a workspace at gate time (network, version exists) | V1 verified one run; V2 marks it UNVERIFIED; both name the offline risk | Medium | STATED | Not promoted |
| A-004 | Formatting the seven files with 0.17.7 is stable (a second run changes nothing) and only touches Python code blocks and `repro/boundary_fork_repro.py` layout | Both quote the 2026-12-22 check output | Medium | UNSTATED (idempotence never checked) | Promoted |
| A-005 | Only two tests need ruff in the venv, so removing or keeping the pin is safe for the rest of the suite | V1 and V2 cite the same two files from a Grep of `tests/` | Medium: a missed caller shows only in `make test` | STATED (Grep scope named) | Not promoted |

## Summary
- Total structural differences: 3
- Total content differences: 9
- Total contradictions: 3
- Total unique contributions: 7
- Total shared assumptions surfaced: 5 (UNSTATED: 3, STATED: 2, CONTRADICTED: 0)
- Highest-severity items: C-002, C-004, C-005, X-001, X-002, X-003, A-001, A-002
