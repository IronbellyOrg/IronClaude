# Revision 1 log

- old package: TASK-WF-part04Score-20261227-130129
- new package: TASK-WF-part04Score-20261227-130337
- old plan sha256: 8c9af389cc168f2d3940f6889bb2f13216feab13917f42bf931a8de25a00fd39
- review report: .dev/reflect/pre-part04Score-20261227125900/rereview-2.md
- finding_counts: {"blocking": 1, "label_high": 0, "medium": 2, "note": 0}
- changed sections: Constraints, Task 2

## Fix map

I applied N1, the blocking finding that runs of a left-out case lost their required numbers. The candidate is `/tmp/sc-workflow-revise.l1eg1x_7/TASK-WF-part04Score-20261227-130337/TASK-WF-part04Score-20261227-130337.md`.

| Measure | Bytes |
|---|---|
| Size before (size after minus the net change) | 12,830 |
| Size after (measured) | 13,009 |
| Added for N1 | 201 |
| Deleted for N1 | 22 |

The added and deleted figures are counted by hand from the two edited strings. No other finding was touched.

I did not run any commands or tests, and I did not check the plan's other content again. A new review still has to judge this fix.

```fixmap-v1
{"id": "N1", "action": "applied", "reason": "Plan decision P13 now shows a left-out case's recorded values and marks the run `left out`, and Task 2 gained one acceptance criterion that tests those values and that totals cover counted cases only."}
```
