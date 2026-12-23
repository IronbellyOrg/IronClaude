# Round 2 rebuttal: advocate for variant 1 (reviewer 1, analyzer lens)

## Answers to the criticisms of variant 1

Grading rule used throughout: Blocking only if correcting the text changes a named decision, required behaviour, acceptance check or number the plan rests on, a required deliverable is absent, or following the plan loses data or breaks a safety boundary.

**1. R1-F2 (Task 6 before Task 7), over-graded: conceded.** The other advocate is right that nothing ships between tasks of one plan. The unsafe reading is real: `_candidates` builds `_Cand(n, ..., self.doc.entries.get(n))` (cycle.py:1348), and Task 7 depends on Task 6 (plan line 127) though it needs only Task 2's `rehydrate`. But the final gate runs after Task 12, no named decision or number changes when the order is swapped, and no shipped state breaks a boundary. New grade: **Medium**. Variant 2's "Depends on chains are correct" is still wrong in spirit: the chain is acyclic, not safe.

**2. R1-F3 (eviction clock), over-graded: conceded.** Task 4 itself calls the loss "the accepted loss of this plan" (plan Task 4 text), and eviction runs only while the file is still over the limit after compaction. The clock, `since=entry.updated_at`, is a chosen default the plan tells the owner to review (Constraints, "Chosen defaults"). It is a real defect: an entry idle for 400 days is compacted and evicted in one call, so it never gets its year as a row. Fixing it (`since = now` at compaction) changes one named number, but the plan discloses the trade-off and no safety boundary is crossed silently. New grade: **Medium (Decision)**.

**3. R1-F4 (claimed entries leave the coordinator's list): I keep Blocking (Missing), with lower confidence.** The other advocate says the plan already puts this to the owner. It does, but source.md:25 ("the coordinator can still find claimed work") and :36 ("Must keep finding unfinished work") are requirements, not owner options, and the plan's Constraints line says it removes the entry from `discover.py:216-228`. A disclosed breach of a stated requirement is still a breach. Correcting it changes a named decision (compact claimed entries at all, and "discover.py is not changed"). New evidence: `status` counts states from `doc.entries` only (cycle.py:2548-2549), so a compacted claim also disappears from `status`. The other advocate saw this and did not grade it. If the judge treats "owner-reviewable" as satisfying the requirement, the fallback grade is Medium.

**4. R1-F5 (Task 2 names `mark_retry_closed` on a row-only issue): conceded to Medium.** `mark_retry_closed` needs an entry in state `unknown` (record.py:787), and the plan's invariant (one issue is in at most one map) means a row-only issue has no entry, so that verb is refused. But the named tests use `mark_claimed`, and the acceptance line (plan Task 2) can be met for the verbs that accept a missing entry. This is wrong wording in one clause, not an impossible check as in F-01. New grade: **Medium**.

**5. R1-F1 (PR 1611 tests unchanged): both cards agree.** I re-read test_cycle.py:10659-10669 and it still holds. Blocking (Decision).

**6. Card F-08 rejection: conceded.** `_resolve` returns a kept prompt line when `launch_prompt` is None (discover.py:131-140), so a rehydrated claim with a kept line is not a "report row". Card F-08 stands as Medium. I was wrong to reject it.

**7. "Five Blocking grades give no signal":** fair for F-2, F-3 and F-5 after the regrades above. Two Blocking grades remain, F-1 and F-4.

## Updated assessment of variant 2

Variant 2 improved in the defence. Its schema-pin point holds: I re-read test_record.py and `"schema_version": 3` is pinned at :136, :185, :467 and :566, while Task 1 names only :133/:136, :482 and :1823. Task 1's own pytest line would catch the rest, so it is Medium (hidden work), not Blocking. R2-F2 is sound in substance (source.md:49 states the rule, Task 11 leaves the lines that carry it) but the label "D-14" is not in `docs/`, so Medium at most. R2-F1 mixes grade and category. Variant 2 still missed four real defects, and its "chains are correct" is a false reassurance. I still rate variant 1 the better card on coverage and variant 2 the better card on grading discipline.

## Final per-point positions

| Point | Better | Confidence |
|---|---|---|
| S-001 | V1 (coverage); grades now 2 Blocking, 3 Medium | 60% |
| S-002 | V2 | 55% |
| S-003 | Neither | 50% |
| C-001 | Both | 95% |
| C-002 | V1 (finding real, grade Medium) | 80% |
| C-003 | V1 (finding real, grade Medium) | 65% |
| C-004 | V1 (Blocking, fallback Medium) | 60% |
| C-005 | V1 (grade Medium) | 60% |
| C-006 | V2 (Medium) | 75% |
| C-007 | V2 | 55% |
| C-008 | V2 | 70% |
| C-009 | V2 (finding stands as Medium) | 70% |
| X-001 | V1 | 75% |
| X-002 | V2 (Medium) | 60% |
| X-003 | V2 | 65% |
| U-001 | V1 (Medium) | 60% |
| U-002 | V1 | 70% |
| U-003 | V2 (Note) | 75% |
| U-004 | V2 | 55% |
| U-005 | V2 | 65% |

No tests were run. Every claim above is a code read.
