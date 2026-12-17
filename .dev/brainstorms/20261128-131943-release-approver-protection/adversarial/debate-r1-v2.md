# Debate Round 1: Variant 2 (refactorer)

## Position summary
Release: change `release()` itself to require an approval row (b+d), no new function, no guard pattern change. Approvers: V2's event-time rule is the right behaviour but the wrong size; I concede that approvers-file-only (V1/V3) is the lower-risk path now that the events projection drops the assignee.

## Steelman
**V1 (architect).** Strongest case: approvers-file-only is a deletion in one function (`stage_predicates.py:130-138`) that both channels share, it needs no GitHub call, the file is already mandatory (`cli.py:274`), and its ids are immutable. A separate `release_with_approval` keeps the low-level primitive testable and gives a seam for a later session-to-issue binding. It also pins the docs claim with a marker test. All correct.

**V3 (QA).** Strongest case: a check followed by `os.open` is a race unless both sit under one lock, and a repeat `release` with a revoked row must not quietly return `already-released`. V3 also adds an end-to-end guard chain (no row blocks, row releases) that tests the property, not just the units. All real gaps in my spec.

## Strengths claimed
1. Minimal release diff: `release.release` (`release.py:38-66`) gains one `record_show` call (`approval_record.py:374`), reused as is; no schema change, about 15 lines.
2. One entry point: changing `release()` itself means no unchecked sibling is left for a caller to pick (V3 agrees; V1 keeps `release()` callable unchecked).
3. Honest limits: FR-4a and section 8 state that the session is not bound to the issue and that the same OS user can forge rows. This matches the guard's own comment ("Best effort, not a control", `launch-level-guard.sh:451-454`).
4. Reversibility: each FR group is a separate commit; no stored data changes.
5. Decision record in `.dev/issues/698/` and an owner question on tracking (c) as its own issue.

## Weaknesses identified in others
1. V1 `release_with_approval` leaves `release()` as an unchecked public primitive, so a direct import still bypasses the new check; this is one more surface to maintain for a seam nobody asked for.
2. V1 FR-2 empty-evidence clause is a guess ("confirm during implementation"); an unverified refusal rule can refuse valid rows.
3. V1 FR-9 and V3's rollout notes depend on the approvers file holding the right ids, which neither verified.
4. V3 builds on `FileStore.lock()`, but the orchestrator verified `_Guard`/`_locked` are private (`approval_record.py:101-108`). Reusing them means exposing or duplicating them: larger than the "no refactor" claim.
5. V3 specifies 5 test groups including lock-contention exit 75; this is heavy for a seatbelt that, by its own limits section, a same-user process can bypass anyway.

## Concessions
- My FR-5 depends on assignment events. I checked `EVENTS_JQ` in `issue_watch/github.py:57`; the projection does not keep the assignee, so V2 needs a widened projection in a second module, a new parser field, a call-budget check and tests. My own spec marked this UNVERIFIED and sized it at "about 25 lines"; that estimate is too low.
- The legacy fallback (current-assignee membership when no events) can re-admit the shortcut under a same-login setup (X-003). I understated this.
- I did not verify that the approvers file holds the owner's id. "Nobody has populated it" was unevidenced.
- No lock across check and create (V3's point), and no handling of an existing `.ok` with a revoked row.

## Shared-assumption responses
- **A-002:** QUALIFY. A row proves the coordinator ran `record_create` after its own check; it is only as strong as that check and the approver rule, which is why the approver fix and (b) must ship together.
- **A-003:** ACCEPT. `release._real_dir` requires store owner equal to caller, so only the coordinator's user can run it; the spec should say so.
- **A-004:** QUALIFY. The helper only checks the key it is given, so a stale or wrong-issue hash that has a row still passes; docs must state this, and a binding is out of scope.
- **A-005:** QUALIFY. The id is only checkable on the live host; add a pre-deploy `stage-status` check (V1 FR-9) and treat it as an unverified precondition, not a fact.

## Per-point verdicts
- **C-002:** V2/V3 (change `release()` itself); one entry point avoids an unchecked sibling.
- **C-003:** V1/V3 approvers-file-only; `github.py:57` drops the assignee, so V2's rule needs a second module widened.
- **C-004:** V3, but only if the lock is reachable from `release.py` without refactor; otherwise record as a limit (`approval_record.py:101-108` is private).
- **C-005:** V1/V3 (no guard edit); the comment already says "Best effort" and docs carry the new facts, so a dual-copy edit adds review cost for little.
- **C-006:** V3; refusing on a revoked row even when `.ok` exists is the safer reading and costs a few lines.
- **C-010:** Combination: V2's release tests, V1's docs-marker test, V3's guard end-to-end chain.
- **C-012:** V3 plus V1 FR-9: pre-deploy id check and review of old rows for unreleased workers.
- **X-001:** V1; `cli.py:274` requires the file, though its contents stay UNVERIFIED.
- **X-002:** V1; confirmed `EVENTS_JQ` omits the assignee, V2's FR-5 needs widening.
- **X-003:** V1/V3; the fallback re-admits the mutable-assignee shortcut under one login.
