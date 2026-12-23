# Codegraph grounding

## Run state

- index_state: fresh
- checked_at: 2026-12-23T03:41:00Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1332
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1332
- access: mcp (status lists 0 added, 0 modified, 0 removed)

## Resolved symbols

- `Suite._claude` in `tests/paid/harness.py:445-471`: the launch retry loop.
- `LAUNCH_FAILED` in `tests/paid/harness.py:49`: the pattern for the launcher's exec failure.
- `claude_command` in `tests/paid/harness.py:273-290`: builds the typed line; it always holds `--session-id <id>`.
- `Suite.screen` in `tests/paid/harness.py:508-511`: the visible terminal screen as joined lines.
- `test_the_launch_retry_resends_only_on_the_real_exec_failure` in `tests/paid/test_harness.py:389-428`.

## Dependents

- `Suite._claude` is called by `Suite.start_worker` (`tests/paid/harness.py:493-496`) and by the coordinator launch (`tests/paid/harness.py:427`), read with Grep and Read.
- `tests/paid/test_harness.py:141` asserts the text `self._claude("coordinator"` in the harness source; unchanged by this work.

## Pre-check

- Task 1: `tests/paid/harness.py` and `tests/paid/test_harness.py` exist; `_claude`, `LAUNCH_FAILED`, `claude_command` and both named tests resolve; both callers of `_claude` are listed. No dependent is left unnamed. `claude_command` is also typed once by the C4 case (`tests/paid/test_terminal_asks_real.py:491-494`), with no retry, so it cannot start twice.
- Task 2: `tests/paid/budget.py`, `tests/paid/harness.py` and `tests/paid/test_terminal_asks_real.py` exist; `limit` resolves; `.dev/eval-runs/issue-1332-paid-run-2` and its log are git-ignored.
