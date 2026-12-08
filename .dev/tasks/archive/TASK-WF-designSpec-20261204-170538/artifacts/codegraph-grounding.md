# Codegraph grounding: TASK-WF-designSpec-20261204-170538

## Run state

| Field | Value |
|---|---|
| index_state | fresh (MCP status: 0 added, 0 modified, 0 removed; 5179 files indexed) |
| checked_at | 2026-12-04T17:07:40Z |
| worktree_root | /home/coder/workspaces/worktrees/IronClaude/issue-1142 |
| projectPath | /home/coder/workspaces/worktrees/IronClaude/issue-1142 |
| access | mcp |
| cli_version | 1.6.2 (pin 1.6.2, match) |
| tokens | none |

Markdown files are not indexed, so the skill and command text named in design section 4.3 was checked with `test -e`, not with the graph.

## Resolved symbols

| Symbol or file | Where (read from the graph outline) |
|---|---|
| `tests/paid/timing.py` | `RELAY_PREFIX` :18, `records` :21, `relay_lines` :46, `delivery_seconds` :60, `relay_count` :68, `suggestion_relayed` :72, `options_in_order` :81, `MARKER` :91, `relay_text` :132, `push_seen` :148, `mailbox_arrival` :185, `_runs_command` :205, `busy_verdict` :306, `busy_facts` :353, `TAIL_LINES` :391, `assistant_text_tail` :394 |
| `tests/paid/harness.py` | `DELIVERY_LIMIT_S` :50, `GRACE_S` :53, `COORDINATOR_BRIEF` :73, `env_prefix` :156, `claude_command` :170, `Suite` :222, `Suite.prefix` :252, `Suite._terminal` :314, `Suite.relay_pass` :407, `Suite._ticker` :419, `Suite.net_command` :430, `Suite.coordinator_transcript` :522, `Suite.wait_relay` :526, `Suite.save` :561 |
| `tests/paid/test_terminal_asks_real.py` | `ledger` :100, `delivered_within_limit` :108, `test_c0_pilot` :149, `test_c1_marker_ask_without_dispatch` :197, `test_c2_selection_ask` :242, `test_c3_no_relay_for_suggestion_or_quote` :268, `test_c4_dispatch_worker_ask` :292, `test_c5_real_automation_with_coordinator_busy` :366, `test_c6_two_asks_crash_and_concurrency` :465 |
| `src/superclaude/cli/sweep/` | `parse_worker_show` (probes.py :560 per design, 17 callers), `_rule_waiting_signal` (classify.py :290), `_shift_brief` (report.py :708) |
| New files (absent today) | `src/superclaude/cli/sweep/testsession.py`, `tests/skills/test_turn_end_marker.py` |

## Dependents

Graph rows are leads, not call-site citations. A caller row gives the caller's definition, so the plan names these as dependents.

| Symbol | Dependents found | Where the plan uses them |
|---|---|---|
| `wait_relay` | `delivered_within_limit`; stubs at `tests/paid/test_harness.py:690` and `:713` | Task 6, Task 8 |
| `delivered_within_limit` (6 callers) | `test_c1_marker_ask_without_dispatch`, `test_c2_selection_ask`, `test_c4_dispatch_worker_ask`, `test_c5_real_automation_with_coordinator_busy`, `test_c6_two_asks_crash_and_concurrency`, and the test at `tests/paid/test_harness.py:675` | Task 8, Tasks 10 to 13 |
| `env_prefix` (2 callers) | `Suite.prefix` (`harness.py:252`), `test_env_prefix_isolates_home_and_keeps_xdg` (`tests/paid/test_harness.py:101`) | Task 3 |
| `mailbox_arrival` | `busy_facts` (`timing.py:364`), `delivered_within_limit` (`test_terminal_asks_real.py:112`), tests at `tests/paid/test_harness.py:297` and `:546` | Task 2 |
| deleted helpers `relay_lines`, `delivery_seconds`, `relay_count`, `relay_text`, `suggestion_relayed`, `push_seen`, `assistant_text_tail` | tests at `tests/paid/test_harness.py` lines 157 to 162, 201, 204, 315, 648 to 672 and 721 (read by grep) | Task 14 |
| `parse_worker_show` (17 callers) | `_run_rows` (`probes.py`), 15 tests in `tests/sweep/test_probes_allowlist.py`, `_sweep_key` in `tests/observe/test_sweep_join.py` | Task 18 |
| `_shift_brief` | graph shows no callers (an empty answer is not proof of none); the design names the report body | Task 20 |

## Pre-check

- Files named by tasks and found: all of `tests/paid/{timing,harness,test_terminal_asks_real,test_harness}.py`, `tests/conftest.py`, `tests/paid/budget.py`, `tests/sweep/*`, `tests/observe/test_sweepfile.py`, `src/superclaude/cli/observe/sweepfile.py`, and the 12 skill and command files of design section 4.3 (`test -e` under `src/superclaude/`).
- Files the plan creates, absent today as expected: `src/superclaude/cli/sweep/testsession.py`, `tests/skills/test_turn_end_marker.py`.
- Symbols resolved: every `timing.py`, `harness.py` and `test_terminal_asks_real.py` symbol the tasks name resolves at the line the design gives. `MARKER` is `"DECISION NEEDED:"` at `src/superclaude/cli/sweep/asks.py:31`; WC-20 is at `src/superclaude/core/WORKER-CONTRACT.md:67`.
- Paid switches: `--paid-run` and `IRONCLAUDE_PAID_RUN=1` (`tests/conftest.py:37-38`, `tests/paid/budget.py:27`).
- Dependents of touched symbols that no task names: none found. Not checked: the dashboard reader of the sweep JSON (design V5, outside this repository).
