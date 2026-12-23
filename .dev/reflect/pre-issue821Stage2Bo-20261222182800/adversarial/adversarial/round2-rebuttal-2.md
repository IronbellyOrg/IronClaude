# Round 2 rebuttal: advocate for variant 2 (reviewer 2, opus class, qa lens)

Grade rule used: Blocking only if correcting the text changes a named decision, required behaviour, acceptance check or number the plan rests on, a required deliverable is absent, or following the plan would lose data or break a safety boundary. Medium is a real defect nothing named rests on. Note is form only. No tests were run; every claim is a code read.

## Answers to the criticisms of variant 2

1. **"The Depends on chains are correct" is false reassurance: conceded.** Task 7 depends on Task 6 (plan line 127) but needs only Task 2's `rehydrate`, and `_candidates` reads `self.doc.entries.get(n)` (cycle.py:1348). The chain is acyclic but its direction is unsafe. Variant 1 has already conceded the grade, and I agree: card F-03 is **Medium**. Swapping the order changes no named decision, number or acceptance check, and nothing ships between tasks.

2. **Variant 2 missed F-03, F-04, F-05: conceded as a coverage gap.** Silence on three real defects is a weakness of the card. I do not concede the grades. F-04 (eviction clock) is **Medium**: plan Task 4 itself calls the loss "the accepted loss of this plan", the constants are listed as owner-reviewable (plan Constraints, "Chosen defaults"), and eviction needs a file still over 1 MiB after compaction. Its fix (stamp `since` at compaction) moves no required number.

3. **F-05 (claimed entry leaves the coordinator's list): I still say Medium, and it is the closest call.** Variant 1 holds Blocking (Missing) on source.md:25 and :36. I read source.md:18-20. The spec's own "What each answer does" says a weaker proof of finished "risks a second launch or hidden coordinator work", and gives the choice of proof to the owner. The plan makes the weaker choice, names the loss (Constraints, "Known lost evidence"), tests it (Task 10) and puts it in the owner list. The card's fix is a sentence in the PR body; it changes no decision. Blocking would be right only if the judge reads source.md:25 as not waivable by the owner, and then source.md:20 contradicts it. Variant 1's new point holds and I add it: `status` counts states from `doc.entries` only (cycle.py:2548-2549), so compacted claims also leave `status` counts. That is more owner-visible text for the same finding, not a new grade.

4. **R2-F2 (D-14) rests on a label absent from `docs/`: conceded in part.** I grepped `docs/designs/issue-watcher.md` for "D-14" and found nothing. The quote is from source.md:49 and reads: "Only `reset_entry` removes `abandoned`/`unknown`", "Deferred 'when the store is above 1 MiB'". The second half says the deferral is the work being done, so the plan does not contradict the spec. What stays is stale design text: issue-watcher.md:125 (reset row) and :487 ("claimed: terminal") survive Task 11's "No other line of either document changes". That is card F-11. New grade for R2-F2: **Note**, merged into F-11.

5. **R2-F1 mixes grade and category: conceded as form.** The grade itself holds: **Blocking (Decision)**. The test at test_cycle.py:10659-10669 and plan line 123 cannot both hold, and the acceptance check cannot pass.

6. **Variant 2 never ruled on F-03, F-04, F-05, F-08, F-10, F-11, F-14: conceded.** Variant 1 covered the safety cluster, so the union is complete.

## Updated assessment of variant 1

Variant 1 improved its position by conceding R1-F2, R1-F3 and R1-F5 to Medium and card F-08 to Medium, leaving R1-F1 and R1-F4 Blocking. Its remaining Blocking on R1-F4 is the only grade I still dispute, and only on the source.md:20 ground above. Variant 1 is the better card for coverage (four defects variant 2 missed, plus one new acceptance-wording defect, R1-F5). Variant 2 is better on grading discipline and on checked negatives (the other PR 1611 tests stay green; `StoreDoc` keyword constructions survive a defaulted field). Both cards ruled on only 8 of 15 card findings.

## New evidence

None beyond what variant 1 and I already cited. Plan Task 6 line 116 already names a replacement test (`test_a_protected_only_store_over_the_limit_reports_zero_counts__w13s2`), so the fix for F-01 is to say the old `__w13` test is rewritten and the tombstone case moves to the new one.

## Final per-point positions

| Point | Better variant | Confidence |
|---|---|---|
| S-001 | V1 on coverage, V2 on grading | 55% |
| S-002 | Tie | 85% |
| S-003 | Tie | 95% |
| C-001 | Tie | 95% |
| C-002 | V1 (finding real, Medium) | 80% |
| C-003 | V1 (Medium) | 65% |
| C-004 | V1 (finding real, Medium) | 55% |
| C-005 | V1 (Medium) | 60% |
| C-006 | V2 | 80% |
| C-007 | V2 | 60% |
| C-008 | V2 | 70% |
| C-009 | V2 | 75% |
| X-001 | V1 | 75% |
| X-002 | V2 in substance, Note only | 55% |
| X-003 | V2 | 65% |
| U-001 | V1 (Medium) | 60% |
| U-002 | V1 | 70% |
| U-003 | V2 (Note) | 70% |
| U-004 | V2 (Note) | 55% |
| U-005 | V2 | 65% |

## Findings for the merged result, with my grade

| Finding | Grade | Source |
|---|---|---|
| F-01 / R1-F1 / R2-F1: "tests unchanged" cannot hold | Blocking (Decision) | both cards |
| F-02: unnamed schema pins in test_record.py (:185, :467, :566, :2464, :2469, :2499 and others) | Medium | card, R2 confirm, V1 re-read |
| F-03 / R1-F2: Task 6 before Task 7 | Medium | R1 |
| F-04 / R1-F3: eviction clock from `updated_at` | Medium (Decision) | R1 |
| F-05 / R1-F4: compacted claim leaves coordinator list and `status` counts | Medium (Blocking only if source.md:25 is held non-waivable) | R1 |
| R1-F5: Task 2 line 54 names `mark_retry_closed` on a row-only issue (record.py:787) | Medium | R1 |
| F-06: Task 8 claimed pair compacts nothing at 10 minutes of age | Medium | R2 confirm |
| F-07: gate logs in `./artifacts/` produced by no task | Medium | R2 confirm |
| F-08: Task 10 "report row" fails with a kept prompt line (discover.py:131-140) | Medium | card; R1 conceded |
| F-14: `sized_store` has nothing compactable, so the threshold test cannot catch `>` against `>=` | Medium | R1 regrade |
| F-15: record location is an owner decision made silently (source.md:20) | Medium | R2 regrade |
| F-09, F-10, F-12, F-13 | Note | card |
| F-11 plus R2-F2: stale design lines (issue-watcher.md:125, :487) | Note | card, R2 |
| R2-F3: `test_dispatch.py` missing from Task 1's list | Note | R2 |

Result: 1 Blocking, 10 Medium, 6 Note.
