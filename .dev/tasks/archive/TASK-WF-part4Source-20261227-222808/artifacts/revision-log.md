# Revision 3 log

- old package: TASK-WF-part4Source-20261227-222119
- new package: TASK-WF-part4Source-20261227-222808
- old plan sha256: 93206b4bb29b4c94d251333c3ed2efaa90541215b2d5e0eee3e6a09dfac6cd99
- review report: .dev/reflect/pre-part4Source-20261227-221512/coordinator-review.md
- finding_counts: {"blocking": 1, "label_high": 0, "medium": 5, "note": 0}
- changed sections: Constraints, Task 1, Task 2, Task 4, Task 5

## Fix map

```fixmap-v1
{"id": "C1", "action": "applied", "reason": "Task 4: unchanged-log and failed-os.replace cases."}
{"id": "C2", "action": "applied", "reason": "Constraints and Task 2 state the exact effect."}
{"id": "C3", "action": "applied", "reason": "Task 1 refuses .claude and .github paths, with cases."}
{"id": "C4", "action": "applied", "reason": "Task 1 keeps today's path for those lines, with cases."}
{"id": "C5", "action": "applied", "reason": "Task 4 exempts degraded_tokens, with a case."}
{"id": "C6", "action": "applied", "reason": "Task 1, 4 and 5 cases added."}
```
