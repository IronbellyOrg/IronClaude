<!-- /sc:issue feature template (simple) -->

## Feature Summary

Change the process for fixing task lists that fail review. The request is: “If it is regenerated once and fails the 2nd review, the next fix phase should be surgical, not another regen”.

## Problem Statement

The owner describes the current process as: “After a tasklist fails with more than a threshhold of blockers it is regenerated.” A further failed review after regeneration should lead to surgical repair instead of another regeneration.

## User Story

As the owner, I want “the next fix phase” to “be surgical, not another regen” after the described second review fails.

## Proposed Solution

“If it is regenerated once and fails the 2nd review, the next fix phase should be surgical, not another regen”.

## Acceptance Criteria

- [ ] After a tasklist is regenerated once and fails the second review, the next fix phase is surgical, not another regeneration.
- [ ] VERIFIED current routing and its exceptions are reconciled with the requested behavior, including the more-than-six-blocker rule and regeneration cap (`src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:65-111`).

## Out of Scope

Not known yet.

## Components Affected (from `/sc:analyze`)

- VERIFIED `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:15-23`: normally four or more blockers, six HIGH labels, or ten Medium findings route to regeneration when blockers exist; three or fewer blockers, at most five HIGH labels and at most nine Medium findings route to surgical repair.
- VERIFIED `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:65-111`: more than six blockers normally override the already-regenerated flag and regenerate until a counter of three; at the cap they escalate. For six or fewer blockers, another regeneration route after a regeneration escalates rather than regenerates. An explicit owner order with a forced route is an exception.
- VERIFIED `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md:39-57`: surgical repair uses a copy and allows at most two fix cycles, three reviews total. `src/superclaude/agents/workflow-reviser.md:19-35` confines the reviser to blocking findings and one finding per edit.
- VERIFIED `src/superclaude/skills/sc-workflow-protocol/SKILL.md:97-103` owns Wave 4R; `tests/skills/test_workflow_remediation.py:20-48` and `:63-112` pin routing and its exceptions.
- VERIFIED installed `/home/coder/.claude/skills/sc-tasklist-protocol/SKILL.md:12-16` describes a separate roadmap-to-tasklist generator; its relationship to this repair request requires investigation, not an assumed change.
- Codegraph: index_state=fresh, checked_at=2026-12-12T03:23:42Z; degraded: graph:unlisted. MCP lookup tools and Auggie were unavailable; the pass used Grep, Glob and Read. Tests were not run.

## Related Issues/PRs

- #1272 (OPEN): Related; both concern planning and review, but #1272 addresses launch-context coverage rather than repair after a failed tasklist review.

## Priority

Medium: planned feature to change the review-repair process.

## Fix approach

Status: proposed at filing; not an approved plan.

Repo: IronbellyOrg/IronClaude. Base branch: integration (Assumption: use the project’s usual integration branch).

Allowed files: `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`, `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md`, `src/superclaude/skills/sc-workflow-protocol/SKILL.md`, `src/superclaude/commands/workflow.md`, `src/superclaude/core/WORKER-CONTRACT.md`, `tests/skills/test_workflow_remediation.py`, `tests/skills/test_worker_contract.py`; estimated limit 200 changed lines (Assumption: this is sufficient). Stop and ask first if a change would leave these files, needs a GitHub write, or breaks a test that pins existing wording.

Commands, in order: `/sc:workflow`, `/sc:implement`, `/sc:pr-submit --monitor 3`.

Steps, in order:

- Step 1: reconcile the request with the more-than-six-blocker standing rule and escalation path in `remediate.py`, `refs/remediation.md` and `WORKER-CONTRACT.md`; resolve any conflict before implementation. Assumption: the requested surgical phase applies even when the second review has more than six blockers.
- Step 2: update routing and applicable protocol/command wording, then extend `tests/skills/test_workflow_remediation.py` and any affected contract test. Preserve copy-only surgical repair, review gates, and safe handling of unresolved blockers.

Drawback: surgical repair of many blockers can require substantial targeted work. Rollback: revert the routing, protocol and test changes together.

## Test plan

- Tests to add or change: `tests/skills/test_workflow_remediation.py`, including a post-regeneration failed review with seven blockers that expects surgical rather than regenerate and thus fails on current code; cover four to six blockers, clean review, forced routes and cap interactions. Update `tests/skills/test_worker_contract.py` if the standing wording changes.
- Regression gate: `uv run pytest`, `make lint`, `make verify-sync` (Assumption: sync generated development mirrors before the sync check if source primitives change).
- How a reviewer verifies:
  - [ ] `uv run pytest tests/skills/test_workflow_remediation.py tests/skills/test_worker_contract.py` passes, including the post-regeneration cases.
  - [ ] `uv run pytest`, `make lint`, and `make verify-sync` pass; `git diff --cached --name-only` lists only the allowed files and any required task package files.

<!-- sc:issue:create template=issue-feature-simple -->
