# Codegraph grounding for TASK-WF-designSpec-20261222-080533

## Run state
- index_state: fresh (MCP `codegraph_status`: Changes since index 0 added, 0 modified, 0 removed; 5,674 files indexed)
- checked_at: 2026-12-22T08:05:00Z (the status call ran at the start of Wave 1; the same index had been checked fresh at 2026-12-22T08:00:17Z by the design step)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1420
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1420
- access: mcp (lookup tools listed); switch `SUPERCLAUDE_CODEGRAPH_PRIMITIVES` unset; no init or index running
- tokens: none

## Resolved symbols
Read-only lookups (`codegraph_node` with `symbolsOnly`, `codegraph_search`); every line a task names was confirmed with Read or sed:
- `tests/conftest.py`: `collect_ignore` (line 16), `pytest_addoption` (31), `pytest_collection_modifyitems` (42), `_pollution_snapshot` (53); imports `tests.paid.budget` (line 13).
- `tests/cli/test_verify_sync_hooks.py`: `REPO_ROOT` (38), `pytestmark` (49), `_run_verify_sync` (58); header warning lines 7-15.
- `tests/identity/test_github_files_and_floors.py`: `_WORKFLOWS` (30), `test_every_role_value_is_in_the_workflow_branch_lists` (60), `yaml.safe_load` of `test.yml` (62).
- `scripts/verify_deps.py`: `REPO_ROOT` (24), `main` (73), `__main__` guard (102).
- `src/superclaude/pytest_plugin.py`: `pytest_collection_modifyitems` (206), the shipped plugin; the plan leaves it unchanged.
- `tests/hooks/test_launch_level_guard.py`: `_spd_time` (1089) with 4 callers; not changed by this plan (only listed in trial manifests).
- New files named by tasks do not exist yet: `tests/ci_support/`, `scripts/ci_selection.py`, `.github/workflows/ci-trial.yml`, `tests/ci_support/trials/`.

## Dependents
- `tests/conftest.py`: the code graph reports no other indexed file depending on it (pytest loads it by itself); a graph row is a lead, so Task 2 and Task 5 check the behaviour with tests (`tests/paid`, `tests/ci_support`).
- `tests/cli/test_verify_sync_hooks.py`: no indexed dependents; it is referenced by name in `.github/workflows/test.yml` lines 47 and 142 (read directly).
- `.github/workflows/test.yml` is parsed by `tests/identity/test_github_files_and_floors.py` (line 62) and its job names are used by `tests/identity/conftest.py` (line 18) and `tests/identity/test_staging_parity.py` (lines 292, 334); Task 11 runs `tests/identity` after the edit.
- `Makefile`: `.PHONY` line 1 and `help` (line 567) must list the new targets; `test` (lines 13-15) stays as is.
- `collect_ignore` search result: one definition, `tests/conftest.py:16`.

## Pre-check
Checked after the plan passed the gate (Wave 4, read-only, no new readiness check):
- Files named by tasks that must already exist: all present (`tests/conftest.py`, `tests/cli/test_verify_sync_hooks.py`, `tests/identity/`, `tests/paid/budget.py`, `tests/docs/`, `scripts/verify_deps.py`, `pyproject.toml`, `Makefile`, `.github/workflows/test.yml`, `.github/workflows/README.md`, `docs/developer-guide/test-suite-and-ci.md`).
- Symbols and lines named by tasks resolve (list above).
- Dependents of touched symbols that no task names: none found by the lookups above; unchecked (not provable from graph rows): any test that reads the old literal `collect_ignore`, any doc page that quotes the job names of `test.yml`.
- Task count 18, phase count 8 (deep cap 6 to 12), 4 of 4 criteria on `Covers:` lines.
