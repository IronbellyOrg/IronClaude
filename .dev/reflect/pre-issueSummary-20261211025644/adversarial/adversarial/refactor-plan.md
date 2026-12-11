# Refactoring Plan (merge of reviewer cards into one verdict)

## Overview
- Base: variant 2 (reviewer 2 card).
- Incorporated: variant 1 F1; fault-finder INV-001 to INV-005; advocate finding A-002 (`stateReason`).
- Approval status: auto-approved.

## Planned Changes (to variant 2's findings)

1. Regrade per the debate: F3 to medium; F5 to note; F8 to note; F9 to note; F7 to note (comment wording for final-gate.sh; section-hashes.sh out of scope); F10 note; F11 dropped (not a defect). F1, F2, F4 stay blocking; F6 stays medium.
2. Add variant 1 F1 as blocking (missing), merged with INV-001: Task 5's scan excludes the end section, so 13 numbers cited only there (824, 898, 960, 964, 969, 972, 979, 983, 984, 985, 986, 1032, 1036) are never triaged, and Task 6's rewrite of the bullet can drop #984 and #985.
3. Merge variant 1 F2 into variant 2 F1 (identical finding: Task 6 "count 1" check counts note mentions; #721 at register lines 87, 114, 115).
4. Add medium findings: INV-003 (Task 6 "after the last row" lands in the wrong table, appended after the C-a to C-e table at lines 312-322), INV-002 (cross-repo tokens excluded by the letter-prefix rule), INV-004 (line numbers in feed and log are draft line numbers, match by content), INV-005 (the 15 Task 11 lines are listed only in `retries/T11/review-2.md:9`), A-002 (`gh pr view --json` has no `stateReason`; Task 5 reuses the `gh issue view` field list).
5. Add notes: INV-006, INV-007, C-006, C-009, C-010.

## Changes NOT Being Made
- Variant 1's labels "Drift" on both findings: not a deviation class applicable to a plan review.
- F11 (Task 6 clause on a row total): dropped, it is conditional and does nothing by design.

## Risk Summary
Low: all changes regrade or add findings; no plan text is edited by this merge.
