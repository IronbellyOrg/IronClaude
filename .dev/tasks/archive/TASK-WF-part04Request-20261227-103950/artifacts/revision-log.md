# Revision 1 log

- old package: TASK-WF-part04Request-20261227-103738
- new package: TASK-WF-part04Request-20261227-103950
- old plan sha256: 6e027365986dcb94f1261f397fad39ba6ea4b9036d8bb21cf63435ef2825e70f
- review report: .dev/reflect/pre-part04Request-20261227103745/REPORT.md
- finding_counts: {"blocking": 3, "label_high": 0, "medium": 5, "note": 0}
- changed sections: Task 3, Task 4

## Fix map

I added one test requirement to the plan for each of the three blocking gaps. Nothing was deleted, and the other findings are untouched. I edited only the copy: `/tmp/sc-workflow-revise.kvlnoeko/TASK-WF-part04Request-20261227-103950/TASK-WF-part04Request-20261227-103950.md`

- **First gap (M1):** the plan now tests the first extra check on a case with a planted security defect. That check counts the failed runs of today's one-step review in its favour, so the case passes the main calculation and fails the check.
- **Second gap (M2):** the plan now tests that the second extra check skips a left-out case that is decided for today's review but not for the two-step review.
- **Third gap (M3):** the plan now tests both missing security rows of the specification's edge-case table. Each gives zero security misses.

```fixmap-v1
M1 applied: added a planted security case that passes the main calculation and fails the first robustness check (125 bytes added, 0 deleted).
M2 applied: added an undecided left-out security case whose counts under the second robustness check must equal the main counts (181 bytes added, 0 deleted).
M3 applied: added the "3 of 3 against 2 of 3" and "neither arm catches it" cases, each with zero security misses (106 bytes added, 0 deleted).
```

I counted the bytes by hand and ran no tests (this is a plan, and I have no shell). The plan has not been re-reviewed.
