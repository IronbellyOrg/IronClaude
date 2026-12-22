# Refactoring Plan: Merge into Base (Variant A)

<!-- Template: ~/.claude/skills/sc-adversarial-protocol/refs/artifact-templates.md Section 4. Variants are blind (A, B, C); the mapping is in blind-map.json. -->

## Overview
- Base: Variant A (persona architect), selected with the highest combined score (0.9333) and the debate tiebreaker (8 points won to 3); see `base-selection.md`.
- Incorporating strengths from: Variant B (persona refactorer) and Variant C (persona qa), plus the Round 2 consensus and the Round 2.5 invariant probe (`invariant-probe.md`).
- Planned changes: 11
- Risk level: Medium overall. Changes 1, 3 and 5 touch behaviour or the audit surface; the rest are additive wording and tests.
- Convention used below: "A section N" means the section of `blind/variant-A.md`; "B section N" and "C section N" likewise; "R2-A", "R2-B", "R2-C" are the Round 2 rebuttal files; "INV-NNN" is a row of `invariant-probe.md`.
- Goal of the merge: one requirements specification for issue 821 whose removal rule is the Round 2 consensus (launch-free `failed` entries past their backoff and absent from a complete discovery read), with every UNADDRESSED probe finding resolved by a requirement, a test or a documented limit.

