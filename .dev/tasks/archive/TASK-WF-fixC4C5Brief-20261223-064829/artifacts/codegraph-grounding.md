# Codegraph grounding

## Run state

- index_state: fresh
- checked_at: 2026-12-23T06:48:06Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1332
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1332
- access: mcp

## Resolved symbols

- `_dispatch_all`, `_dispatch_asks`, `_PENDING_RESULT`, `detect_asks`, `is_copy`, `_is_human_reply`, `MACHINE_PREFIXES` in `src/superclaude/cli/sweep/asks.py`.
- `_settled_by` in `src/superclaude/cli/asks/decision_ingest.py:924-945`.
- `check_scan`, `push_message`, `first_relay`, `mailbox_arrival`, `busy_facts` in `tests/paid/timing.py`.
- `Suite._claude` and the coordinator launch in `tests/paid/harness.py`.

## Dependents

- `detect_asks`: `src/superclaude/cli/sweep/probes.py:1101`, `src/superclaude/cli/asks/decision_ingest.py:823`, tests in `tests/sweep` and `tests/asks`.
- `check_scan`: `delivered_within_limit`, the C4 and C5 cases in `tests/paid/test_terminal_asks_real.py`, tests in `tests/paid/test_harness.py` (27 callers in all).
- `MACHINE_PREFIXES` is also read by `src/superclaude/cli/asks/decision_match.py:24` (not changed).

## Pre-check

- Task 1 to Task 4: the named files and symbols exist; `_settled_by` is the second copy of the answer rule. Task 5 names a file that exists. No further dependent of the changed symbols is left unnamed.
