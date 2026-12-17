# Codegraph grounding

## Run state

- index_state: fresh (MCP status: 0 added, 0 modified, 0 removed)
- checked_at: 2026-12-15T06:12:00Z
- worktree_root: the build worktree `iteration-plan-build-i2`
- projectPath: the same path
- access: mcp

## Resolved symbols

- `Run.__init__` and `create_run` in `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/state.py`: `Run.__init__` does `Path(path).resolve()` with no `~` expansion; `create_run` expands the run root.
- `build_tasks` in `scripts/lib/workmap.py` (line 304 stores `tasks[tid]` with no collision check); one caller, `build` in the same file (line 443), found by `codegraph_callers`; a leaf row, so the call site is a lead until Read.
- `check_map_table` in `tests/skills/test_iteration_plan_protocol.py` line 357, with the sibling checks `check_select_rules` (338), `check_assign_rules` (375), `check_split_rules` (387), `check_error_codes` (293), `check_file_table` (256), `check_skill_md` (155).
- Task id join: `config.task_id` (config.py 587), the loader's collision refusal (config.py 429-439), `mapcheck.map_25` (537-547).

## Dependents

- `Run` is built by `open_run`, `create_run` and the driver `_main`; every verb reads `run.path`; the worker pointer writes `run_dir` from `run.path` (workers.py 404).
- Error codes: `data/error-codes.json`, the `SKILL.md` error table, `check_error_codes`, `closeout.NO_BLOCK`, design counts of 37.
- Grep and Read confirm the rest of the dependents named in the tasks.

## Pre-check

All files the 17 tasks name exist (checked with ls): the driver, state, workmap, mapcheck, selection, assignment, config, the guard hook, the protocol, command and return-contract tests, and the test files under tests/skills/iteration_plan. The `ends_<wave>` functions are in state.py from line 774. One path was corrected: the guard hook is `src/superclaude/hooks/scripts/iterplan-worker-guard.sh`. No dependent of a touched symbol is left unnamed beyond those under Dependents.
