# Round 1 statement: advocate for variant 2 (reviewer 2, opus class, qa lens)

## Position summary

Variant 2 is the better-calibrated card; variant 1 is the better-covered card. Both agree on the one finding I could prove by reading (Task 6 cannot keep the PR 1611 tests "unchanged": the test at tests/issue_watch/test_cycle.py:10659-10669 seeds tombstone 600, runs a complete empty discovery read, and asserts `entries == before`, which compaction breaks). Variant 1 found four more real defects that variant 2 missed (C-002 to C-005), but it graded all of them Blocking. After reading the code, I rate them Medium to High. Variant 2 found a recorded-decision gap (X-002) and a schema-pin gap (C-006) that variant 1 missed. A merged review needs the union, with variant 2's grades.

## Steelman of variant 1

Its strongest form: the source says "do not drop a protected record just to hit a byte target" (source.md:21) and the coordinator "can still find claimed work" (source.md:25, :36). The plan (a) saves rows one task before the reader that turns them back (plan:110, :127), (b) can evict a row in the same call that created it (plan:68, :85), and (c) removes old claimed entries from the coordinator's list on a 30-day proof the source itself calls weaker (source.md:20). Variant 1 reads the plan against the safety property, not against its own tests, and it cites exact lines. Its calibrated score (0.84) beats mine (0.76), and its checks on the migration chain and the daily count are sound.

## Strengths claimed

1. Every variant 2 citation I re-read holds: record.py:906, :916-920, :923-974, :977-991 and cycle.py:2150-2179 match the plan. Variant 2 also confirmed that the other PR 1611 cycle tests stay green, which variant 1 never tested.
2. C-006 holds. test_record.py pins schema 3 at :185, :467, :566, :2464, :2469 and :2499. Task 1 names only :133/:136, :482 and :1823 (plan:35). Task 1's own pytest run would catch them, but the plan hides the work.
3. X-002 holds in substance. source.md:49 quotes "Only `reset_entry` removes `abandoned`/`unknown`". The plan removes tombstones through `compact_store` and eviction (plan:68, :85). Task 11 changes "no other line" (plan:189), so the diagram at issue-watcher.md:486 and the reset row at :125 ("entry not abandoned/unknown") go stale.
4. Variant 2's grades stay inside what the code proves. It graded only the unprovable-as-written acceptance line Blocking.

## Weaknesses identified in variant 1

1. C-002 is real but over-graded. The unsafe state exists only between two tasks of one unmerged plan. `_candidates` reads `self.doc.entries.get(n)` (cycle.py:1348), so a row-only issue looks new; but nothing ships between tasks. The right fix is cheap: Task 7 needs only Task 2 (rehydrate), not Task 6 (plan:127). That is Medium (ordering), not Blocking (Safety).
2. C-003 is real but the plan discloses it. Task 4 calls eviction "the accepted loss of this plan" (plan:85) and Task 12 repeats it. `since` copies `updated_at` (plan:68), so an idle 400-day entry is compacted and evicted in one call only while the file is still over 1 MiB. It needs absence from a complete read. Medium (Decision).
3. C-005 reads plan:54 too widely. A row-only issue has no entry (plan:21 invariant), so `mark_retry_closed` refuses it (record.py:787). But the line tests `_with_entry`'s defensive drop, which a hand-built document with both an unknown entry and a row can satisfy. Medium (acceptance wording), not Blocking.
4. C-009: the rejection is half right. Task 10's test (plan:174) covers an entry with no kept prompt. But plan:178 says unconditionally "listed as a report row". With a kept prompt line and `launch_cwd` None, `_resolve` returns the kept line (discover.py:131-140), and `_classify` gives `governed` or `unadopted` with `ready=False` (discover.py:157-183). The card finding F-08 survives as Medium on the acceptance line.
5. Five Blocking grades of five findings leave no signal. Its R1-F4 asks for a change the plan already puts to the owner (plan:20, :22).

## Concessions

- Variant 2 never ruled on F-03, F-04, F-05, F-08, F-10, F-11, F-14. Its "Depends on chains are correct" (X-001) is wrong in spirit: the chain is acyclic but unsafe in order.
- R2-F2 cites issue-watcher.md:486 and :125 as lines that "state D-14". I grepped docs/designs for "D-14" and found no match, so the label is not there; only the rule is.
- R2-F1 mixes grade and category, as the calibrator said. Variant 2 also never checked whether `validate` accepts a claimed entry with `consumed_at` after `updated_at`.
- Neither card saw that `status` counts states from `entries` only (cycle.py:2548-2549), so compacted claimed entries leave those counts too. I did not grade this.

## Shared assumptions

- A-001: QUALIFY. The plan makes the owner decision itself (plan:20) and calls it conservative; a reviewer must still test whether a 30-day-plus-absence proof is the weaker proof that source.md:20 warns about. F-04 and F-05 depend on that test.
- A-002: ACCEPT. Both cards read code and ran nothing; so did I. The runtime claims in C-002, C-005 and C-009 are code-path reads, and I checked them against the lines cited. F-01 is checkable by reading test_cycle.py:10659-10669.
- A-003: QUALIFY. Launch safety does outrank the rest, but "Blocking (Safety)" needs a path that ships. C-002 does not ship, and C-003 is a disclosed trade-off with a precondition.

## Per-point positions

| Point | Better | Conf. | Evidence |
|---|---|---|---|
| S-001 | V1 on coverage, V2 on grading | 55% | V1 found 4 more defects; its grades exceed the code (see C-002, C-003, C-005) |
| S-002 | Tie | 90% | Each ruled on 8 of 15; the union covers all 15 |
| S-003 | Tie | 95% | Same sections |
| C-001 | Tie | 95% | test_cycle.py:10659-10669 |
| C-002 | V1 | 65% | cycle.py:1348, plan:127; real, grade Medium |
| C-003 | V1 | 70% | plan:68, :85; real, disclosed at plan:85, Medium |
| C-004 | V1 | 65% | source.md:25, plan:22, discover.py:216-228; real, plan flags it for the owner |
| C-005 | V1 | 55% | record.py:787, plan:54; real wording defect, Medium |
| C-006 | V2 | 85% | test_record.py:185, :467, :566, :2464, :2469, :2499 vs plan:35 |
| C-007 | V2 | 60% | Not re-read by me; plan:116 pairs tests, claimed pair may compact nothing |
| C-008 | V2 | 70% | plan:204 cites `./artifacts/` logs no task writes |
| C-009 | V1 on the test, V2 on the finding | 60% | discover.py:131-183 vs plan:174, :178 |
| X-001 | V1 | 65% | V2's "chains correct" misses the order risk; severity Medium |
| X-002 | V2 | 70% | source.md:49, plan:189; label absent from docs (grep) |
| X-003 | V2 | 60% | source.md:20 gives record location to the owner; plan decides silently at plan:20 |
| U-001 | V1 | 55% | Real, Medium |
| U-002 | V1 | 65% | Real, over-graded |
| U-003 | V2 | 50% | Note only; I did not re-read test_dispatch.py |
| U-004 | V2 | 70% | See X-002 |
| U-005 | V2 | 60% | Not re-read by me; Task 1 criteria do rely on it (plan:33) |
