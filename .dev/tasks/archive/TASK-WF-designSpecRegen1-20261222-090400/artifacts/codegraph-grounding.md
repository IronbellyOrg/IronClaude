# Codegraph grounding for TASK-WF-designSpecRegen1-20261222-090400

This package regenerates the plan of TASK-WF-designSpec-20261222-080533 inside the same /sc:workflow run, so the run's one readiness check is the one recorded for that package (not repeated).

## Run state
- index_state: fresh (MCP `codegraph_status`: Changes since index 0 added, 0 modified, 0 removed; 5,675 files indexed)
- checked_at: 2026-12-22T08:13:40Z (the check made at the start of the reflect run of the first plan; the design step had found the same index fresh at 2026-12-22T08:00:17Z)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1420
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1420
- access: mcp (lookup tools listed); switch `SUPERCLAUDE_CODEGRAPH_PRIMITIVES` unset; no init or index running at the check
- tokens: none

## Resolved symbols
Every line a task names was confirmed with Read, sed or awk in this run (the graph rows were only leads):
- `tests/conftest.py`: `collect_ignore` (line 16), `pytest_addoption` (31), `pytest_collection_modifyitems` (42), `_pollution_snapshot` (53); imports `tests.paid.budget` (line 13).
- `tests/cli/test_verify_sync_hooks.py`: imports lines 27-36, `REPO_ROOT` (38), `pytestmark` (49), `_run_verify_sync` (58); header warning lines 7-15.
- `tests/identity/test_github_files_and_floors.py`: `_WORKFLOWS` (30), `test_every_role_value_is_in_the_workflow_branch_lists` (60), `yaml.safe_load` of `test.yml` (62). `tests/identity/conftest.py`: `CHECKS` (18), `_workflow_names` (48-57), the fake run answer for every workflow (187-189).
- `.github/workflows/test.yml`: `test` job lines 11-47 (pytest at 47), `swarm-marker-matrix` lines 49-80 (matrix `marker` of `imm` and `inv` at 55-58, pytest at 80), `lint` job from 82 (serial step 137-142, `if: ${{ !cancelled() }}` at 140), `test-summary` lines 191-200 (one step, no checkout or setup; failing condition at 199).
- `scripts/staging_parity.py`: `_workflow_names` (575-588), `_run_jobs` (611-628), `ci_checks` (649-709; the "workflows with no run" failure at 699-704). `docs/developer-guide/branch-protection.md`: evidence row P3 at line 139, P8 at line 144.
- `scripts/verify_deps.py`: `REPO_ROOT` (24), `main` (73), `__main__` guard (102).
- `pyproject.toml`: `pyyaml>=6.0` (38), `testpaths` (108), `python_files` (109), `addopts` with `-v` (112-116). `Makefile`: `.PHONY` (1), `test` (13-15), `help` (567).
- `tests/hooks/test_launch_level_guard.py`: `_spd_time` (1089) with 4 callers; not changed by this plan (only listed in trial manifests).
- New files named by tasks do not exist yet: `tests/ci_support/`, `scripts/ci_selection.py`, `.github/workflows/ci-trial.yml`, `tests/ci_support/trials/`.

## Dependents
- `tests/conftest.py`: the code graph reports no other indexed file depending on it (pytest loads it by itself); a graph row is a lead, so Task 2 and Task 5 check the behaviour with tests (`tests/paid`, `tests/ci_support`).
- `tests/cli/test_verify_sync_hooks.py`: no indexed dependents; named in `.github/workflows/test.yml` lines 47 and 142 (read directly).
- `.github/workflows/test.yml` is parsed by `tests/identity/test_github_files_and_floors.py` (line 62); its job names are used by `tests/identity/conftest.py` (line 18) and `tests/identity/test_staging_parity.py` (lines 292, 334). Every file in `.github/workflows/*.yml` is read for its `name` by `tests/identity/conftest.py` (48-57), and `scripts/staging_parity.py` lists every workflow name on the staging branch (575-588), so a new workflow file touches both.
- `Makefile`: `.PHONY` line 1 and `help` (line 567) must list the new targets; `test` (lines 13-15) stays as is.
- `docs/developer-guide/branch-protection.md` row P3 (line 139) is pinned by tests under `tests/docs` and `tests/identity` that Task 14 runs after the edit.

## Pre-check
Written after the plan passed the gate (read-only, no new readiness check; Grep, Glob, Read and sed only):
- Files named by tasks that must already exist: all present (`tests/conftest.py`, `tests/cli/test_verify_sync_hooks.py`, `tests/identity/`, `tests/paid/budget.py`, `tests/swarm/conftest.py`, `tests/docs/`, `scripts/verify_deps.py`, `scripts/staging_parity.py`, `pyproject.toml`, `Makefile`, `.github/workflows/test.yml`, `.github/workflows/README.md`, `docs/developer-guide/test-suite-and-ci.md`, `docs/developer-guide/branch-protection.md`).
- Symbols and lines named by tasks resolve (list under Resolved symbols).
- Dependents of touched symbols that no task names: `docs/developer-guide/release-procedure.md` line 278 cites the anchor `.github/workflows/test.yml:3-7,191-200` for the `test-summary` job; Task 12 moves those lines, so the anchor goes stale (no test reads it; a note for the reviewer of the pull request, Task 17 may update it). No test reads `docs/developer-guide/test-suite-and-ci.md` today (grep: no hit under `tests/`), which is why Task 17 adds one.
- Task count 19, phase count 8 (deep cap 6 to 12), 4 of 4 criteria on `Covers:` lines; the regeneration carries the 7 blocking and 11 medium fixes of the first review.
