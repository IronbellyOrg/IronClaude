# Revision 3 log

- old package: TASK-WF-planInput4-20261227-003507
- new package: TASK-WF-planInput4-20261227-063116
- old plan sha256: a8fff17d6ca1eb347012113055a34d004f1d2d155b6296c039c6e2eff9bbf685
- review report: .dev/reflect/pre-issue1264-budget290-20261227062849/REPORT.md
- finding_counts: {"blocking": 4, "label_high": 4, "medium": 0, "note": 2}
- changed sections: Constraints, Task 1, Task 6

## Fix map

```fixmap-v1
{"id": "F1", "action": "applied", "reason": "Constraints now say the budget and kill time go to 290 s in Task 6."}
{"id": "F2", "action": "applied", "reason": "Task 6 sets both values to 290 s and lists tests, comments and documents."}
{"id": "F3", "action": "applied", "reason": "Task 1 run-time block paragraph and its acceptance line deleted."}
{"id": "F4", "action": "applied", "reason": "Lowering rule replaced by a 55 s maximum for the sender."}
```
