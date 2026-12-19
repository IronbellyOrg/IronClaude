## T1 card excerpt

The first-pass card is `/home/coder/workspaces/worktrees/IronClaude/issue-771/.dev/reflect/pre-issueCloseoutCoo-20261201134522/reflection-card.yaml` (coverage_pct_union 1.0 over 77 inferred rows; findings F-1 and F-2, both MEDIUM, are open for you to confirm or refute).

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-01T13:42Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-771 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-771

- Plan under review (9 tasks): `/home/coder/workspaces/worktrees/IronClaude/issue-771/.dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-134126/TASK-WF-issueCloseoutCoo-20261201-134126.md` (Task 1 holds the exact contract text in a text fence; Task 6 lists the test phrases `_PM_PHRASES`; Task 7 lists the mutations and walkthrough groups).
- Spec (the design, binding sections 3 to 6): `/home/coder/workspaces/worktrees/IronClaude/issue-771/.dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-134126/source.md`.
- Contract the plan edits (existing text, Issue pipeline duties near lines 349 to 359): `/home/coder/workspaces/worktrees/IronClaude/issue-771/src/superclaude/core/WORKER-CONTRACT.md`.
- Existing tests the plan extends: `/home/coder/workspaces/worktrees/IronClaude/issue-771/tests/skills/test_worker_contract.py`, `/home/coder/workspaces/worktrees/IronClaude/issue-771/tests/commands/test_worktrees_command.py`, `/home/coder/workspaces/worktrees/IronClaude/issue-771/tests/core/test_how_we_work_worktree_policy.py`.
- Command and guides the plan edits: `src/superclaude/commands/worktrees.md`, `src/superclaude/core/HOW-WE-WORK.md` (and its plugin mirror), `docs/user-guide/commands.md`.
- Earlier review of the previous plan (context for what must not recur): `/home/coder/workspaces/worktrees/IronClaude/issue-771/.dev/reflect/pre-issueCloseoutCoo-20261201115430/REPORT.md` (blocking findings M-B1 pinned-worktree mutation not caught by a phrase, M-B2 duty to report the difference dropped, M-B3 missing pins for Lessons, order and notice, M-B4 notice keyed on result.md, M-B5 no wake-time re-check).

## Coverage slice

The matrix of 77 inferred requirements, each with a verbatim quote and the plan location that covers it, is `/home/coder/workspaces/worktrees/IronClaude/issue-771/.dev/reflect/pre-issueCloseoutCoo-20261201134522/artifacts/coverage-matrix.md`. Rows are split by reviewer: reviewer 1 owns rows for D1 and D2 (notice, saved number, merge check, tokens); reviewer 2 owns the tests (section 5 and Task 6 to 9) and section 6; reviewer 3 owns D3, D4, the worktrees command, guides and the user guide.
