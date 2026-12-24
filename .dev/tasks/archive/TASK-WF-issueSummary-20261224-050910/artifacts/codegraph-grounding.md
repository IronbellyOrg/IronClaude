# Grounding for TASK-WF-issueSummary-20261224-050910

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed)
- checked_at: 2026-12-24T05:09Z
- worktree_root / projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1735
- access: MCP
- note: the index reports 75535 unresolved references, so dependents below were found with Grep and read in the source.

## Resolved symbols

- `src/superclaude/cli/coord_watch/target.py`: `find_coordinator_run`, `NO_TIME`
- `src/superclaude/cli/asks/relay.py`: `discover_project_run`, `project_run_from_reply`, `read_runner`
- `src/superclaude/cli/sweep/ledger.py`: `build_ledger`, `_call`, `_fetch_workers`, `ledger_command`
- `src/superclaude/cli/sweep/module.py`: `RUN_LEDGER_ORCA`
- `src/superclaude/cli/asks/policy.py`: `ASK_READ_ORCA`; `asks/module.py`: `ASK_ORCA`
- `src/superclaude/cli/coord_watch/policy.py`: `WATCH_READ_ORCA`, `WATCH_ORCA`
- `src/superclaude/cli/engine/orca.py`, `allowlist.py`, `state.py` (`ModuleState`), `cli.py` (`_status`, `_echo_rows`)

## Dependents

- `discover_project_run`: `asks/commands.py:76`, `coord_standing/owned.py:72`
- `project_run_from_reply`: `asks/relay.py:370`, `coord_watch/target.py:85`, `tests/asks/test_run_discovery.py`
- `find_coordinator_run`: `asks/module.py:196`, `coord_watch/module.py:106`, `sweep/inbox_source.py:143`
- `build_ledger`: `sweep/ledger.py:664`, `tests/run_ledger`, `tests/engine/test_callsite_inventory.py`
- `ASK_READ_ORCA`: `asks/relay.py:42`, `asks/module.py:428`; `WATCH_READ_ORCA`: `coord_watch/policy.py:73,76`
- `ModuleState` writers: `engine/worker.py:141,177,353`

## Orca facts (read from the installed Orca files, no Orca command run)

- `out/cli/orchestration/runs/run-handlers.js`: `run-list` defaults to 10 rows, takes `--limit` and `--cursor`, and without `--full` returns `result.runs` and `result.nextCursor` (left out on the last page).
- `out/shared/orchestration/orchestration-run-pagination.js`: the page limit is 100.
- Not observed: the form of the cursor value. The launch guard blocks Orca commands in this session.

## Pre-check

- Every file named by Tasks 1 to 5 exists, except the new `tests/engine/test_run_list.py`; every named symbol resolved.
- Dependents not named one by one but inside the named test folders: `tests/engine/test_registry_modules.py`, `test_quiet_tick.py`, `tests/coord_watch/test_module.py`, `tests/cli/test_coordinator_standing_owned.py`.
