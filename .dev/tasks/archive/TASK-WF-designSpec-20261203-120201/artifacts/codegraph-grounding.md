# Codegraph grounding for TASK-WF-designSpec-20261203-120201

## Run state

- index_state: not checked (the codegraph MCP server was disconnected in this session: `graph:unlisted`)
- checked_at: 2026-12-03T12:03:00Z (one status call was attempted and returned "server has disconnected")
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-706
- projectPath: not used
- access: none; every lookup used Glob, Grep and Read (the permanent floor)

## Resolved symbols

Read or grepped on branch `ironbelly/issue-706-plan` (based on origin/integration at 37d470350):

- `src/superclaude/cli/sweep/commands.py`: `_publish` line 155; run body lines 307 to 320 (`_publish` call line 317, `to_json` call line 319); module docstring lines 5 and 6.
- `src/superclaude/cli/sweep/report.py`: `to_json` line 809.
- `src/superclaude/cli/sweep/models.py`: `JSON_SCHEMA_VERSION` line 20; `StatusParse` line 256; `WorktreeState` line 275; `OrcaObservation.worktree_path` line 150.
- `src/superclaude/cli/sweep/probes.py`: `ALLOWED_GIT` lines 89 to 101; `check_git_args` line 312; `_filter_drivers` line 1076.
- `src/superclaude/cli/observe/collector.py`: `CycleResult` line 38; `FixtureSource` line 92; `run_once` line 248.
- `src/superclaude/cli/observe/view.py`: `UNAVAILABLE` line 113; `UNAVAILABLE_FACTS` line 134; `SnapshotMeta` line 204; `_inspector` line 491; `_row_view` line 547; `_desk` line 888; `build_view` line 968; `inspector_line_bound` line 1227; fixture-only frozen marker line 560.
- `src/superclaude/cli/observe/export.py`: `record_path` line 247; `write_atomic` line 257.
- `src/superclaude/cli/observe/sanitize.py`: `sanitize` line 27. `src/superclaude/cli/observe/adapter.py`: `MAX_CALLS_PER_CYCLE` line 57.
- `tests/sweep/test_readonly.py` line 445 (`assert sorted(p.name for p in sweep_env.sweeps.iterdir()) == [report.name]`); `tests/observe/test_fixtures.py` `make_rows` calls near lines 289 to 293.
- Docs: `docs/user-guide/observer.md` lines 47, 103, 123; `docs/user-guide/orchestrator-mode.md` line 24; `src/superclaude/core/WORKER-CONTRACT.md` line 49 (WC-11, includes "a parallel experiment to compare or discard").

## Dependents

- `_publish` (sweep): one caller, `src/superclaude/cli/sweep/commands.py` line 317 (the other `_publish` definitions in the repo belong to other packages).
- `to_json` (sweep): one caller, `src/superclaude/cli/sweep/commands.py` line 319; its printed output is read by `src/superclaude/cli/asks/relay.py` (`run_sweep`, reads `payload["asks"]`) and by the tests under `tests/sweep/`.
- `CycleResult` (observer): constructed at `src/superclaude/cli/observe/collector.py` lines 159, 256, 308 and 323; `Collector._carry` line 193 copies fields between cycles.
- `UNAVAILABLE_FACTS`: used once, `src/superclaude/cli/observe/view.py` line 532.
- `inspector_line_bound`: `src/superclaude/cli/observe/view.py` line 1264 and `tests/observe/test_inspector_scroll.py`.

## Pre-check

- Files named by tasks: all 21 files read in this run exist (sweep, observer, tests, docs, worker contract).
- Symbols named by tasks: all resolve at the lines above.
- Dependents of touched symbols that no task names: `tests/sweep/test_cli_contract.py` (asserts the sweep command's output contract; Task 6 and Task 8 change what the command writes and adds to the JSON, so this file may need an update); `tests/sweep/test_project_scope.py` and `tests/sweep/test_scope.py` (run the same command path). Left to the executor to run with `uv run pytest tests/sweep -q`, which Tasks 6 to 8 already require.
- Not verified here (marked UNVERIFIED in the plan's constraints): the owner's ruling D1 on issue 409; the runtime form of the observer's dispatch id; whether `StatusParse.branch_header` reaches `WorktreeState` (Task 7 checks it first).
