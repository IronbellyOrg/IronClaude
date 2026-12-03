# Codegraph grounding for TASK-WF-designSpec-20261203-123603

## Run state

- index_state: not checked again (the readiness check of this run was made once for the first plan of this design: the codegraph MCP server was disconnected, `graph:unlisted`)
- checked_at: 2026-12-03T12:03:00Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-706
- projectPath: not used
- access: none; every lookup used Glob, Grep and Read (the permanent floor)

## Resolved symbols

Same as the first plan of this design (package TASK-WF-designSpec-20261203-120201, archived), re-read for the changes of this version:

- `src/superclaude/cli/sweep/probes.py` `parse_status` lines 608 to 649: keeps the whole status header; `_parse_header` splits it only to derive ahead and upstream (Task 7).
- `src/superclaude/cli/sweep/report.py` `to_json` lines 809 to 927: `collected.end` is ISO text (lines 818 to 821); rows carry `policy` (line 846) and `safe_to_close.reason` (lines 848 to 854) (Tasks 10 and 13).
- `src/superclaude/cli/observe/collector.py` lines 1 to 5 and 39: the collector decides nothing about staleness (Tasks 11 and 12).
- `src/superclaude/cli/observe/export.py`: row builders `_row_line` (line 53), `_row_dict` (line 141) and `snapshot_dict` (line 183) (Task 14).
- `src/superclaude/cli/asks/relay.py` `run_sweep` line 37 reads `payload["asks"]` (line 57); `tests/asks/test_asks.py` lines 498 to 509 test only the argv and a failed process, and `tests/sweep/test_asks.py` tests transcript ask extraction (Task 8).
- `src/superclaude/cli/observe/parse.py` `format_utc_iso` line 264: whole seconds (Task 2).

## Dependents

Unchanged from the first plan: `_publish` one caller (`commands.py` line 317); `to_json` one caller (`commands.py` line 319) and the ask relay; `CycleResult` constructed at `collector.py` lines 159, 256, 308 and 323; `UNAVAILABLE_FACTS` used once (`view.py` line 532); `inspector_line_bound` at `view.py` lines 1227 and 1264.

## Pre-check

- Every file and symbol the tasks name was read in this run (first plan) or in the review; the review report lists the lines it re-read.
- Dependents no task names: `tests/sweep/test_cli_contract.py`, `tests/sweep/test_project_scope.py`, `tests/sweep/test_scope.py` (they run the sweep command path; Tasks 6 to 8 already require `uv run pytest tests/sweep tests/asks -q`).
- Not verified (stated in the plan's Constraints): the quoted owner answers and the ruling D1; the runtime form of the observer's dispatch id (V-8).
