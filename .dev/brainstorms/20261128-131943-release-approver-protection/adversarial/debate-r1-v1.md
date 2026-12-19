# Debate Round 1: Variant 1 (architect)

## Position summary
V1 gives one decision per seam: an approval-row check in a single new function, and one approver policy with the assignee clause deleted. It touches no guard script and no stored format, so rollback is a revert. The approver deletion is the only option that needs no new data source (see C-003).

## Steelman
**V2 (refactorer).** Strongest form: deleting the assignee path removes the route every current issue uses, while an event-time check keeps assignees working and still closes the late-assignment hole. V2 also says honestly that (b) raises a bypass from forging one file to forging two (adoption row, then approval row), and it adds a decision record and the owner question about tracking (c). It is right that approvers-file-only is a behaviour change.

**V3 (QA).** Strongest form: a check that lives in `release()` covers direct imports as well as the CLI. Holding `FileStore.lock()` across the row check and the `.ok` create stops a cooperating revoke from slipping in between. The check should run even when `.ok` exists. V3 states that revoking after release does not retract the release, and it tests the guard chain end to end (no row blocks, row releases). V3 has the most disciplined test plan.

## Strengths claimed
1. No data-source change. `_is_allowed_actor` (`stage_predicates.py:130-138`) is the single policy both channels call (`:180`, `:208-209`). Deleting one clause closes both channels. Evidence: V2 and V3 both confirm the shared call.
2. Verified fail-closed input. The approvers file must exist (`cli.py:274`, `cycle.validate_approvers`; `issue-watcher.md:142`). Ids are numeric and immutable.
3. No guard edit (FR-7). The guard comment at `launch-level-guard.sh:451-454` already says "Best effort, not a control", so no pattern, no dual-copy edit and no extra review is needed.
4. Extension seams (U-001). `release_with_approval` and `_is_allowed_actor` are the only places a later session-to-issue binding or timeline rule would go. The docs-marker test pins the seatbelt wording and the approver result.
5. Pre-deploy migration check (FR-9) via `stage-status`, plus an explicit six-item does-not-stop list including that a session is not bound to an issue.

## Weaknesses identified in others
1. V2 FR-5 needs assignment history, but `EVENTS_JQ` (`issue_watch/github.py:57-60`) drops the assignee. V2 therefore needs a widened projection in a second module, extra pages against the call budget, and a new closed reason. V2 itself marks this UNVERIFIED.
2. V2's legacy fallback to current-assignee membership re-admits the original defect. Under the same login the host login is usually an assignee.
3. V2 edits the guard (comment-only), but that still triggers the dual-copy byte-identity and independent-review requirements. It adds no protection.
4. V3's lock plan leans on approvals-store locking whose helpers `_Guard`/`_locked` are private (`approval_record.py:101-123`) while `record_show` is lock-free, so the spec does not say how a release-side check would take the lock without new public API.
5. V3's test plan is large (five groups, symlink, lock, canary). It risks scope growth for a seatbelt the docs say is not a control.

## Concessions
- V1 leaves a check/create gap: `record_show` is lock-free, so a concurrent revoke can interleave. V3 is right to close it.
- V1 does not check an existing `.ok` against a revoked row (C-006). V3 is right.
- V1's fixture audit (`test_stage_predicates.py` lines 108, 203, 353, 461-473, 517) is untraced. I wrote "I did not trace which depend on it".
- The empty-evidence clause (FR-2) is speculative and may be dropped.
- Approvers-file-only is a real behaviour change. The owner may prefer the documented-only rule.
- V1 keeps an unchecked `release()` importable. A direct import bypasses the check, as does anything else a same-user worker can do.

## Shared-assumption responses
- **A-002: QUALIFY.** A row means the coordinator recorded an approval after its own check. The store does not re-verify GitHub, and a same-user worker could forge a row. V1 says so (limit 2).
- **A-003: ACCEPT.** `release._real_dir` (`release.py:34`) requires the store owner to equal the caller, so the coordinator must run the verb. V1 states this under (c); the spec text should state it for (b) too.
- **A-004: QUALIFY.** The key includes plan_hash, so a row for another hash refuses. The caller still supplies issue and hash, so a row for a different issue can satisfy the check. This is V1 limit 6. A stale-but-active hash is not covered and should be listed.
- **A-005: QUALIFY.** The file must exist (`cli.py:274`) but its contents on the live host are UNVERIFIED. FR-9 is the check. Without it the rule can stall approvals.

## Per-point verdicts
- **C-002:** V1's seam plus V3's lock inside it. A named function keeps the primitive testable; the lock is V3's, not V1's.
- **C-003:** V1 (with V3 agreeing). Approvers-file-only needs no new input, while V2 needs the assignee field that `EVENTS_JQ` drops.
- **C-004:** V3. `record_show` is lock-free, so only holding `FileStore.lock()` closes the interleave.
- **C-005:** V1 and V3 (no guard edit). A comment-only change still forces two byte-identical copies and review for no behaviour change.
- **C-006:** V3. A revoked row must refuse even when `.ok` exists, and the file must not be deleted.
- **C-010:** Combination. V3's guard end-to-end chain plus V1's docs-marker test; V2's history cases are not needed.
- **C-012:** Combination. V1's `stage-status` pre-check plus V3's revoke-before-resuming step.
- **X-001:** V1. `cli.py:274` requires the file; V2's "nobody has populated" claim has no cited evidence.
- **X-002:** V1. The `EVENTS_JQ` projection drops the assignee, so V2's history read needs new code.
- **X-003:** V1 and V3. Any assignee clause leaves a value that anyone with triage rights can change, and the fallback re-admits the defect.
