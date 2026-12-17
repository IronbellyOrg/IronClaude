# Round 2 rebuttal: Variant 3 (qa)

Provenance: the advocate (agent `adv-r2-v3`, haiku) returned this text in its reply; the orchestrator wrote it to disk unchanged. This reply was complete (not truncated).

## 1. Release check

**ACCEPT:** Put the check inside `release()` itself, with required keyword-only `approvals_dir`, `issue`, and `plan_hash`; fix the stage to `plan`. No unchecked sibling function. Validate approval before handling an existing release file.

## 2. Lock and revocation

**ACCEPT no lock, but reject the argument that revocation after release automatically makes the race irrelevant.** These are different cases:

- Check active approval, finish revocation, create release: approval is revoked when the file is created.
- Create release, then revoke: an existing release is intentionally not retracted.

My original requirement distinguished them. Without a lock, the first case remains possible. However, it is **not a defect under an explicitly narrower contract**: authorization is sampled when the validated row is read; a revocation overlapping that release operation can lose. A completed revocation before a subsequent release attempt must still refuse.

The lock is feasible, not blocked by private helpers. The public nonblocking lock is implemented in `src/superclaude/cli/issue_watch/record.py:380-419`; directory checks and error mapping live in private helpers in `src/superclaude/cli/issue_pipeline/approval_record.py:101-123`. Removing it avoids those integration and contention paths. I withdraw the lock requirement **with the sampling contract stated**, not with a claim that the race disappears.

## 3. Tests, approvers and guard

**ACCEPT all three proposals:**

- Four test groups are sufficient. Keep refusal assertions that no new release file appears and approval rows remain unchanged; these are assertions within the matrix, not extra groups. Preserve existing storage-safety tests and update their fixtures.
- Approvers-file-only ships now. Event-time assignment remains a recorded follow-up, not an implementation requirement or an automatically filed issue.
- No guard edit. Documentation and the marker test carry the truthful limitation.

## 4. Final missing verdicts

- **Guard edit (C-005): V1/V3.** No edit; changing comments adds no protection.
- **Existing release with revoked approval (C-006): V3.** Refuse the repeat request and retain the existing file.
- **Test coverage (C-010): Combination.** Four agreed groups, retaining refusal-side-effect assertions and fixture updates.
- **Deployment migration (C-012): Combination.** Verify configured IDs before rollout; inspect and revoke inappropriate old rows for unreleased workers before dispatch resumes.
- **Approvers-file readiness (X-001): QUALIFY V1.** Required configuration is verified; correct live membership is not.
- **Assignment-history availability (X-002): V1.** The current events projection drops the assignee; reconstruction requires widening it.
- **Legacy assignment fallback (X-003): V1/V3.** Current-assignee fallback reintroduces the shortcut.
- **Human authorship from a row (A-002): REJECT.** The row records a coordinator assertion, not independently verified human authorship.
- **Coordinator-only execution (A-003): QUALIFY.** Store ownership identifies an OS user, not coordinator versus worker sharing that user.
- **Current issue/hash binding (A-004): QUALIFY.** The supplied key is checked; freshness and session binding are not established.
- **Owner already configured (A-005): REJECT as fact.** Live membership remains unverified; establish it before rollout.

**Recommendation:** Adopt the consensus with explicit authorization-at-read wording.
