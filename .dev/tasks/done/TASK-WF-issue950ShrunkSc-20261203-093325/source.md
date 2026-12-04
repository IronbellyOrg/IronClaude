Issue 950, shrunk scope (owner decision relayed by the coordinator, 2026-12-03; it replaces the earlier W0 and W2 slice). R-1: In the existing log-only hook src/superclaude/hooks/scripts/worker-stop-guard.sh, a session is a worker only when Orca's worker-list shows an open dispatch for this terminal's ORCA_TERMINAL_HANDLE. R-2: Anything else (no row, Orca error, timeout) means allow. R-3: The hook reads no transcript preamble. R-4: The hook stays log-only and never blocks. R-5: In src/superclaude/core/WORKER-CONTRACT.md (Answers and acks, Addendum 1 item 2), after every reply to a worker the coordinator reads that worker's screen within one minute and types a nudge if it is idle. R-6: Not in scope: blocking, enforce, the cap row, the StopFailure hook, the live matrix; never merge.

## Revision 1

- Replaces package: TASK-WF-issue950ShrunkSc-20261203-082753 (archived under .dev/tasks/archive/TASK-WF-issue950ShrunkSc-20261203-082753/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-950-wp/.dev/reflect/pre-issue950shrunksc-20261203082938/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
