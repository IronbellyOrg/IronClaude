# Revision 2 log

- old package: TASK-WF-part04Request-20261227-103950
- new package: TASK-WF-part04Request-20261227-104709
- old plan sha256: f55ef39e2407c667571252576510616be74607282cae0f2b8bc8e1c1878a9422
- review report: .dev/reflect/coordinator-part04Request-20261227104654/REPORT.md
- finding_counts: {"blocking": 1, "label_high": 0, "medium": 0, "note": 0}
- changed sections: Constraints, Task 3, Task 4, Task 5

## Fix map

I made nine small edits to the plan copy, covering all five findings. Nothing was run or tested, because this pass can only edit the plan text.

Copy edited: `/tmp/sc-workflow-revise.n_p29ckj/TASK-WF-part04Request-20261227-104709/TASK-WF-part04Request-20261227-104709.md`

Approximate bytes per finding (counted by hand):

| Finding | Added | Deleted |
|---|---|---|
| C1 (empty outcome in the two-step arm) | 170 | 0 |
| C2 (labels in failed runs, and what makes a clean case defective) | 385 | 0 |
| C3 (record the tenth plan decision) | 7 | 1 |
| C4 (dismissed count is per case) | 115 | 12 |
| C5 (sorted output lists) | 180 | 0 |

```fixmap-v1
C1 applied: The plan decision on stored values (D7) and the counting task's tests now stop the scorer when a valid two-step row has an unprotected finding with no outcome.
C2 applied: The label decision (D2) now requires clean-case labels for blocking findings in failed rows and defines a confirmed defective clean case, with a test line in the counting task.
C3 applied: The records task now records plan decisions D1 to D10.
C4 applied: The dismissed-finding decision (D3) now says the count is of cases, with a test where two findings on one case give 1.
C5 applied: The constraints now require sorted lists, with a test in the verdict task that feeds the rows in another order.
```

One risk to check: "blocking finding" here keeps the plan's existing definition (D1). In a failed two-step row no outcome is stored, so only protected findings graded blocking count there, and unprotected ones get no label. If the coordinator meant those to be labelled too, the definition needs widening.
