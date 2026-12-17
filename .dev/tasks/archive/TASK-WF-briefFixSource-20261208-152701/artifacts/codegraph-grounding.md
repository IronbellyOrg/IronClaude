# Codegraph grounding (/sc:workflow, one check per run)

## Run state

index_state: fresh
access: mcp
checked_at: 2026-12-08T15:27:01Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1142
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1142
tokens: none (status answered "Changes since index: 0 added, 0 modified, 0 removed")

## Resolved symbols

All in `tests/paid/` (rows are leads; each was also Read at the lines shown):

- `COORDINATOR_BRIEF`: `tests/paid/harness.py:90`; pinned by `test_the_coordinator_brief_keeps_the_parts_the_relay_depends_on` (`tests/paid/test_harness.py:617`).
- `claude_command`: `tests/paid/harness.py:241`.
- `Suite._claude`: `tests/paid/harness.py:397` (builds the command at :402).
- `Suite.setup`: `tests/paid/harness.py:328`; launches the coordinator at :380 with `COORDINATOR_BRIEF`.
- `Suite.start_worker`: `tests/paid/harness.py:440` (workers; no deny flag wanted).
- `Suite.screen`: `tests/paid/harness.py:455`.
- `Suite.wait_for`: `tests/paid/harness.py:606` (static; probe returns a truthy value or `None`).
- `Suite.wait_relay`: `tests/paid/harness.py:622`.
- `Suite.coordinator_transcript`: `tests/paid/harness.py:618`.
- `Suite.save`: `tests/paid/harness.py:750` (already writes `screens/<case>-<session>.txt` and copies every transcript).
- `timing.check_scan`: `tests/paid/timing.py:198`.
- `delivered_within_limit`: `tests/paid/test_terminal_asks_real.py:118`.
- `case` (context manager that sets `suite.halted` on `HarnessError`): `tests/paid/test_terminal_asks_real.py:82`.

## Dependents

- `claude_command` callers (graph, 3 rows, call sites confirmed by Read): `Suite._claude` (`harness.py:402`); `test_c4_dispatch_worker_ask` (`test_terminal_asks_real.py:469`); `test_claude_command_is_one_line_and_quotes_the_prompt` (`test_harness.py:108-113`). A new optional parameter with a default keeps the last two unchanged.
- `Suite._claude` callers: `Suite.setup` (:380), `Suite.start_worker` (:443).
- `Suite.wait_relay` callers: `delivered_within_limit` only (`test_terminal_asks_real.py:125`). Tests that run the real `wait_relay`: `test_wait_relay_returns_the_earliest_relay_message_or_none` (`test_harness.py:1180`; it builds `Session("coordinator", "sonnet", "sid", "h", path)`, so a screen read of handle "h" would call the real `orca` unless `Suite.screen` is patched). Tests that stub `wait_relay`: `test_harness.py:1538`, `:1627`, `:2173`.
- `Suite.save` is stubbed at `test_harness.py:2153`.

## Pre-check

Read-only, after the gate passed (no new readiness check):

- Files the tasks name exist: `tests/paid/harness.py`, `tests/paid/timing.py`, `tests/paid/test_harness.py`, `tests/paid/test_terminal_asks_real.py`, `tests/paid/budget.py`.
- Symbols resolve: `COORDINATOR_BRIEF`, `claude_command`, `Suite._claude`, `Suite.setup`, `Suite.start_worker`, `Suite.screen`, `Suite.wait_relay`, `Suite.save`, `write_claude_config`, `timing.check_scan`, `timing.records`, `delivered_within_limit`, `case`. New symbols the plan adds (not yet present, by design): `Suite.coordinator_on_menu`, `timing.tool_names`, the `disallowed_tools` parameter.
- Dependents of the touched symbols that a task names: `claude_command` (Task 2: both existing test and C4 call), `wait_relay` (Task 3: its tests and the one caller), `delivered_within_limit` (Task 4).
- Dependents no task names: the stub suites at `tests/paid/test_harness.py` (`wait_relay`/`coordinator_transcript` fakes near lines 1538 and 2170) define their own methods and do not call `coordinator_on_menu`; Task 4's acceptance covers the `coordinator_transcript` fake that returns a missing path. `test_every_literal_relay_command_lives_in_a_function_that_runs_under_the_prefix` scans the source for the literal relay command and is not touched by these edits (no new literal is added).
- One count: 5 tasks, 3 phases, 0 unnamed dependents that change behaviour. UNVERIFIED items stay in the plan Constraints.
