## Feature Summary

Design an agent-only Coder workspace with its own GitHub login for automated agent workflows and responses to GitHub requests. The first deliverable is an architecture and risk assessment, before any build; the first use case is replacing Augment Code's code review with our own review pipeline.

## Problem Statement

The requested workspace needs an independent agent identity and a safe operating design. The existing `/sc:pr-submit` flow waits for and handles Augment and Codex reviews, so replacing Augment touches that flow (`src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`). Issue [#722](https://github.com/IronbellyOrg/IronClaude/issues/722) describes the shared-login problem. The issue watcher applies a human-approval check (`src/superclaude/cli/issue_watch/predicates.py`): it rejects GitHub bot actors and requires an allowed user ID; a machine-user login must also be excluded from human approvers explicitly.

## User Story

As the owner, I want an agent-only workspace with its own GitHub login and automated workflows, so agents can handle GitHub requests and review code without sharing a person's login.

## Proposed Solution

Write an architecture and risk assessment before any action to build the workspace. Cover each topic and its risks:

- Listeners and watchers.
- Communications.
- Guardrails.
- Pulling and pushing pipelines.
- Coordinators.
- Worktrees.
- Maintenance and cleanup.
- Risk assessment across all of the above.

The first use case is our own code-review pipeline in place of Augment Code review. Assess how the agent identity, review results and human approvals interact with existing systems.

## Acceptance Criteria

- [ ] A written architecture covers every topic listed above and identifies how the pieces communicate and operate.
- [ ] A risk register covers each topic, with a mitigation or an explicitly accepted-risk note for each risk.
- [ ] The design explicitly decides the separate GitHub login's permitted and prohibited actions and its status as an approver, preserving human-only approval.
- [ ] The design explains changes needed to `/sc:pr-submit` and review polling when Augment is replaced.
- [ ] A plan defines and validates a replacement-review quality bar against Augment on real pull requests before Augment is switched off, using the code-review evaluation work in [#924](https://github.com/IronbellyOrg/IronClaude/issues/924) where applicable.
- [ ] The owner approves the design before any build starts.

## Out of Scope

Assumption: building the workspace, creating the GitHub account and turning Augment off are outside this design-first issue and wait for an approved design.

## Components Affected (from `/sc:analyze`)

- `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`: attended review polling and handling for Augment and Codex.
- `src/superclaude/cli/review/panel.py`: review panel configuration and model selection.
- `src/superclaude/cli/eval/orchestrator.py`: evaluation scheduling, relevant to assessing review quality.
- `src/superclaude/cli/issue_watch/predicates.py`: approval checks, including allowed and excluded IDs and rejection of bot actors.
- Coder repository, `IronbellyOrg/Coder`: workspace templates; a new workspace type is a Coder change. Its templates were not read in this pass.

Quick analysis used Glob, Grep and Read. Codegraph: index_state=fresh, checked_at=2026-11-27T21:34:57Z; degraded: graph:unlisted (MCP lookup tools unavailable). Auggie was unavailable.

## Related Issues/PRs

**Identity and workspace**
- [#722](https://github.com/IronbellyOrg/IronClaude/issues/722): shared human and agent login and approval identity.

**Review quality and replacement**
- [#924](https://github.com/IronbellyOrg/IronClaude/issues/924): automated evaluation pipeline for new models, including the planned code-review evaluation quality bar.
- [#549](https://github.com/IronbellyOrg/IronClaude/issues/549) and [#520](https://github.com/IronbellyOrg/IronClaude/issues/520): Review Panel work.
- [#421](https://github.com/IronbellyOrg/IronClaude/issues/421) and [#456](https://github.com/IronbellyOrg/IronClaude/issues/456): related review polling failure cases.

**Watcher, coordination and safeguards**
- [#777](https://github.com/IronbellyOrg/IronClaude/issues/777): map and automate watcher and coordinator work.
- [#770](https://github.com/IronbellyOrg/IronClaude/issues/770), [#716](https://github.com/IronbellyOrg/IronClaude/issues/716), [#757](https://github.com/IronbellyOrg/IronClaude/issues/757), [#655](https://github.com/IronbellyOrg/IronClaude/issues/655) and [#331](https://github.com/IronbellyOrg/IronClaude/issues/331): related watcher, coordinator and polling work.
- [#702](https://github.com/IronbellyOrg/IronClaude/issues/702): default-branch protection.

## Priority

Medium: planned feature, with architecture and risk assessment required before implementation.

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: integration.

Commands, in order: `/sc:brainstorm --depth deep`, then `/sc:research` for GitHub App versus machine-user identity, then a spec review; only after owner approval, `/sc:workflow` for implementation planning. Assumption: these are proposed planning steps, not permission to create an account or build.

Steps, in order:

- Step 1: Assess the architecture and risks for all named topics, examining Coder workspace templates and `src/superclaude/cli/issue_watch/`.
- Step 2: Research identity options while preserving the requested separate login, its permissions and human-approval boundary in `src/superclaude/cli/issue_watch/predicates.py`.
- Step 3: Design the review pipeline and integration with `src/superclaude/skills/sc-pr-submit-protocol/`, `src/superclaude/cli/review/` and `src/superclaude/cli/eval/`; define the comparison and quality bar with #924.
- Step 4: Review the written spec and risk register with the owner. After their go, plan implementation against the affected components; do not build under this issue without that go.

## Test plan

- Tests to add or change: no code tests are assumed for this design-only work. Manually review the architecture and risk register against every named topic and guardrail, including whether the agent identity could satisfy human approval.
- Regression gate: assumption: any later implementation must pass the full test suite, lint and sync checks. For this design, check the proposed gate is recorded and applicable before implementation.
- How a reviewer verifies: inspect the design and risk register, trace the proposed permission and approval boundaries, and check the proposed dry run compares replacement review findings against Augment comments on real past pull requests against an agreed quality bar. This is a proposed future dry run, not a claim it has already run.

<!-- sc:issue:create template=issue-feature-simple -->
