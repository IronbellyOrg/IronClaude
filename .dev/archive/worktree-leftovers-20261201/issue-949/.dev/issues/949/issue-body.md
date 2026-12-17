<!-- /sc:issue bug template (simple). Copy to <D>/issue-body.md and fill every placeholder in place. Keep every heading. Write "Not known yet" under a heading when the description and the codebase pass give nothing; never invent a fact. The exception is ## Priority, ## Fix approach and ## Test plan: fill them at every depth from the codebase pass, never write "Not known yet" there, and state any assumption in the section (rules in refs/create.md). -->

## Bug Summary

For watcher-triggered claims at worktree and full pipeline levels, the claim-launched agent becomes a second coordinator rather than leaving the primary project coordinator owning the active work in the new worktree.

## Environment (OS, version)

- OS: Not known yet
- Version: Not known yet

## Current Behavior

The watcher alerts the coordinator when an issue meets the four criteria: assigned, labeled, approved, and in the correct status. A claim worker handles the claim; at worktree and full levels its launched agent becomes a second coordinator. The current coordinator contract starts no worker for those levels.

## Expected Behavior

1. A claim worker still handles the initial claim steps, creates the worktree, and spawns the initial agent, which it owns.
2. The initial agent is limited to worktree setup and pre-flight steps.
3. Once the claim worker in the Coordinator worktree finishes the claim, it must communicate with the primary coordinator, which then creates its own agent in the new worktree.
4. The initial agent writes a handoff document for the new agent in that worktree, then closes itself down.
5. The primary coordinator owns the only active work in the worktree; both the claim worker in the Coordinator worktree and its initial agent have completed, closed, and been cleaned up.

## Steps to Reproduce

1. Have the watcher detect an issue that is assigned, labeled, approved, and in the correct status.
2. Let the coordinator initiate a claim at pipeline level worktree or full and observe ownership of the launched agent.

## Impact Assessment (Severity, Blast Radius)

- Severity: medium — coordinator ownership is degraded; the owner describes a handoff workaround.
- Blast Radius: watcher-triggered worktree and full claims and their agents across a project's worktrees.

## Error Messages

```text
Not known yet
```

## Codebase Context (from `/sc:analyze`)

Components Affected:
- `src/superclaude/core/WORKER-CONTRACT.md:298`–`305`: one coordinator owns watcher-claimed issues, but for worktree, full and full submit the claim launches an agent and the coordinator starts no worker.
- `src/superclaude/skills/sc-issue-protocol/refs/claim.md:99`–`126`: claim waves 7 and 8 create or reuse the worktree and launch the agent for non-none levels.
- `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:29`–`58`: the script copies claim data before launching an agent and applies launch enforcement.
- `src/superclaude/cli/issue_pipeline/brief.py:52`: coordinator worker-brief construction is a related integration point.
- `src/superclaude/cli/issue_watch/predicates.py:347`: watcher candidate ordering is a related upstream integration point.

Codegraph: index_state=fresh, checked_at=2026-11-30T18:59:59Z; degraded: graph:unlisted. MCP graph lookup and Auggie were unavailable; the quick pass used Glob, Grep and Read. This is static analysis, not a live reproduction.

## Related Issues

- #891 — trigger and claim pipeline Implement Status.
- #918 — missing reliable level and stage for early-stopped watcher claims, and stuck-launch visibility.
- #772 — watcher stage flow and Pipeline Full semantics.
- #777 — mapping and automating the watcher/coordinator chain.
- #774 — watcher and coordinator documentation and worker-contract contradictions.
- #761 — potential watcher and coordinator gaps to check.

## Priority

Medium: degraded behaviour with a workaround — the owner describes a manual handoff takeover.

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: integration.

Commands, in order: `/sc:workflow`, then `/sc:implement`, then `/sc:pr-submit --monitor 3` when authorized.

Steps, in order:

- Step 1: Update `src/superclaude/core/WORKER-CONTRACT.md` and `src/superclaude/skills/sc-issue-protocol/refs/claim.md` to define the claim worker, restricted initial agent, coordinator notification, handoff and cleanup sequence while retaining the primary coordinator's ownership.
- Step 2: Adapt `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` and its launch prompt as needed; inspect `src/superclaude/cli/issue_pipeline/` and `src/superclaude/cli/issue_watch/` for integration changes, retaining existing launch enforcement and claim safety checks.
- Assumption: preserve existing behavior for pipeline none and full submit unless analysis of the implementation establishes a necessary change; the requested acceptance criteria explicitly name worktree and full.
- Assumption: the existing manual takeover is a usable workaround until this change ships.

## Test plan

- Tests to add or change: `tests/skills/test_issue_orca_worktree.py` and relevant `tests/issue_watch/` tests for both worktree and full, restricted initial-agent scope, notification, handoff, ownership and cleanup; cover launch failure and retries without duplicate active work. Assumption: existing test seams can simulate the agent lifecycle; otherwise add an appropriate integration test.
- Regression gate: full test suite, lint and sync checks: `uv run pytest`, `make lint`, `make verify-sync`.
- How a reviewer verifies: run those checks and a controlled end-to-end claim at both levels; pass means all five expected behaviors hold and no second active coordinator remains. Assumption: a suitable authorized Orca test environment is available for the live check.

<!-- sc:issue:create template=issue-bug-simple -->
