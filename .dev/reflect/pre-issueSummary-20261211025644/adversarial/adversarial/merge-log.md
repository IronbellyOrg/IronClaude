# Merge Log

Base: variant 2 (reviewer 2 card). Output: adversarial/merged-verdict.yaml. Plan: adversarial/adversarial/refactor-plan.md.
Format: change | status | merged id | provenance.

1. Regrade v2.F1 (stays blocking, decision) | applied | M-01 | [v2.F1, C-001, plan item 1]
2. Regrade v2.F2 (stays blocking, decision; held condition C-003 recorded under `held_conditions`) | applied | M-03 | [v2.F2, C-003, plan item 1]
3. Regrade v2.F3 blocking to medium | applied | M-05 | [v2.F3, C-004, plan item 1]
4. Regrade v2.F4 (stays blocking, decision) | applied | M-04 | [v2.F4, C-005, A-001, plan item 1]
5. Regrade v2.F5 medium to note | applied | M-12 | [v2.F5, C-006, plan item 1]
6. Regrade v2.F6 (stays medium) | applied | M-06 | [v2.F6, C-007, plan item 1]
7. Regrade v2.F7 medium to note (final-gate.sh comment wording only; section-hashes.sh out of scope) | applied | M-13 | [v2.F7, C-008, plan item 1]
8. Regrade v2.F8 medium to note | applied | M-14 | [v2.F8, C-009, plan item 1]
9. Regrade v2.F9 medium to note | applied | M-15 | [v2.F9, C-010, plan item 1]
10. Regrade v2.F10 (stays note) | applied | M-16 | [v2.F10, C-011, plan item 1]
11. Drop v2.F11 (not a defect), listed under `dropped:` | applied | dropped v2.F11 | [v2.F11, C-012, plan item 1]
12. Add v1.F1 as blocking (missing), merged with INV-001 (13 end-section numbers, #984 and #985) | applied | M-02 | [v1.F1, INV-001, C-002, plan item 2]
13. Merge v1.F2 into v2.F1 (Task 6 "count 1" check counts note mentions; #721 at register lines 87, 114, 115) | applied | M-01 | [v1.F2, v2.F1, C-001, plan item 3]
14. Add medium INV-003 (Task 6 "after the last row" lands in the wrong table) | applied | M-08 | [INV-003, plan item 4]
15. Add medium INV-002 (cross-repo tokens excluded by the letter-prefix rule) | applied | M-07 | [INV-002, plan item 4]
16. Add medium INV-004 (line numbers are draft line numbers; match by content) | applied | M-09 | [INV-004, plan item 4]
17. Add medium INV-005 (the 15 Task 11 lines are listed only in retries/T11/review-2.md:9) | applied | M-10 | [INV-005, plan item 4]
18. Add medium A-002 (`gh pr view --json` has no `stateReason`; Task 5 reuses the `gh issue view` field list) | applied | M-11 | [A-002, plan item 4]
19. Add note INV-006 | applied | M-17 | [INV-006, plan item 5]
20. Add note INV-007 | applied | M-18 | [INV-007, plan item 5]
21. Add notes C-006, C-009, C-010 (already carried by changes 5, 8 and 9) | applied | M-12, M-14, M-15 | [C-006, C-009, C-010, plan item 5]
22. Not made: variant 1's "Drift" labels | skipped (as the plan directs; recorded under `not_applied:`) | n/a | [plan "Changes NOT Being Made"]
23. Not made: F11 kept as a finding | skipped (as the plan directs; dropped, see change 11) | n/a | [plan "Changes NOT Being Made", C-012]

Additional task instructions applied (not plan numbered): `held_conditions:` entry for C-003 | applied | M-03 | [C-003, debate-transcript-part2.md scoring matrix].

## Validation
- Finding counts: blocking 4 (M-01 to M-04), medium 7 (M-05 to M-11), note 7 (M-12 to M-18); label_high 4 = blocking count.
- Every plan regrade matches the scoring matrix in debate-transcript-part2.md.
- Evidence strings were copied from the source cards and the probe. INV-002, INV-006 cite no file:line in the probe, so none was added. Probe rows carry no stated confidence, so the merge assigned flat values (stated in the YAML header comment).
- Plan file unchanged: the plan edits no plan text, so no structural re-scan of a merged document applies.
