# Codegraph grounding

## Run state

index_state: fresh
checked_at: 2026-12-24T05:42:03Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1728
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1728
access: mcp

## Resolved symbols

- `jev_trial.py`: `FILING_TOKENS` (line 56), `_question` (212), `build_requests` (224), `_fill_and_send` (924), `start` (957), `_posed` (1010), `begin_check` (1015).
- `comment_scan.py:36` `kinds_found` (unchanged by the plan).
- `fetch_candidates.py:43` `SUMMARY_CHARS = 500`, `index_line` (unchanged by the plan).

## Dependents

- `_question`: called by `build_requests` only.
- `build_requests`: called by `_fill_and_send`, `begin_check` and the tests in `tests/skills/test_issue_jev_trial.py`.
- `FILING_TOKENS`: read by `over_limit` only.

## Pre-check

3 tasks checked: every named file exists or is to be created (`.dev/issues/1728/follow-up-issue.md`), every named symbol resolves, no dependent of a changed symbol is missing from a task.
