# Summary: #980 [BUG] Asks from terminals with no Orca Dispatch fail to reach the coordinator

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/980
- Type: bug
- Complexity: complex (rubric: `refs/claim.md`)
- Effort estimate: 40 hours
- spec-route: brainstorm - Complex issue; the four owner decisions (both channels, `DECISION NEEDED:` marker, asks from claimed sessions bound to the Run, a safety net not tied to one session's memory) are fixed, so the brainstorm compares only how to build them and fixes the delivery time limit and the paid test design.

## What the issue asks for

Questions and approval prompts in worker terminals that have no active Orca Dispatch can stay unseen by the coordinator and the owner, and a seen ask can be wrongly treated as already answered. Every real ask must reach the coordinator, or be seen and relayed by it to the owner, within a stated time, including interactive selections, and a grey suggestion must never count as an ask. The owner decided on 2026-12-02 that the fix has both channels (a message where a Dispatch is bound, plus polling every open session), a fixed marker line `DECISION NEEDED:` in the worker contract and launch prompt pinned by a test, asks from `/sc:issue --claim` sessions bound to the Run, and a polling safety net that re-arms itself or shows on the dashboard. A real, paid end-to-end suite is part of the work.

The accuracy check found the issue out of date in its line numbers (every reference moved) and in the contract rows (S13, handoff steps H1 to H9, #968 coordinator-owned start); nothing for the four decisions exists yet.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/core/WORKER-CONTRACT.md` | WC-14 (:66), sweep (:129), S3 to S6 and S13 rows (:140-150), adoption and handoff (:332-347); the marker rule goes here (owner go needed for contract edits) |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/sweep/probes.py` | Read-only Orca allowlist (:56-73), contract and transcript readers (:868, :952); the forbidden-verb scan keeps it read-only |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/sweep/classify.py` | Rules table (:347-353); a new ask rule joins here |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/sweep/report.py` | Report groups (PR #1036); where asks are shown |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` | Launch prompt; needs the marker rule (PR #1017) |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` | Claim launch path (:47-60) |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/hooks/scripts/worker-stop-guard.sh` | Log-only Stop hook (PR #981); possible phase-2 writer |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/eval/suites/real.yaml` and `tests/skills/test_api_error_recovery_run.py` | Existing real-CLI test tooling for the paid suite |
| Issues #950, #788, #793, #409, #716, #757 | Stop hook, worker start records, coordinator playbook, dashboard, release umbrella, external sweep; #409 and #716 are the dashboard route of decision 4 |

## Analysis

- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/980/analysis/analyze-sweep.md`
- Accuracy check: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/980/accuracy-check.md`
