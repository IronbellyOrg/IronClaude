# Revision 1 log

- old package: TASK-WF-remediationSourc-20261222-015042
- new package: TASK-WF-remediationSourc-20261222-022551
- old plan sha256: dc651161c360b42a7ea20cd5c78d0e2e5d7d5c022af3fd9518ff1ebbfe382954
- review report: .dev/reflect/pre-remediationsourc-20261222015248/REPORT.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 3, "note": 5}
- route: medium

## Fix map

```fixmap-v1
R1:M1 | applied | Added R-007 to Task 2 Covers, added ruff format --check, and added a mypy error-count comparison (recorded before Task 1, no higher count and no new message after Task 2).
R1:M2 | applied | Added two Task 2 rows for status None and running with only reason missing, each expecting `missing keys reason`, and named them in the table acceptance bullet.
R1:M3 | applied | Reworded the Task 3 sibling bullet so it says every key is written on partial, failed and blocked contracts and only succeeded may omit blocked_question and reason.
```

Bytes per finding id (reviser's hand count, approximate): R1:M1 added about 412, deleted about 110; R1:M2 added about 295, deleted 0; R1:M3 added about 298, deleted about 279.
