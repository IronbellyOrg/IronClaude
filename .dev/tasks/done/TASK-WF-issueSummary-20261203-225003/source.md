# Summary: #820 [FEATURE] Issue watcher W12: Seven-day service-level review after the first live enable (FU-10)

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/820
- Type: feature
- Complexity: complex (rubric: `refs/claim.md`)
- Effort estimate: 20 hours
- spec-route: brainstorm — Complex issues always go to brainstorm, which hands off to `/sc:design`; the owner decisions (who posts, where the reader lives, enable date) are still open.

## What the issue asks for

After the issue watcher has been live for seven days, someone must run the four service-level numbers (p95 approval-to-launch, exit-0 share, claimed share, stale count) and review them with the owner. The function that computes them, `slo_numbers`, has no caller today, so a small reader (a `status` field or a command) must be built first. That reader must reach the older audit files `audit.jsonl.2` to `.4`, use a bigger read budget, and first get the handle-identity guard (DC-1). The review is recorded as an issue comment or ledger line; the owner gives the keep-or-switch-off decision in chat. Three owner decisions are still open: who posts the numbers, where the reader lives, and the first live enable date.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/issue_watch/cycle.py` | `SloNumbers` (line 2323) and `slo_numbers` (line 2343) on `origin/integration`; no caller |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/issue_watch/audit.py` | `AuditLog.read_tail` opens only `audit.jsonl` and `.1`; `STATUS_TAIL_BYTES` (256 KiB) and `ROTATE_BYTES` (5 MiB); needs the DC-1 guard before a larger budget |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/issue_watch/cli.py` | Where a status field or new command would be registered |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/issue_watch/test_slo_helper.py` | Existing fixture test for `slo_numbers` (only user besides the manual snippet) |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/docs/designs/issue-watcher.md` | Section 10.3 "SLO helper" (line 750) with design constraint DC-1; FU-10 at line 869 |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/docs/designs/issue-watcher-setup.md` | Manual snippet calling `cycle.slo_numbers` (line 468) |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/docs/designs/issue-watcher-live-test.md` | Live test record; U5, U9, U11 still NOT RUN, so the first live enable date is not set |
| Issue #717 and sister issues #821, #822, #823 | Umbrella issue and sibling items (W13 to W15); coordinate with #822 only for the order of first live enable |

## Analysis

None: the accuracy check found the issue current, so no analysis ran.

## Revision 1

- Replaces package: TASK-WF-issueSummary-20261203-222150 (archived under .dev/tasks/archive/TASK-WF-issueSummary-20261203-222150/)
- Review report: .dev/reflect/pre-issueSummary-20261203223040/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
