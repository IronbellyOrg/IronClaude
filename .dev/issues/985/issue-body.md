<!-- /sc:issue bug template (simple). -->

## Bug Summary

A worktree or full claim made outside the watcher can leave a ready handoff that no coordinator adopts and a person cannot settle. A later claim of the same issue is blocked with `handoff-open`.

## Environment (OS, version)

- OS: Not known yet
- Version: Proposed PR #968, commit `4dcecd0ad`; the fetched `origin/integration` does not yet contain its handoff implementation.

## Current Behavior

Wave 8 writes a ready handoff even when the watcher did not make the claim. Without a watcher `claimed` entry, the coordinator does not adopt it. The documented legacy manual launch can start an agent for worktree or full level but does not settle the handoff; a ready handoff cannot be settled by hand. A later claim is blocked by the open handoff. Failed worktree handoffs follow a separate failure path and can be settled by a person.

## Expected Behavior

A claim outside the watcher has a safe, defined way to proceed and stop blocking later claims, while preserving the rule that a worker is never started twice.

## Steps to Reproduce

1. With the proposed PR #968 behavior present, make a worktree or full `/sc:issue --claim` manually, not through the watcher.
2. Attempt a second claim for the same issue while the ready handoff remains open; observe `handoff-open`.

## Impact Assessment (Severity, Blast Radius)

- Severity: medium; the documented manual launch can start work but leaves later claims blocked.
- Blast Radius: worktree and full claims not made by the watcher, and subsequent claims of those issues.

## Error Messages

```text
handoff-open
```

## Codebase Context (from `/sc:analyze`)

The fetched `origin/integration` does not contain `src/superclaude/cli/issue_pipeline/handoff.py`; PR #968 is open. The handoff findings below are from its head, commit `4dcecd0ad`, rather than integration.

- `src/superclaude/skills/sc-issue-protocol/refs/claim.md:127` writes a handoff in Wave 8; lines 137-139 handle failed worktrees and the open-handoff refusal, and line 161 documents manual claims and the legacy launch limitation.
- `src/superclaude/cli/issue_pipeline/handoff.py:413` blocks creation when an earlier handoff is unsettled; line 484 restricts direct settlement to outcomes other than ready. `src/superclaude/cli/issue_pipeline/cli.py:166` exposes handoff creation, show and mark commands.
- `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1826` contains the legacy launch path; `src/superclaude/core/WORKER-CONTRACT.md:320` defines coordinator steps H1-H6, including eligibility, agent counting and adoption reservation. At line 326 the issue-and-stage adoption key is a separate limitation for later attempts.
- `tests/issue_pipeline/test_handoff.py`, `test_handoff_cli.py`, `test_handoff_concurrency.py` and `test_handoff_crash.py` cover the proposed handoff area.

Codegraph: index_state=fresh, checked_at=2026-12-01T06:30:45Z; degraded: graph:unlisted. The graph lookup tools and Auggie were unavailable; inspected Git revisions directly instead.

## Related Issues

- #949: parent issue for coordinator-owned worktree and full claims.
- PR #968: proposed handoff implementation and [review thread](https://github.com/IronbellyOrg/IronClaude/pull/968#discussion_r4749877889) that identified this policy decision.
- #788: coordinator worker-start and unknown-outcome handling.
- #770: watcher-to-coordinator claim handoff and results.
- #772: watcher stage flow and pipeline levels.
- Per-attempt adoption-key follow-up: separate sibling addressing the issue-and-stage adoption key; issue number not yet known.

## Priority

Medium: degraded behaviour with a documented workaround: the legacy manual launch can start work, although it does not unblock a later claim.

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: integration.

Commands, in order: `/sc:brainstorm`, `/sc:workflow`, `/sc:implement`, `/sc:pr-submit --monitor 3`.

Steps, in order:

- Step 1: Brainstorm and weigh all four options without preselecting one: no handoff for manual claims; a person-operated settle or retire command; coordinator adoption on its next wake; expiry. Compare each against the no-double-start safety property, including uncertain and concurrent starts, then choose a policy.
- Step 2: Plan and implement the chosen policy across the relevant claim protocol, `handoff.py` and CLI, legacy launch path, coordinator contract H1-H6 and tests. Address already-open ready handoffs as well as new claims.
- Step 3: Review and submit against the named repo and base branch after the regression gate.

Assumption: The chosen policy must safely handle handoffs already left open, not only prevent new ones.

## Test plan

- Tests to add or change: update `tests/issue_pipeline/test_handoff.py` and `test_handoff_cli.py` for the selected policy and existing open ready records; extend `test_handoff_concurrency.py` and `test_handoff_crash.py` for races, uncertain starts and recovery, proving no second worker starts. Update claim protocol or legacy launch tests as needed.
- Regression gate: `uv run pytest`, `make lint`, and `make verify-sync`.
- How a reviewer verifies: on a safe disposable issue, make a manual worktree or full `/sc:issue --claim`, apply the chosen policy, then claim the same issue a second time. Verify the handoff no longer blocks the later claim once safely resolved and that no worker starts twice; check behavior when an earlier start is uncertain.

Assumption: A disposable issue and an Orca setup are available for the live reviewer check; preserve the existing safety refusal when the earlier start cannot be established.

<!-- sc:issue:create template=issue-bug-simple -->
