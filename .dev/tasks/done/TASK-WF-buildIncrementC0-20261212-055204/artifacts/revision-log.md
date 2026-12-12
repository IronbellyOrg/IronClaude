# Revision 1 log

- old package: TASK-WF-buildIncrementC0-20261212-052411
- new package: TASK-WF-buildIncrementC0-20261212-055204
- old plan sha256: 8bbacaa9757719dbf56a0c886e5d25e91aa8c91d8f3979eef17fad1b917b3e22
- review report: .dev/reflect/pre-buildIncrementC0-20261212052658/REPORT.md
- finding_counts: {"blocking": 1, "label_high": 1, "medium": 5, "note": 7}

## Fix map

```fixmap-v1
{"id": "M1", "action": "applied", "reason": "Task 3 key list gained the verbs key with the probe rows and the fact-level rule, Task 3 static cases and acceptance criteria gained the verbs case with its paired negative, Task 5 now reads the verb table from the real file with BUILT_VERBS = {probe} and drops the passes-today-because-none-is-built ending, and Task 9 deviations list the verbs key and BUILT_VERBS."}
```
