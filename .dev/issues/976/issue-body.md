<!-- /sc:issue feature template (simple). -->

## Feature Summary

Allow the watcher to act on Implement and generate a pipeline prompt that reaches `/sc:implement` after review of the issue and supporting material. This is already implemented on `origin/integration` by #944 and #946 for #891; verify the deployed branch and real-world behavior, and close this issue as a duplicate if they cover the request.

## Problem Statement

The Coordinator checkout's watcher does not accept Implement, so it cannot dispatch that status from this checkout. The actual reason issue #446 was skipped has not been verified; the integration implementation has additional eligibility checks that may also matter.

## User Story

As a watcher operator, I want an eligible issue in Implement to generate an implementation prompt after its issue and supporting material are reviewed, so its instructions can be executed.

## Proposed Solution

Verify which branch and installed version the watcher actually runs, and whether the integration implementation is deployed. The watcher sends an `/sc:issue --claim` prompt with `--stage implement`; the claim pipeline locates the issue's tasklist and specifies `/sc:implement <tasklist path>`. If the behavior covers the request, close as a duplicate of #891 rather than reimplementing it. Track the separately reported safety and documentation follow-ups in their existing context.

## Acceptance Criteria

- [ ] An eligible Implement issue produces an implement-stage claim prompt and the claim pipeline specifies `/sc:implement` with the uniquely located tasklist; ineligible cases remain blocked by existing gates.
- [ ] Verify the deployed watcher version and the actual skip reason for #446; do not infer it from this stale checkout.
- [ ] Confirm coverage of the requested behavior and close as duplicate of #891 if no distinct gap remains.

## Out of Scope

Not known yet.

## Components Affected (from `/sc:analyze`)

- `src/superclaude/cli/issue_watch/predicates.py`: allowed statuses and Implement eligibility.
- `src/superclaude/cli/issue_watch/launch.py`: status-to-stage mapping and claim prompt.
- `src/superclaude/cli/issue_watch/cycle.py`: Implement gating and re-arming.
- `src/superclaude/skills/sc-issue-protocol/refs/claim.md`: implement stage and tasklist locator.
- Quick static pass: Codegraph index_state=fresh, checked_at=2026-12-01T05:16:36Z; degraded: graph:unlisted (MCP lookup tools unavailable; CLI status only). Auggie unavailable; used file reads, search and `git show` for integration. No runtime verification was performed.

## Related Issues/PRs

- #891 — original Implement status and pipeline issue; possible duplicate.
- #944 — implementation merged into integration.
- #946 — re-arm authorization and same-second marker follow-up; its body records remaining documentation and repeated-read follow-ups.
- #943 — open follow-up: claim-status does not check issue state.
- #446 — motivating issue; its actual watcher skip reason remains to be verified.

## Priority

Medium: planned feature verification, with an implementation already merged to integration.

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: integration (verified as the base of #944 and #946).

Commands, in order: `/sc:analyze`, then `/sc:workflow` and `/sc:implement` only if a distinct gap is verified, then `/sc:pr-submit --monitor 3` if a code change is needed.

Steps, in order:

- Step 1: Compare the running watcher and installed claim skill against integration's `predicates.py`, `launch.py`, `cycle.py` and `refs/claim.md`; inspect the audit decision for #446 and identify the branch from which the watcher runs. Assumption: deployment/version evidence is available to the operator; if not, record that it remains unverified.
- Step 2: If the existing implementation meets the request, close as a duplicate; otherwise make only the verified missing change on integration and preserve its approval, source-status and tasklist gates. Assumption: any distinct missing behavior needs a code change rather than a deployment update.

## Test plan

- Tests to add or change: if a gap is found, extend `tests/issue_watch/test_predicates.py`, `tests/issue_watch/test_launch.py` and `tests/issue_watch/test_cycle.py` as applicable; for the separately tracked closed-issue check use `tests/issue_pipeline/test_claim_status.py`. Assumption: existing tests can be extended for the observed gap.
- Regression gate: `uv run pytest`, `make lint`, and `make verify-sync` for any code change.
- How a reviewer verifies: inspect the integration prompt and tasklist locator, run the relevant tests and regression gate for a change, and check the deployed version and #446 audit decision; a pass means an eligible Implement item reaches the implement-stage prompt while invalid source or authorization cases remain refused. Assumption: the reviewer has access to deployment and audit evidence.

<!-- sc:issue:create template=issue-feature-simple -->
