# Codegraph grounding (plan TASK-WF-issueSummary-20261208-163528)

Carried from the package it replaced (`.dev/tasks/archive/TASK-WF-issueSummary-20261208-160723/artifacts/codegraph-grounding.md`, same run).

## Run state

- index_state: stale
- access: mcp (lookup tools listed), not used
- checked_at: 2026-12-08T16:07:23Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1118
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1118
- tokens: graph:stale

Every lookup used Grep, Glob and Read (the floor). Branch head 199aa3860 equals origin/integration, so PRs 1205, 1225 and 1226 are in the tree.

## Resolved symbols

`check_scan`, `relay_messages`, `first_relay`, `mailbox_arrival` (`tests/paid/timing.py:198`, `:307`, `:320`, `:356`); `Suite.wait_relay`, `Suite.print_relay`, `Suite.capture_titles`, `Suite.capture_sweep` (`tests/paid/harness.py:622`, `:633`, `:659`, `:691`); `delivered_within_limit` (`tests/paid/test_terminal_asks_real.py:118`); cases C0 to C6 at `tests/paid/test_terminal_asks_real.py:261`, `:314`, `:368`, `:408`, `:458`, `:548`, `:649`; budget overrides `tests/paid/budget.py:45-49`. `src/superclaude/cli/sweep/testsession.py` does not exist.

## Dependents

`delivered_within_limit` calls `Suite.wait_relay` and `check_scan` (`tests/paid/test_terminal_asks_real.py:125-126`) and `Suite.print_relay` (`:164`); C4 calls `capture_titles` and `capture_sweep` (`:508-510`, `:544`); `mailbox_arrival` is read by the C5 busy facts (`tests/paid/timing.py:523`).

## Pre-check

Floor checks (Grep, Read): every file the five tasks name exists; the line numbers cited were read in this run; the three repaired tasks (Task 1 grep, Task 1 evidence criterion, Task 4 read target) were re-read after the repair, and the new Task 1 grep returns no match on the current tree (re-reviewer check). `tests/paid/test_gate_canary.py` and `tests/paid/overlay.py` were not read (UNVERIFIED whether they use the changed helpers). Count: 5 tasks, 0 unresolved files.
