# Revision 3 log

- old package: TASK-WF-issueSummary-20261227-070306
- new package: TASK-WF-issueSummary-20261227-072257
- old plan sha256: 14bd9cb8a71efb7309e7f822095c441ed0c7a4fbfa8fd4f4f4cec5d9a06a6380
- review report: .dev/reflect/pre-issue1968/review-coordinator.md
- finding_counts: {"blocking": 3, "label_high": 0, "medium": 0, "note": 1}
- changed sections: Task 1, Task 2, Task 5

## Fix map

```fixmap-v1
{"id": "C1", "action": "applied", "reason": "Task 2 reads one record per log in the named folder only, with an own deadline and a size test."}
{"id": "C2", "action": "applied", "reason": "Task 1 accepts active, new-top-level and --repo id:, name:, path:, with allow tests."}
{"id": "C3", "action": "applied", "reason": "Task 1 judges --terminal and --retry-of on worker-start, with refusal tests."}
```
