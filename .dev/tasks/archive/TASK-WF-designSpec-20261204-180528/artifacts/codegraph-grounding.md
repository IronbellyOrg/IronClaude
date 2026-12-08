# Codegraph grounding: TASK-WF-designSpec-20261204-180528

This package replaces `TASK-WF-designSpec-20261204-170538` (regenerate route of Wave 4R). The readiness check runs once per run, so it is not repeated: the record below is the one this run took for the first package.

## Run state

| Field | Value |
|---|---|
| index_state | fresh (MCP status: 0 added, 0 modified, 0 removed; 5179 files indexed) |
| checked_at | 2026-12-04T17:07:40Z (this run's single check) |
| worktree_root | /home/coder/workspaces/worktrees/IronClaude/issue-1142 |
| projectPath | /home/coder/workspaces/worktrees/IronClaude/issue-1142 |
| access | mcp |
| cli_version | 1.6.2 (pin 1.6.2, match) |
| tokens | none |

Lookups for this regeneration used Grep and Read (the permanent floor): the changes of Revision 1 name test functions and one detector, all found by name search, not by the graph.

## Resolved symbols

Every symbol and file of the first package's grounding (`.dev/tasks/archive/TASK-WF-designSpec-20261204-170538/artifacts/codegraph-grounding.md`) still holds: the source files are unchanged since that check (the reflect run's input drift guard showed no change). Added by this regeneration:

| Symbol or file | Where (read) |
|---|---|
| `detect_asks` | `src/superclaude/cli/sweep/asks.py:338`; `MARKER = "DECISION NEEDED:"` at `src/superclaude/cli/sweep/asks.py:31` |
| `busy_transcript` helper and the busy-verdict tests | `tests/paid/test_harness.py:507` (helper), tests at :525, :534, :539, :546, :551, :582 |
| `test_mailbox_arrival_is_the_tool_result_not_the_printed_line` | `tests/paid/test_harness.py:297` |
| `test_the_coordinator_brief_keeps_the_parts_the_relay_depends_on` | `tests/paid/test_harness.py:622` |
| `test_the_assistant_text_tail_is_bounded_and_skips_everything_but_assistant_text` | `tests/paid/test_harness.py:648` |
| `test_a_mailbox_arrival_without_a_printed_line_still_fails_and_shows_the_tail` | `tests/paid/test_harness.py:675` |
| Spend environment variables | `IRONCLAUDE_PAID_SPENT_USD` and `IRONCLAUDE_PAID_SPENT_CALLS` (`tests/paid/harness.py:537-541`); evidence folder `IRONCLAUDE_PAID_EVIDENCE` (`tests/paid/test_terminal_asks_real.py:58-62`) |

## Dependents

Unchanged from the first package's table, with these additions: the busy-verdict tests and the `busy_transcript` helper depend on `mailbox_arrival` through `busy_facts`, so Task 2 ports them; the tests that stub `Suite.wait_relay` depend on its new return type (Task 6).

## Pre-check

- Files named by tasks and found: the same set as the first package, plus `src/superclaude/cli/sweep/asks.py` (read-only dependency of Task 11) and `tests/paid/test_gate_canary.py` (not run by Task 17's command).
- Files the plan creates, absent today as expected: `src/superclaude/cli/sweep/testsession.py`, `tests/skills/test_turn_end_marker.py`.
- Symbols resolved: the test names listed above exist at the lines shown; line numbers are for orientation only, the tasks name tests, not lines.
- Dependents of touched symbols that no task names: none found. Not checked: the dashboard reader of the sweep JSON (design V5, outside this repository).
