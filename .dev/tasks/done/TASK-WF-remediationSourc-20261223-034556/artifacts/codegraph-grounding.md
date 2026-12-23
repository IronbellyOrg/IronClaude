## Run state
index_state=fresh checked_at=2026-12-23T03:45:30Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1626 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1626 access=mcp
(one readiness check, shared with the troubleshoot run of this session)

## Resolved symbols
- _decide_cases: tests/cli/test_coordinator_standing_owned.py:318
- test_no_answer_of_decide_reads_the_worker_list: tests/cli/test_coordinator_standing_owned.py:373

## Dependents
- _decide_cases is called by test_no_answer_of_decide_reads_the_worker_list (lines 380, 398) and by the scratch script .dev/troubleshoot/.../repro_flaky.py; nothing under src/.

## Pre-check
Task 1: file tests/cli/test_coordinator_standing_owned.py exists; `_decide_cases` (318) and `FOLDER` (313) resolve; decide_idle.py:40 uses os.utime; repro_flaky.py exists; dependents named; 0 unnamed.
