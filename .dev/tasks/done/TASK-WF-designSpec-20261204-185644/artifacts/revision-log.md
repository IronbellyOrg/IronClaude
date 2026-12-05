# Revision 1 log

- old package: TASK-WF-designSpec-20261204-172756
- new package: TASK-WF-designSpec-20261204-185644
- old plan sha256: 4154f0aa344f2ab6fa96d0aa6b7067f2f3dce41577213c40fe49846319d066af
- review report: .dev/reflect/pre-designSpec-20261204173327/REPORT.md
- finding_counts: {"blocking": 3, "label_high": 0, "medium": 1, "note": 5}

## Fix map

## Fix map

```fixmap-v1
{"id": "B-1", "action": "applied", "reason": "Task 11 now requires only the hermetic T-25 plus collection of the shipped-files test, which is named as red until Task 13; Task 13 gains a full-file pass bullet and Task 6's expected-red list names the record test."}
{"id": "B-2", "action": "applied", "reason": "Task 3's acceptance now lists T-20 and four T-21 cases as failing before the change, and T-22 plus the T-21 cases 6 and 4.5 as passing both before and after."}
{"id": "B-3", "action": "applied", "reason": "Task 1's acceptance now states per test why it fails before (T-01, T-04, T-07, T-08, updated T-12 for the unraised route; T-09 for the missing function) and lists T-02, T-03, T-05 and T-06 as passing both before and after."}
```
