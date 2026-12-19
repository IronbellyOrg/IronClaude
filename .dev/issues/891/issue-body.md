## Feature Summary

Add Implement as an issue-watcher trigger and keep the Project Status aligned with the issue's claim, execution and review pipeline.

## Problem Statement

An owner needs an approved, assigned and correctly labelled issue moved to Implement to run `/sc:implement` on its tasklist, and needs the board to reflect each next step. Today that is not automatic at every step: the watcher accepts only Research, Spec, Plan and Debug (`src/superclaude/cli/issue_watch/predicates.py:300`), and its launch prompt cannot select implement (`src/superclaude/cli/issue_watch/launch.py:33`). Claim builds stage-specific next steps that explicitly never run implementation, posts comments and launches as appropriate; it does not specify a status move for each stage (`src/superclaude/skills/sc-issue-protocol/refs/claim.md:80`, `:86`, `:94`). The coordinator's documented plan-approval flow mirrors the label and Status after approval (`src/superclaude/core/WORKER-CONTRACT.md:300`); at completion it invokes `complete` after a worker contract or agent result, and success moves to In review while failed, blocked and partial results do not (`src/superclaude/core/WORKER-CONTRACT.md:302`; `src/superclaude/cli/issue_pipeline/complete.py:51`). The current completion table sends each supported starting stage straight to In review, not through Spec → Plan → Implement (`src/superclaude/cli/issue_pipeline/complete.py:53`). Governed Worktree and Full launches are currently gated (`src/superclaude/cli/issue_watch/launch.py:48`).

## User Story

As an issue owner, I want the watcher and coordinator to run the selected next step and keep the issue's Status in sync, so the Project board reflects actual progress.

## Proposed Solution

Extend the watcher, claim pipeline and coordinator to recognize Implement, run the issue's existing tasklist with `/sc:implement`, and synchronize status changes and user-directed continuation with the pipeline below. Preserve existing approval, assignment and label safeguards and coordinator-owned Project writes.

## Acceptance Criteria

- [ ] An issue placed in Implement triggers `/sc:implement` on the tasklist created for that issue only when it came from Backlog, Ready or In Review and is approved, assigned and correctly labelled; other source statuses or missing prerequisites do not trigger it.
- [ ] Full pipeline starting at Research moves to In Review when research completes.
- [ ] Full pipeline starting at Spec moves to Plan when spec completes, then to Implement, then to In Review when implementation completes.
- [ ] Full pipeline starting at Plan moves to Implement when planning completes, then to In Review when implementation completes.
- [ ] Full pipeline starting at Implement moves to In Review when implementation completes.
- [ ] Full + Submit follows the same stage transitions and ends in In Review after the pull request has been filed.
- [ ] Worktree pipeline moves the issue to In Review after its steps complete.
- [ ] When the user moves a worktree-pipeline issue out of In Review, the coordinator instructs the agent in that worktree to run the appropriate command with context from the issue comments or description.
- [ ] When the user instructs the agent in-session to proceed with next steps, the issue moves to the Status matching the step the user is proceeding with.

## Out of Scope

Not known yet.

## Components Affected (from `/sc:analyze`)

- `src/superclaude/cli/issue_watch/predicates.py:300` and `src/superclaude/cli/issue_watch/launch.py:33`: accepted statuses, closed prompt pattern and status-to-stage routing; `launch.py:48` is the existing governed-level gate.
- `src/superclaude/commands/issue.md:43` and `src/superclaude/skills/sc-issue-protocol/refs/claim.md:80`: claim flags, stage commands, next-steps and launch behavior; `claim.md:82` defines the worktree plan boundary.
- `src/superclaude/core/WORKER-CONTRACT.md:294`: coordinator handoff, approval, status mirroring and completion duties; `src/superclaude/cli/issue_pipeline/complete.py:53` and `:346`: result handling and successful completion move, not intermediate-stage progression. `docs/designs/issue-watcher-status-pipelines.md:71` documents the result-file handoff and coordinator-only Project write.
- `tests/issue_watch/test_predicates.py`, `tests/issue_watch/test_launch.py`, `tests/issue_watch/test_cycle.py`, and `tests/issue_pipeline/test_complete.py`: existing regression surfaces.
- Quick static analysis used Glob, Grep and Read. Codegraph: index_state=fresh, checked_at=2026-11-26T17:08:18Z; degraded: graph:unlisted (lookup MCP tools unavailable); Auggie unavailable. No runtime verification was performed.

## Related Issues/PRs

Possible overlaps: #772, #770, #771, #773, #761, #717, #777, #733, #789 and #788.

## Priority

Medium: planned feature, the Priority rule's planned-feature trigger.

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: integration.

Commands, in order: `/sc:workflow`, `/sc:implement`, then `/sc:pr-submit --monitor 3`.

Steps, in order:

- Step 1: Plan the status transition and previous-status evidence in `src/superclaude/cli/issue_watch/` and extend its eligibility and closed prompt routing for Implement without bypassing approval or the governed-level gate.
- Step 2: Update `src/superclaude/commands/issue.md`, `src/superclaude/skills/sc-issue-protocol/refs/claim.md` and the launch prompt to route the issue tasklist into `/sc:implement`; update coordinator duties and `src/superclaude/cli/issue_pipeline/complete.py` for the specified stage progression and user-directed continuation.
- Step 3: Update `docs/designs/issue-watcher-status-pipelines.md` and corresponding watcher, coordinator and claim tests; verify existing protections around user moves, approval and failed outcomes.

Assumption: the existing tasklist must be available to the worktree agent; handling a missing or ambiguous tasklist should stop rather than select one arbitrarily. Assumption: the existing governed-level gate remains in force until separately authorized.

## Test plan

- Tests to add or change: `tests/issue_watch/test_predicates.py`, `test_launch.py`, `test_cycle.py`, `tests/issue_pipeline/test_complete.py`, and claim/coordinator tests for all allowed and disallowed source statuses, prerequisites, each pipeline transition, missing tasklist, failed outcomes, review re-entry and in-session continuation.
- Regression gate: full suite, lint and sync checks using `uv run pytest`, `make lint` and `make verify-sync`.
- How a reviewer verifies: run the focused watcher and pipeline tests with `uv run pytest tests/issue_watch/ tests/issue_pipeline/`, then the regression gate; passing tests must demonstrate the requested transitions and preserve existing safety checks. Assumption: use mocked Project updates and agent calls for automated verification rather than modifying a live issue.

<!-- sc:issue:create template=issue-feature-simple -->
