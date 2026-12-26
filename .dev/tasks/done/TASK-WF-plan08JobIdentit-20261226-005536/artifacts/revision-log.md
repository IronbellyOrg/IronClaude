# Revision 2 log

- old package: TASK-WF-plan08JobIdentit-20261226-003804
- new package: TASK-WF-plan08JobIdentit-20261226-005536
- old plan sha256: 80d42d1a95b91033a8b63f891adcf23e887baa2ca2a4eac25dfb031161b021c3
- review report: .dev/reflect/rereview-plan08JobIdentit-20261226-2/REPORT.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 3, "note": 3}
- route: medium

## Fix map

```fixmap-v1
{"id": "M3", "status": "applied", "reason": "Task 1 now has a read-limit test that fails today, the older oversize input that accepted both behaviours is deleted, and the acceptance lines of Tasks 1 to 3 expect three failing cases and then passes."}
{"id": "M4", "status": "applied", "reason": "Task 4 now times three JSON events of exactly 1048576 bytes that hold session_id, records their exit status and tells the coordinator before the commit if any time reaches 5 seconds."}
{"id": "M5", "status": "applied", "reason": "The same-result-as-Python test now also covers a record that is a folder, an empty file, or a file with mode 000."}
```
