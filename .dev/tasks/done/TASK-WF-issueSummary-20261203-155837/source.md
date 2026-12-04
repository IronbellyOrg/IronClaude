# Summary: #1154 Write the owner's standing coordinator orders into the worker contract and fix the coordinator refs that contradict them

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/1154
- Type: feature
- Complexity: medium (rubric: `refs/claim.md`)
- Effort estimate: 6 hours
- spec-route: design - The issue lists all eight orders, their dates and explicit acceptance criteria. The remaining work is reconciling text and static rule tests within the coordinator policy system.

## What the issue asks for

Put the owner's eight dated standing coordinator orders in one list in section 4 of the worker contract. Reconcile the existing plan approval, pull request, cost approval and Git ownership rules with that list, while keeping the decisions reserved for the owner. Bring the coordinator references and workflow guide into agreement and add a rule test that pins each order's key phrase. This is a text and test change, not permission to change runtime guards or perform the outward actions described by the orders.

The orders cover starting implementation after a passed plan review, requesting pull request submission after implementation, coordinator publishing for an approved but guarded worker, low-risk local decisions, risk-based chain merge order, choosing the plan stage when a plan is missing, approved-plan live model costs, and the blocker and regeneration limits for publishing plans.

The accuracy check found the issue current against fetched `origin/integration` at `3f4fae5b69bd4668678f1bc86b9af0d429370cf2` on 2026-12-03. This checkout is older: the conflicting coordinator refs exist on integration but not locally. There are no merged pull requests or integration commits after issue creation; historical PR #1124 introduced the conflicting scaffolding before creation.

The estimate allows about 2 hours to reconcile the orders and existing exceptions, 2 hours for the contract and reference edits, and 2 hours for phrase tests, negative cases and consistency checks. This narrows the scout's complex guess to medium: several files are involved, but they form one documented coordinator policy system, with no runtime feature, security mechanism or migration change. If reconciling the rules requires changing permission enforcement or approval-record code, stop and revisit that scope and estimate rather than treating it as approved here.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/core/WORKER-CONTRACT.md | Add the one dated standing-orders list; reconcile WC-9, WC-17, the never-as-worker list, Git ownership, approval records and the brief wording. Preserve the existing narrow full-submit exception and frozen-worktree restrictions where still applicable. |
| /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/skills/sc-coordinator-protocol/refs/plan-approval.md | Integration line 8 requires the person's own answer and conflicts with the passed-review standing order. This is scaffolding, not an implemented approval engine. |
| /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/skills/sc-coordinator-protocol/refs/pull-request.md | Integration lines 5-8 forbid asking workers to submit and require a person-opened session. Reconcile with the post-implement and guarded-worker orders. |
| /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/skills/sc-coordinator-protocol/refs/chain.md | Keep ordered worker commands distinct from the new risk-based merge order and plan-stage choice. |
| /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/core/HOW-WE-WORK.md | Integration lines 374-378 describe unattended workers, forbid worker pr-submit and reserve outward actions to the coordinator; align the guide with the revised contract. |
| /home/coder/workspaces/worktrees/IronClaude/Coordinator/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md | Required byte-for-byte guide mirror; include it in consistency checks when the guide changes. |
| /home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/skills/test_worker_contract.py | Existing static phrase checks and negative fixtures provide a place to pin the eight orders and their limits. Check old phrases for contradictions rather than adding new checks beside incompatible old ones. |
| /home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/skills/test_coordinator_protocol.py | Existing scaffold structure and length checks may constrain reference edits. Keep them valid while changing the conflicting sentences. |
| /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/analysis/coordinator-local-improvements-20261203/report.md | Earlier local comparison records the policy gaps. Its old PR state and old line numbers are context, not current evidence. |
| /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/analysis/coordinator-local-improvements-20261203/ponytail-scores.md | U2 proposes the smallest text-and-rule-test change. |
| Related issues #957, #716, #1140 and #1147 | Existing related work; coordinate the approval exception, coordinator system, low-risk decisions and blocker/regeneration wording without expanding this issue into their implementations. |

## Analysis

None: the accuracy check found the issue current, so no analysis ran.

Codegraph and Augment tools were unavailable. The check used Read, read-only GitHub queries and fetched integration file and history inspection. No tests ran, source files were not edited, and private chat dates were not independently audited. The eight dated orders are treated as the issue's stated requirements, not as authority granted to this worker.

## Revision 1

- Replaces package: TASK-WF-issueSummary-20261203-155217 (archived under .dev/tasks/archive/TASK-WF-issueSummary-20261203-155217/)
- Review report: .dev/reflect/pre-issue1154-20261203155900/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
