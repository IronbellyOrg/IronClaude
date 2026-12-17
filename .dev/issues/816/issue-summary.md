# Summary: #816 [FEATURE] Issue watcher W8: Alert after three bad cycles (FU-4)

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/816
- Type: feature
- Complexity: complex (rubric: `refs/claim.md`)
- Effort estimate: 40 hours
- spec-route: brainstorm — Complex issue with an undecided alert sink and several items gated on live tests; hands off to `/sc:design`

## What the issue asks for

Make `issue-watch status` read the audit log and exit non-zero after three cycles in a row that end with exit 3, 4, 5, 6 or 7, and let a good cycle clear it. The issue also carries W9 to W15 (conditional GitHub reads, permission mode of launched sessions, one retry of an unknown launch, a seven-day review of the SLO numbers, a size bound for `dispatch.json`, a local-disk check for `state_dir`, and the runbook update), and the merged-in W6 shadow-run acceptance check (#814) as its first step. Most of W9 to W15 wait on a trigger or a live test, and the alert sink for W8 is not chosen.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/issue_watch/cli.py` | `status` (179-197) and `check-config` (200+) commands |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/issue_watch/cycle.py` | `status_report` ignores the audit log (1400-1473); `slo_numbers` has no production caller (1497); state_dir network check (51, 295) |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/issue_watch/audit.py` | `REASON_TABLE` gives each reason its exit code; the log writer and its rotation |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/issue_watch/launch.py` | `retry_argv` and the unverified operation-id key paths (W11) |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/issue_watch/record.py` | `reset_entry` and the store entries (W13) |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/docs/designs/issue-watcher-setup.md` | Runbook; sections on FU-4 (558) and the FU list (672-680) |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/docs/designs/issue-watcher.md` | Design; FU table (863-871), owner question Q2 (873) |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/issue_watch/` | Existing tests (`test_cli.py`, `test_slo_helper.py`, `test_cycle.py`, `test_audit.py`) |
| Issue #717 and #814 | Umbrella issue and the merged-in W6 |

## Analysis

- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/816/analysis/analyze-issue_watch.md`
- Accuracy check: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/816/accuracy-check.md` (verdict out_of_date)
