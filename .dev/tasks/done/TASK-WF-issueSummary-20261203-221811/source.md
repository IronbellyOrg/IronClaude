# Summary: #788 [FEATURE] Coordinator C7: Worker start: Task, worker-start, issue link, Dispatch id, worktree check, unknown-outcome handling

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/788
- Type: feature
- Complexity: simple (rubric: `refs/claim.md`)
- Effort estimate: 3 hours
- spec-route: design — simple, with a stated acceptance criterion (the test shows no second start and recovery through the adoption row and the by-dispatch pointer)

## What the issue asks for

Since the owner's 2026-12-03 ruling the issue is one fault test of the start path that PR 968 already built. The test drives the handoff and adoption helpers through a lost `worker-start` reply (the adoption row is marked `uncertain`) and then a second coordinator wake. It must show that no second start happens for the issue and that recovery finds the Dispatch through the adoption row and the `by-dispatch/<dispatch_id>` pointer. No new code is added unless the test finds a gap, and no second per-issue store may be added (the adoption row is the one record).

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| src/superclaude/cli/issue_pipeline/approval_record.py | Adoption row: `adopt_create`, `adopt_mark`, states reserved / started / uncertain, `uncertain-launch` and `already-started` refusals |
| src/superclaude/cli/issue_pipeline/handoff.py | Handoff record, start intent and the `by-dispatch/<dispatch_id>` pointer (around lines 523-549) |
| src/superclaude/core/WORKER-CONTRACT.md:429-435 | Duties H4 to H10: the steps the test walks (H6 adopt-create, H8 lost reply, H9 read back, never retry uncertain) |
| tests/issue_pipeline/test_approval_record.py | Existing adoption-row tests (line 148); the new fault test sits beside them or in a new file under tests/issue_pipeline/ |
| .dev/issuecleanup/c-items-review-20261203/788.md | The 2026-12-03 review that shrank the issue (Coordinator checkout only) |

## Analysis

None: the accuracy check found the issue current, so no analysis ran.
