# Revision 1 log

- old package: TASK-WF-driverFixesRound-20261217-063104
- new package: TASK-WF-driverFixesRound-20261217-063512
- old plan sha256: 602b980b4aad52b619fd8fd0e5d8e60780a14250c27995ae34cea43870ce8995
- review report: .dev/reflect/pre-driverFixesRound3-20261217063201/artifacts/tier1-card.md
- finding_counts: {"blocking": 1, "label_high": 0, "medium": 2, "note": 1}

## Fix map

```fixmap-v1
{"id": "F1", "action": "applied", "reason": "Changed the Task 1 `tables.read` rule, the Task 1 tests and acceptance line, and the Task 2 `added`-list text and acceptance line, so the header accepted is `columns` minus any in-order subset of `added`, and a file with `pr_authors` but no `branches` is read."}
```
