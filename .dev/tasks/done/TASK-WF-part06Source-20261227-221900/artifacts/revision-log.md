# Revision 1 log

- old package: TASK-WF-part06Source-20261227-221517
- new package: TASK-WF-part06Source-20261227-221900
- old plan sha256: 2d4a8dda026c35e45241eecd5b02a6f3ea8aaf75d813df737dfd2151152937a2
- review report: .dev/reflect/pre-part06Source-20261227/REPORT.md
- finding_counts: {"blocking": 3, "label_high": 0, "medium": 1, "note": 3}
- changed sections: Task 1, Task 2

## Fix map

## Fix map

```fixmap-v1
{"id": "F1", "action": "applied", "reason": "G15 reuses only Step 1 and lists registrations without ls."}
{"id": "F2", "action": "applied", "reason": "sync targets run only on a fresh copy; leftover copy is left to the coordinator."}
{"id": "F3", "action": "applied", "reason": "Line range is 103-112."}
```
