# Codegraph grounding (plan TASK-WF-issueSummary-20261208-160723)

## Run state

- index_state: stale
- access: mcp (lookup tools listed), not used
- checked_at: 2026-12-08T16:07:23Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1118
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1118
- tokens: graph:stale (status: latest file indexed 2026-12-03T13:56Z, 313 added and 131 modified files since; 7526 references pending from an interrupted index run)

Every lookup below used Grep, Glob and Read (the floor). Branch head is 199aa3860, equal to origin/integration (fast-forwarded by the coordinator), so PRs 1205, 1225 and 1226 are in the tree.

## Resolved symbols

| Symbol | Location read |
|---|---|
| `check_scan`, `relay_messages`, `first_relay`, `mailbox_arrival` | `tests/paid/timing.py:198`, `:307`, `:320`, `:356` |
| `Suite.wait_relay`, `Suite.print_relay`, `Suite.capture_titles`, `Suite.capture_sweep` | `tests/paid/harness.py:622`, `:633`, `:659`, `:691` |
| `paid_test_title`, `env_prefix` (ledger assignment) | `tests/paid/harness.py:192`, `:175-188` |
| `EXPECTED_USD`, `DELIVERY_LIMIT_S` (600), `GRACE_S` (120) | `tests/paid/harness.py:76`, `:52`, `:55` |
| `delivered_within_limit` | `tests/paid/test_terminal_asks_real.py:118` |
| `test_c0_pilot` .. `test_c6_two_asks_crash_and_concurrency` | `tests/paid/test_terminal_asks_real.py:261`, `:314`, `:368`, `:408`, `:458`, `:548`, `:649` |
| evidence folder env `IRONCLAUDE_PAID_EVIDENCE` | `tests/paid/test_terminal_asks_real.py:69` |
| budget overrides | `tests/paid/budget.py:45-49`; spent-so-far env `IRONCLAUDE_PAID_SPENT_USD` and `IRONCLAUDE_PAID_SPENT_CALLS` at `tests/paid/harness.py:728-729` |
| turn-end marker guard (U2, merged) | `tests/skills/test_turn_end_marker.py` (exists) |
| U3 module `src/superclaude/cli/sweep/testsession.py` | absent (U3 not built; gated) |

## Dependents

Callers of the reader and capture helpers, outside `test_harness.py` (58 references there): `delivered_within_limit` calls `Suite.wait_relay` and `check_scan` (`test_terminal_asks_real.py:125-126`) and `Suite.print_relay` (`:164`); C4 calls `capture_titles("at-ask")`, `capture_sweep("default")`, `capture_sweep("run")` and `capture_titles("at-end")` (`:508-510`, `:544`); `mailbox_arrival` is read by the C5 busy facts (`timing.py:523`). A harness fix in this plan reaches these.

## Pre-check

Floor checks (Grep, Read), no graph lookup: every file the five tasks name exists (`tests/paid/test_terminal_asks_real.py`, `tests/paid/harness.py`, `tests/paid/timing.py`, `tests/paid/test_harness.py`, `tests/paid/budget.py`, `tests/skills/test_turn_end_marker.py`, `src/superclaude/cli/sweep/asks.py`, `.dev/brainstorms/20261204-relay-harness-prints-ask-relay/design-spec.md`); the line numbers cited in the tasks were read in this run. `src/superclaude/cli/sweep/testsession.py` does not exist, as Task 4 says. Dependents of the paid helpers that no task names: `tests/paid/test_gate_canary.py` and `tests/paid/overlay.py` were not read (UNVERIFIED whether they use the changed helpers; Task 2 runs `uv run pytest tests/paid -q`, which covers them). Count: 5 tasks, 0 unresolved files.
