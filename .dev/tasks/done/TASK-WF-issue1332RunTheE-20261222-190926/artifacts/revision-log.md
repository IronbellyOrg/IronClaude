# Revision 4 log

- old package: TASK-WF-issue1332RunTheE-20261222-190558
- new package: TASK-WF-issue1332RunTheE-20261222-190926
- old plan sha256: bf8e1a07a2841a0f995b4a9ee073b0ee63f05ae76ead56c6cbdfcc5b4216afb7
- review report: .dev/reflect/pre-issue1332RunTheE-20261222191000/REPORT.md
- finding_counts: {"blocking": 2, "label_high": 0, "medium": 1, "note": 1}

## Fix map

```fixmap-v1
{"id": "R-01", "action": "applied", "reason": "Task 5 acceptance criterion 1 now allows `not run: <reason>` rows when Task 1 recorded `blocked` or Task 2 ended blocked, and criterion 3 now says the verdict needs no free-test counts when the five target cases were not run."}
{"id": "R-02", "action": "applied", "reason": "Task 2 criterion 1 is now conditional on Task 1's `ready` or `blocked` state and states that criteria 2 to 5 apply only on `ready`, and the fragment 'which satisfies the first acceptance criterion below' was removed from the Task 2 paragraph."}
```
