# Summary: #698 Release-worker and plan-approval checks rest on text matching and an assignee shortcut

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/698
- Type: bug
- Complexity: complex (rubric: `refs/claim.md`)
- Effort estimate: 20 hours
- spec-route: brainstorm — Complex, and the owner must first choose between four release-protection options and decide the approver rule

## What the issue asks for

Two restored pieces of the plan-approval package rest on weak checks. First, the launch-level guard blocks `release-worker` only by matching command text, so a worker can build the call another way and lift its own plan-only level. Second, the approver rule accepts any current assignee, so an old comment becomes valid when its author is later assigned. The owner must choose how release is protected and how approvers are decided, and a test must pin each choice. The accuracy check found both problems still present; only line numbers and the guard's match list changed.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/hooks/scripts/launch-level-guard.sh` | Text-matching guard (line 455); the plugins copy must stay identical |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/plugins/superclaude/hooks/scripts/launch-level-guard.sh` | Distributed mirror of the guard |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/issue_pipeline/release.py` | Writes `sessions/<id>.ok`, no approval check |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/issue_pipeline/cli.py` | `release-worker` command (line 201), reports `assignee_is_host_login` (line 371) |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/issue_pipeline/stage_predicates.py` | `_is_allowed_actor` (line 130), call sites at 180 and 208 |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/docs/designs/issue-pipeline-fu1.md` | Runbook; same-login risk and where the approver result must be stated |
| `/home/coder/workspaces/worktrees/IronClaude/Coordinator/docs/designs/issue-pipeline-guard-g2.md` | Guard design note; guard change needs independent review |
| Owner decision (chat) | Both acceptance criteria wait on the owner's recorded choice |

## Analysis

- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/698/analysis/analyze-issue_pipeline.md`
