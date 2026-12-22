# Task 9 red-green record: engine status --workspace with one block per project

Date of the runs: 2026-12-21/22. Every command ran from `/home/coder/workspaces/worktrees/IronClaude/issue-1347-2`
with `PYTHONDONTWRITEBYTECODE=1` and `-p no:cacheprovider`. The raw output of the red, mutation and green
runs is in `./artifacts/t9-runs.txt` (script: `/tmp/t9red/run_red.sh`).

Change: `src/superclaude/cli/engine/cli.py`. `status_command` gains `--workspace <folder>` (a usage error with
`--root`, exit 2). New `_workspace_status` calls `discover(folder, runner=_isolated_orca(folder))` only (never the
default runner), then prints, for each ready project, a `project: <root>` line and the same module rows as
`--root` (the row code moved unchanged into `_echo_rows`), or the JSON
`{schema_version, workspace, checked_at, projects: [{root, modules: [...]}]}`. No ready project, a missing
folder and an unreadable exclude file print `[engine status] no_project` / `NoWorkspace` / `ExcludeUnreadable`
to stderr, print nothing to stdout, and exit 1. The `--root` text and JSON paths are untouched.

## New tests (`tests/engine/test_cli.py`)

| # | Test | Case |
|---|---|---|
| 1 | `test_status_workspace_with_one_project_prints_one_block` | one project, degraded sweep record |
| 2 | `test_status_workspace_with_many_projects_prints_a_block_each` | two projects, one with a record, one without |
| 3 | `test_status_workspace_writes_nothing` | state folder and workspace tree unchanged |
| 4 | `test_status_workspace_with_no_project_is_a_fault_and_exits_nonzero` | zero projects: exit 1, `no_project`, empty stdout (text and JSON) |
| 5 | `test_status_workspace_on_a_missing_folder_is_a_fault` | missing folder: exit 1, `NoWorkspace` |
| 6 | `test_status_takes_root_or_workspace_not_both` | both flags: exit 2 |
| 7 | `test_status_workspace_never_runs_a_planted_orca` (3 cases: `checkout`, `workspace`, `elsewhere`) | an executable named `orca` in the working folder / the workspace / a checkout outside it is never run; modelled on `tests/engine/test_workspace.py` `test_discovery_never_runs_an_orca_found_in_the_controllers_own_folder` |
| 8 | `test_status_root_output_is_byte_identical_to_the_task_8_output` | `--root` text equals a literal Task 8 string; `--root` JSON has exactly the Task 8 keys and row shape (clock fixed) |

## Red run (Task 8 `cli.py` put in place, new tests unchanged)

The Task 8 `cli.py` was made from the Task 9 file by removing `_workspace_status`, the `--workspace` option and
the guard lines (`/tmp/t9red/mk_t8.py`). Command per test: `uv run pytest tests/engine/test_cli.py -q -p no:cacheprovider -k <name>`.

| Test | Exit | Key line |
|---|---|---|
| 1 | 1 | `JSONDecodeError` (the command exited 2: `No such option '--workspace'`) / `1 failed` |
| 2 | 1 | `JSONDecodeError` / `1 failed` |
| 3 | 1 | `assert 2 == 0` / `1 failed` |
| 4 | 1 | `assert 2 == 1` / `1 failed` |
| 5 | 1 | `assert 2 == 1` / `1 failed` |
| 6 | 1 | `'--root' in ... No such option '--workspace'` / `1 failed` |
| 7 (`-k planted`, all 3 cases) | 1 | `Usage: ... No such option '--workspace'` |
| 8 | 0 | `1 passed` (on purpose: it pins behaviour that already exists, so it must pass on Task 8 code and on Task 9 code) |

## Mutation run for test 7 (the safety point)

On the Task 9 `cli.py`, `roots = discover(folder, runner=_isolated_orca(folder))` was changed to
`roots = discover(folder)` (the default runner). `-k planted`: exit 1, `AssertionError: assert not True ...
ran-the-planted-orca ... exists` (the planted executable ran, in all three cases). The mutation was reverted:
`cmp` against the saved Task 9 file printed `restored-identical`.

## Green run (Task 9 `cli.py`)

`uv run pytest tests/engine/test_cli.py -q -p no:cacheprovider -k status`: exit 0, `15 passed, 39 deselected`.

## Other checks

- `uv run pytest tests/engine/test_discover.py tests/engine/test_workspace.py -q -p no:cacheprovider`: exit 0, `73 passed`.
- `uv run pytest tests/engine -q -p no:cacheprovider`: exit 0, `595 passed` (Task 8 left it at 585; 10 new test cases here: 6 plain tests, 1 test with 3 cases, 1 byte-identity test).
- `uv run ruff check` and `uv run ruff format --check` on `cli.py` and `test_cli.py`: exit 0.
- Caches created by the runs (`.ruff_cache`, `src/superclaude/cli/engine/__pycache__`, both gitignored) were removed.

## Fix pass after the first review (raw log: `./artifacts/t9-run-fixpass.txt`)

- Byte-identity test, failing run under a temporary mutation (`_echo_rows`, `cli.py` line 199, ` age=` changed to ` AGE=`): `uv run pytest -p no:cacheprovider tests/engine/test_cli.py::test_status_root_output_is_byte_identical_to_the_task_8_output -q`: exit 1, `1 failed in 1.82s`. The file was restored (`cmp` printed `RESTORED_IDENTICAL`).
- Same test after reverting: exit 0, `1 passed in 1.80s`.
- `uv run pytest tests/engine/test_discover.py tests/engine/test_workspace.py -q`: `73 passed in 6.78s` (raw output in the log above).
- `uv run pytest tests/engine -q`: `595 passed in 104.65s` (raw output in the log above).