## Planned Changes
### Change 1: Narrow the removal set to `failed` only; protect the tombstone (from Variant C, accepted by A and B in Round 2)
- **Source**: C section 2 (every state kept, tombstone blocks a fresh launch); B Round 1 concession 1; R2-A section 3 D1; R2-B section 3 D1.
- **Target**: Base sections 1 (items 1, 2, 7), 2 (clause table row 1, the `abandoned` bullet, the "Open question 2" paragraph), 3 (`trim_eligible`), 6 (REQ-W13-003, 004), 7 (`test_trim_eligible_by_state_and_fields__w13`), 8 (tombstone risk row). Replace.
- **Rationale**: C-007 won by C at 95 percent, X-001 by C at 95 percent, A-003 by C at 85 percent; A and B both conceded. `cycle.py:1643-1644` routes an `abandoned` tombstone to `_reclaim`, a launch block that only a person's `reset` removes (design T-13).
- **Integration point**: clause 1 becomes `state == "failed"`. Every `abandoned` entry stays, the tombstone included. Delete the "owner-visible change: it may launch once on its standing approval" text for the tombstone. The reopen paragraph keeps its statement that an eligible `failed` entry never launched, so a later launch is a first launch, and adds that this is not true of the tombstone, which is protected.
- **Risk**: Medium. The tombstone appears in six places of the base; a missed one leaves a contradiction (the base's CORR-4 defect).

### Change 2: Replace the 24-hour clause with the existing backoff predicate (from the Round 2 consensus; Variant B and C reject 24 hours)
- **Source**: R2-A section 3 D2 and section 5 item 1; R2-B section 3 D2; R2-C section 3 D2; INV-005, INV-011.
- **Target**: Base section 2 (clause table row 5, "now - updated_at >= 24 h"), section 3 (`TRIM_MIN_AGE`, `trim_eligible` signature), section 6 (REQ-W13-003), section 7 (`test_trim_keeps_discovered_and_recent_entries__w13`). Replace.
- **Rationale**: C-002 won by B at 80 percent. An in-backoff `failed` entry is a launch refusal now (`cycle.py:1645-1646`, route `in_backoff`); `record.backoff_elapsed` (`record.py:628-635`) says exactly that, needs no new constant, and the seed brief says the proof is not age. The 24-hour clause existed only to damp flapping discovery.
- **Integration point**: state is checked first, then `record.backoff_elapsed(entry, now)`, because `backoff_elapsed` raises `TransitionError` for any state other than `failed` (`record.py:633-634`) and nothing in `_commit` catches it (INV-005). The boundary test uses one second before and exactly `updated_at + 10 minutes` and controls the clock read taken at commit time (`cycle.py:2154`; INV-011).
- **Risk**: Medium. Reading the state after the predicate would crash every over-limit saving cycle.

### Change 3: One `store_size_limit` warning with a complete audit surface (from Variant B)
- **Source**: B section 4 (one reason, `store_bytes` and `trimmed_entries`, the `warning_line` signature); R2-A section 3 D3; R2-C section 3 D3; INV-018.
- **Target**: Base section 3 call-site code block, section 4, section 6 (REQ-W13-011, 012), section 7 (`test_store_trim_warnings_are_closed_reasons_with_int_fields__w13`). Replace A's `store_trimmed` and `store_over_bound`.
- **Rationale**: C-004 won by B at 85 percent; A moved to it and C accepted it (R2-C). X-004: no `status` key. A-006 won by B at 80 percent: no throttle state, because a throttle would need a stored field (schema change) or an audit read inside the cycle.
- **Integration point**: one `REASON_TABLE` row of kind `warning` (`audit.py:121-126`); the `warning_line` signature gains `store_bytes: int | None` and `trimmed_entries: int | None` (`audit.py:641-656`, which has fixed keyword parameters, so omitting this raises `TypeError` through `cycle.py:1052-1062`); the warning key set (`audit.py:395-408`), `_TYPES` (`412-437`) and `_RULES` as `>= 0`; the pins in `tests/issue_watch/test_audit.py` (`len(REASON_TABLE)` and the exact table, lines 263-298). The warning is appended after `save` returns, when the size before the trim is above the limit, with `store_bytes` the size after the trim and `trimmed_entries` the number removed. A full-cycle test asserts a valid `store_size_limit` line followed by the cycle line in `audit.jsonl`, because a malformed line raises `ValueError` after the save, is not caught by `_commit` (it catches only `OSError`, `cycle.py:2147`), and would lose every audit line of the cycle including `launched: N`.
- **Risk**: Medium. The audit module is a closed table with several pin tests.

### Change 4: API shape and the type of `discovered` (from Variants A and B)
- **Source**: A section 3 (`now` passed in); B section 3 (`serialize_store` name, the tuple without a report type after B's own concession); R2-A section 4 C-003; R2-B section 4 C-003; INV-007, INV-008.
- **Target**: Base section 3 (code block and bullets), section 6 (REQ-W13-001, 005, 006, 007). Restructure.
- **Rationale**: C-003 won by A at 85 percent (unanimous in Round 2). `TrimReport` is dropped (B conceded). `trim_eligible` stays as an internal predicate for the parametrized test, not as a public extension seam (A conceded the seam as a justification).
- **Integration point**: `record.serialize_store(doc) -> bytes` shared with `FileStore.save`; `record.trim_store(doc, discovered, now, limit=STORE_SIZE_LIMIT) -> tuple[StoreDoc, tuple[int, ...], int]` with `discovered: frozenset[int] | None`. The call site converts `self.discovered`, which is a tuple of `DiscoveredIssue` objects (`cycle.py:1002`), with `frozenset(i.number for i in self.discovered)`; passing the objects unconverted would remove entries of issues discovered in the same cycle (INV-008). `None` removes nothing. A successful read with zero results (`discovered == ()`) counts as complete: it sets `self.discovered = ()` (`cycle.py:1332-1333`), so every launch-free past-backoff `failed` entry may go; the spec says so (INV-007).
- **Risk**: Low to Medium. The type error of INV-008 is silent; a full-cycle test pins it (Change 5).

### Change 5: Merge the test plan (from Variants B and C and the invariant probe)
- **Source**: C section 7 (byte-exact thresholds, duplicate timestamps, rollback, retry-history divergence); B section 7 (validate-and-load round trip, paired returning-issue test); R2-C section 3 D5; INV-001, 002, 007, 008, 010, 011, 018, 023.
- **Target**: Base section 7 tables (add rows), section 6 (add requirements). Insert.
- **Rationale**: S-003 won by A at 60 percent with C's tests merged (U-007, U-009). The probe found that the paired test alone passes whether or not the trim is safe.
- **Integration point**: add (a) byte-exact stores at 1,048,575, 1,048,576 and 1,048,577 bytes, each holding at least one otherwise-eligible entry, padded through a valid field (the absolute `launch_cwd` of a protected entry, `record.py:209`) and loaded through `FileStore.load` before the run (INV-010); (b) a full-cycle test where a discovered, past-backoff `failed` entry that was not examined survives (INV-008); (c) a multi-cycle test: attempts 2, trim, the issue returns, one more pre-launch failure, asserting the documented difference (attempts 1, not the tombstone) (INV-001); (d) a clock-rollback test that pins the documented behaviour, not equality (INV-002); (e) an empty-discovery case (INV-007); (f) the paired returning-issue test, narrowed to "same launcher calls in the first returning cycle with a fixed clock" (INV-023); (g) the duplicate `consumed_log` timestamp and day-cap boundary tests; (h) a validate-and-load round trip of the trimmed store (B). Drop C's competing-lock test: the trim runs inside the existing `_commit_store`, and `test_lock_held_is_exit_75_with_zero_calls_and_one_line__fr017_fr020` already covers the lock.
- **Risk**: Low. Additive. The seed helpers must be cited correctly (Change 10).

### Change 6: Failed-write wording and the save order (from Variant C and Round 2)
- **Source**: C section 7 and Factual errors 1; R2-A section 1 item 7; R2-B section 1 item 6.
- **Target**: Base section 3 (the paragraph after the call-site code block) and the failed-write row of section 7. Replace.
- **Rationale**: `FileStore.save` writes a temporary file, syncs it, replaces the target atomically, and only then runs `os.chmod` and the directory sync (`record.py:454-456`; `swarm/atomic.py:22-38`). A failure after the replace leaves the trimmed file on disk with no warning line.
- **Integration point**: the failed-write test patches `write_prepared_bytes` to raise before the replace and asserts the old bytes and no warning. The spec states that a later `chmod` or directory-sync failure can leave a trimmed file with no warning line; it promises no whole-save rollback.
- **Risk**: Low.

### Change 7: Delivery and honesty wording (from Variants B and C)
- **Source**: C section 6 REQ-W13-010 and section 8; B REQ-W13-013 and 014; R2-A section 3 D4; R2-B section 3 D4; R2-C section 3 D4; INV-001, 002, 017, 022.
- **Target**: Base section 1 (item 7), section 6 (REQ-W13-015, add requirements), section 8, section 9. Replace and insert.
- **Rationale**: C-005 and A-004 rest on the fact that real stores hold mostly `claimed` entries, so the criterion passes only on a synthetic mixed store. Probe finding INV-017: a sentence that names only `claimed` as unbounded overstates what is built, because `launched`, `unknown` and every `abandoned` entry, the tombstone included, are also never removed.
- **Integration point**: a MUST requirement that the pull request body names issue 821 with `Refs`, not `Fixes`, and carries one sentence: "This change removes only launch-free `failed` entries that are past their backoff and absent from a complete discovery read. It does not bound a store made of `claimed`, `launched`, `unknown` or `abandoned` entries (the `attempts_exhausted` tombstone included), which keeps growing and is reported by the `store_size_limit` warning. The 1 MiB acceptance test passes on a synthetic mixed store, not on any real store." It also names three owner-visible limits: removing a `failed` entry restarts its attempt count, which can postpone a later `attempts_exhausted` block (INV-001); safety holds at the moment of deletion and assumes the clock does not go backwards (INV-002); the audit log carries only the count of removed entries, not their issue numbers (INV-022). Design file: add transition row T-16 to section 7.4 (the transitions table, not section 7.5) and change FU-11 (`docs/designs/issue-watcher.md:905`) to "partly built by issue 821: launch-free `failed` entries trimmed above 1 MiB; every other state unbounded pending a durable completion record, which needs an owner decision". A follow-up issue is named in the text but not filed.
- **Risk**: Low.

### Change 8: Add the "why `claimed` entries are never trimmed" analysis (from Variant B, unique contribution U-004)
- **Source**: B section 2 ("Why claimed is never dropped", options a to d) and B Corrections; C section 5 (completion evidence); U-004, U-005.
- **Target**: Base section 2, new subsection after the state-by-state list; Base "Corrections to the seed brief". Insert and merge.
- **Rationale**: it is the only source-grounded argument for why no completion proof exists on disk: `approval_record.py:44-45` holds only approval states (`recorded`, `instructed`, `acked`, `revoked`) and adoption states (`reserved`, `started`, `uncertain`); `complete.py` never opens `dispatch.json`; a "not discovered for N cycles" proof needs a counter (a new field, a schema bump); `considered` is pruned to discovered issues and holds no absence history.
- **Integration point**: the four options, each with its source reason. Merge the correction lists: `audit.py` is also touched; discovery fails closed at 100 results and `self.discovered` stays `None` on failure; `unknown` entries are replayed without a discovery filter (`cycle.py:1997-2001`); not every claimed entry is read each cycle (the candidate cap applies, `predicates.py:610-616`); the seed's "closed entry never read" holds only for `_examine`; the tombstone is a launch block; the approval-row states are not completion states.
- **Risk**: Low. Additive.

### Change 9: Risk table with probability and impact (RISK-1 gap in all three variants)
- **Source**: A section 8 (Guard column); C section 8; INV-001, 002, 008, 018, 022; the qualitative evidence for RISK-1 (no variant states a probability).
- **Target**: Base section 8. Restructure.
- **Rationale**: both passes scored RISK-1 NOT MET for every variant because no row carries a probability.
- **Integration point**: columns Risk, Probability (Low, Medium, High with a one-line basis), Impact (duplicate launch, hidden claimed work, lowered day cap, other), Guard and test. Rows: a `launches == 0` entry whose spawn had started; a protected state let through; a `failed` entry removed inside its backoff; the attempt-count restart (INV-001); a clock moving backwards (INV-002); the `discovered` type error (INV-008); a malformed `store_size_limit` warning crashing the cycle (INV-018); audit volume from one warning per saving cycle (A-006); an empty or failed discovery read; trim outside the lock or in a dry run; a stored-field or `status` creep.
- **Risk**: Low.

### Change 10: Correct the base's citations and facts
- **Source**: both qualitative passes (A CORR-1); R1 and R2 factual-error lists; INV-025; B Round 2 section 1 item 7.
- **Target**: Base sections 2, 3, 5, 7. Replace.
- **Rationale**: both passes scored A's CORR-1 NOT MET for the wrong test-helper citation.
- **Integration point**: test helpers are `entry_raw` at `tests/issue_watch/test_record.py:88`, `doc_of` at `:1017`, `doc_in` at `:1030` and `tmp_state` at `tests/issue_watch/conftest.py:250` (not `test_record.py:2651-2663`, which holds `claimed_doc` and a re-arm test); the stop on a truncated read is `cycle.py:1331`, with `self.discovered` assigned at `1333`; `mark_pending` writes are `record.py:662-675`; the design row cited for "a past-backoff `failed` entry is treated like no entry" (design:545) is a crash-point table row, so the equivalence is cited to `cycle.py:1645` and limited to the moment of the decision (INV-025).
- **Risk**: Low.

### Change 11: Re-estimate the effort
- **Source**: A section 10 (10.25 h); R2-B (about 10 h); C section 10 (9 h, observation only).
- **Target**: Base section 10. Replace.
- **Rationale**: C-008 won by A at 65 percent. The merge adds the audit surface, the `warning_line` signature, the multi-cycle and full-cycle tests and the byte-exact stores; it removes the `TrimReport`, the 24-hour boundary tests and the second warning.
- **Integration point**: about 11.75 hours: `record.py` 1.5; `cycle.py` 0.5; `audit.py` including `warning_line` 1.0; `test_record.py` 3.0; `test_cycle.py` 3.5; `test_audit.py` and `test_discover.py` 0.75; design rows 0.5; lint and full test run 1.0. The claim summary's 5-hour estimate covered the unsplit trim; the 11.75 hours is the merged scope. Complexity stays within the watcher: no schema migration and no other subsystem, so the claim rubric's complex classification does not apply.
- **Risk**: Low.

## Changes NOT Being Made (with rationale)
| Diff Point | Non-Base Approach | Rationale for Keeping Base (or the converged position) |
|------------|-------------------|--------------------------------------------------------|
| C-001, C-006, X-002 | C: remove nothing; keep every entry unless a narrower guarantee is explicitly accepted. | The narrower guarantee is accepted and documented (no block at the moment of deletion, clock not moving backwards, attempt count restarts). A and B won C-001, C-006 and X-002 at 65 to 70 percent; C's remaining objection becomes the three owner-visible limits of Change 7. A launch-free `failed` entry past its backoff has no refusal at deletion time (`cycle.py:1645` falls through to every launch check). |
| C-003 | B: a `TrimReport` type with sizes before and after, dropped numbers and an over-limit flag. | A tuple `(doc, removed, size)` carries the same facts; B conceded it (R2-B section 1 item 4). |
| C-004, X-004 | C: a read-only `store_size` status object and no audit reason. | It widens the `status` contract, costs a full serialization on every read-only poll and leaves no history; C accepted one audit warning (R2-C section 3 D3). |
| C-002 | A (base): a 24-hour age clause. | Replaced by `record.backoff_elapsed`, an existing predicate with no new constant (Change 2); A dropped the clause itself in R2-A. |
| C-007, X-001 | B and A (base): drop the `attempts_exhausted` tombstone. | A tombstone is a launch block that only a person's `reset` removes; A and B both conceded (Change 1). |
| C-004 | A (base): two warnings, `store_trimmed` and `store_over_bound`. | One `store_size_limit` line carries both facts (Change 3). |
| C-003 | A (base): `trim_eligible` as the single seam for a later completion proof. | Kept only as an internal predicate; the seam is speculative until the owner decides on a completion record (R2-A section 1 item 3). |
| S-003 | C: no test for a size reduction; a "release blocker" gate for the shrink criterion. | The shrink test is kept on a synthetic mixed store; C's honesty point becomes a requirement and the PR sentence (Change 7), not a blocker. |
| C-005 | C: lock-held test. | The trim runs inside the existing locked commit, already covered by the existing lock test; C dropped it. |
| (none) | Compaction into a smaller entry shape; trimming `claimed`, `launched`, `unknown` or any `abandoned` entry; a stored throttle for the warning; per-issue audit lines. | Each needs a schema bump or a new stored field or an owner decision (seed-brief constraints; U-004; R2-A section 3 D3). Named as follow-ups, not built. |

## Risk Summary
| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Medium | A missed tombstone mention leaves the merged spec contradicting itself (the base's CORR-4 defect). | Re-run the contradiction re-scan; revert to base sections 1, 2, 6 and 8 text for the touched clauses. |
| 2 | Medium | Calling `backoff_elapsed` before the state check would crash every over-limit saving cycle. | Restore the state-first wording; the boundary test pins it. |
| 3 | Medium | A malformed or unregistered warning raises after the save and loses every audit line of the cycle. | Keep the full-cycle warning test; the table pins fail loudly. |
| 4 | Low to Medium | Passing issue objects instead of numbers removes entries of discovered issues. | The full-cycle survival test pins the type. |
| 5 | Low | Additive; a wrong helper citation costs implementer time only. | Remove the added rows. |
| 6 | Low | Wording only. | Revert to the base paragraph. |
| 7 | Low | Wording and delivery text; the real risk is an over-claim in the pull request. | Remove the added requirements. |
| 8 | Low | Additive section. | Remove the inserted subsection. |
| 9 | Low | A table restructure; a missing row hides a risk. | Restore the base table and add the probability column back. |
| 10 | Low | Citation fixes. | Revert the citations. |
| 11 | Low | Estimate only. | Revert section 10. |

## Probability and Impact (merge-level risks)

| Risk | Probability | Impact |
|------|-------------|--------|
| The merged spec keeps a leftover tombstone mention | Medium: six places mention it | A requirement contradicts the eligibility rule |
| The warning table pins are missed | Medium: two test files pin the table | Test failure, then a crashed cycle if the pin is silenced |
| An implementer reads `claimed` as bounded | Low: the delivery sentence names every unbounded class | A false completion claim |

## Merge Validation Checklist (for the merge-executor)

1. The merged document contains no `attempts_exhausted` row in any "may be removed" list.
2. Every mention of a 24-hour age clause or `TRIM_MIN_AGE` is gone.
3. Exactly one warning reason, `store_size_limit`, appears.
4. Every `REQ-W13-NNN` referenced in section 7 exists in section 6, and the ids are contiguous.
5. No model name or vendor name appears anywhere in the merged output.

## Review Status
- [x] Auto-approved (default)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-22T07:20:51Z
