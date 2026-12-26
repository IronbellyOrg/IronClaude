# Codegraph grounding

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed since the index)
- access: mcp
- checked_at: 2026-12-26T21:28:20Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1766
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1766
- tokens: none

## Resolved symbols

Each row was confirmed with Read at commit 80518b6f6d.

- `validate_session_id`: `src/superclaude/cli/install_hooks.py:653-662`; its pattern `_SESSION_ID_PATTERN` at `:650`.
- `import re`: `src/superclaude/cli/install_hooks.py:25`; still used by `_CCSESSION_SCRIPT` at `:119`.
- `_FRESHNESS_SCRIPTS`: `src/superclaude/cli/install_hooks.py:45`; the comment above it at `:34-44` (first paragraph `:34-36`, NOTE paragraph `:38-44`).
- `load_bash_inspection_policy`: `src/superclaude/cli/prompt_policy.py:8-14`; constant `BASH_INSPECTION_POLICY` at `:17`.
- `test_session_id_validator`: `tests/cli/test_install_hooks.py:547-553`; section comment `:542-544`; import `:35`.
- `tests/cli/test_bash_inspection_policy.py`: import `:8-11`; uses at `:18`, `:20`, `:41`; `CORE` defined at `:14`.
- `PROJECT_INDEX.json:93`: the list `other_files` holds `"prompt_policy.py"`.

## Dependents

- `validate_session_id` (codegraph_callers, 2 rows, both confirmed by Read): `test_session_id_validator` (`tests/cli/test_install_hooks.py:547`) and the import of that test file. Grep over the repository outside `.dev`, `.claude-audit` and `.git` adds one text hit: `CHANGELOG.md:1214` (a released entry).
- `_SESSION_ID_PATTERN`: only `src/superclaude/cli/install_hooks.py:650` and `:662`. (`_SESSION_ID` in `src/superclaude/cli/issue_pipeline/release.py:27` is a different name.)
- `load_bash_inspection_policy` (codegraph_callers, 3 rows, confirmed by Read): `test_policy_resource_contains_required_contract` (`tests/cli/test_bash_inspection_policy.py:17`), the module's own constant (`prompt_policy.py:17`) and the import of that test file.
- `prompt_policy` as text: `PROJECT_INDEX.json:93`, `tests/cli/test_bash_inspection_policy.py:8`. No hit in `pyproject.toml` or `MANIFEST.in`.
- `_FRESHNESS_SCRIPTS` (name kept, listed so the comment change is seen to reach none of them): `Makefile:361-377`, `src/superclaude/cli/install_hooks.py:276`, `src/superclaude/cli/eval/suites/installer_sync_drift.yaml`, `tests/cli/test_install_hooks.py`, `tests/cli/test_settings_write_safety.py:95`, `tests/cli/test_verify_sync_hooks.py`, `tests/hooks/test_ask_format_check_registration.py`, `tests/hooks/test_block_detached_background.py`, and documents under `docs/`.

## Pre-check

No new readiness check. Tasks checked: 4.

- Files named by the tasks that exist: `src/superclaude/cli/install_hooks.py`, `src/superclaude/cli/prompt_policy.py`, `tests/cli/test_install_hooks.py`, `tests/cli/test_bash_inspection_policy.py`, `tests/cli/test_settings_write_safety.py`, `tests/cli/test_verify_sync_hooks.py`, `PROJECT_INDEX.json`, `CHANGELOG.md`, `Makefile`. Missing: none.
- Symbols that resolve: `validate_session_id`, `_SESSION_ID_PATTERN`, `_FRESHNESS_SCRIPTS`, `load_bash_inspection_policy`, `BASH_INSPECTION_POLICY`, `test_session_id_validator`. Unresolved: none.
- Listed dependents that are real: all (see `## Dependents`).
- Dependents of the touched symbols that no task names: none. A search for readers of `PROJECT_INDEX.json` under `src/`, `tests/` and `scripts/` found none (`src/superclaude/execution/reflection.py:321` reads `PROJECT_INDEX.md`, a different file).
- `superclaude evidence capture` exists with the options the plan names (`--kind`, `--out`, `--owner`).
