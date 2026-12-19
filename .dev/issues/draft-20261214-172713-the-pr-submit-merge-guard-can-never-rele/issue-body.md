## Bug Summary

The pull request merge guard cannot release automatically on this fork when Codex is configured because its security review evidence remains unobservable.

## Environment (OS, version)

- OS: Not known yet.
- Version: VERIFIED: `origin/integration` at `9c2a1dd084782357646e6eaef0e670ba258bc324`, read 2026-12-14.

## Current Behavior

The description reports that pull requests 1352, 1354, 1356 and 1358 were held as drafts on 2026-12-14 and needed a person to mark them ready. VERIFIED: the protocol supplies `unobservable` until the evidence is defined, and the decision core holds that value (`src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md:204`, `src/superclaude/pr_submit/merge_guard.py:647`).

## Expected Behavior

Recognize an answered Codex security review from its receipt and completed marker for the pull request's current head commit, allowing release when all other checks pass. Keep holding if the receipt is missing or refers to another commit.

## Acceptance Criteria

- [ ] A valid receipt and completed marker for the current head let the guard release when its other conditions pass.
- [ ] A missing receipt or one for a different commit keeps the pull request held.
- [ ] Existing unknown, pending and other safety checks still hold the pull request when appropriate.

## Steps to Reproduce

1. Configure Codex and run a guarded pull request through `/sc:pr-submit --monitor 3` until the final decision after a security review has answered.
2. Observe the pull request remain a draft with security review evidence unobservable, even when the review receipt identifies the current commit.

Re-check: Not known yet. No live pull request was changed during this pass.

## Impact Assessment (Severity, Blast Radius)

- Severity: medium. INFERRED: guarded releases are blocked, but the description reports a manual ready action as a workaround.
- Blast Radius: INFERRED: guarded pull requests on this fork when Codex is configured; other repositories depend on their configuration.

## Error Messages

```text
Not known yet
```

## Codebase Context (from `/sc:analyze`)

- VERIFIED: `src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md:204` defines the allowed security review evidence values and uses unobservable until a value is defined.
- VERIFIED: `src/superclaude/pr_submit/merge_guard.py:633` rejects unknown security evidence, and `:647` holds pending or unobservable evidence.
- VERIFIED: `tests/pr_submit/test_merge_guard.py:1347` tests holds for pending and unobservable; `tests/pr_submit/test_merge_guard_protocol.py:1208` pins the current protocol wording.
- VERIFIED: `.dev/issues/1047/probe-results.md`, section D7, records a receipt naming the reviewed commit and a completed marker carrying the full head SHA. The probe also found that a normal code review can start a security review automatically.
- Codegraph: index_state=fresh, checked_at=2026-12-14T17:30:15Z; degraded: graph:unlisted. The graph has no available lookup tools here; the pass used Git searches and reads of `origin/integration` instead. Augment search was unavailable.

## Root Cause (from /sc:analyze)

VERIFIED: the protocol leaves Codex security evidence unobservable (`src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md:204`), and the final decision explicitly holds that value (`src/superclaude/pr_submit/merge_guard.py:647`).

## Related Issues

Overlaps #1047 (CLOSED): that issue covers the guard's final release after every started review, including Codex security review, has answered; this issue supplies the missing current-head receipt signal.

## Priority

High: a documented release gate fails, blocking automatic readiness while Codex is configured.

## Fix approach

Status: proposed at filing; not an approved plan.

Repo: IronbellyOrg/IronClaude. Base branch: integration.

Allowed files: `src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md`, `src/superclaude/pr_submit/merge_guard.py`, `tests/pr_submit/test_merge_guard.py`, `tests/pr_submit/test_merge_guard_protocol.py`; estimated maximum 200 changed lines. Assumption: these files suffice to read and classify the evidence while preserving the decision core's separation from network access. Stop and ask first if a change would leave the allowed files, needs a GitHub write, or breaks a test that pins existing wording.

Commands, in order: `/sc:workflow "<this issue>" --depth standard --handoff none`, then `/sc:implement <plan path printed by the planning step>`, then `/sc:pr-submit --monitor 3`.

Steps, in order:

1. Add a failing current-head receipt and completed-marker test, plus missing and mismatched receipt cases, in `tests/pr_submit/test_merge_guard.py` and `tests/pr_submit/test_merge_guard_protocol.py`.
2. Update `src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md` and, if needed, the pure decision logic in `src/superclaude/pr_submit/merge_guard.py` to classify the evidence without weakening other holds. Verify receipt provenance and head matching before treating it as answered.
3. Run the regression gates and review the allowed-file diff before submitting.

Drawback: receipt format or vendor behavior may change, requiring the guard to keep holding until the evidence is understood.

Rollback: revert the change, restoring the existing unobservable hold.

## Test plan

- Tests to add or change: first add an automated current-head receipt plus completed-marker case that expects release and fails on the current unobservable path. Add missing receipt, wrong head, incomplete marker and other-checks-still-block cases. Update the pinned protocol wording test in `tests/pr_submit/test_merge_guard_protocol.py` and exercise the decision in `tests/pr_submit/test_merge_guard.py`. Assumption: a deterministic fixture can represent both receipt and marker without live GitHub access.
- Regression gate: `uv run pytest`, `make lint`, `make verify-sync`.
- How a reviewer verifies:
  - [ ] Run `uv run pytest tests/pr_submit/test_merge_guard.py tests/pr_submit/test_merge_guard_protocol.py -v`; the new matching-head case releases and missing or mismatched evidence holds.
  - [ ] Run `uv run pytest`, `make lint`, and `make verify-sync`; each passes. Run `git diff --cached --name-only` and confirm it lists only the allowed files.

<!-- sc:issue:create template=issue-bug-simple -->
