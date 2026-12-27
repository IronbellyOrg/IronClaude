# Revision 1 log

- old package: TASK-WF-issueSummary-20261227-065643
- new package: TASK-WF-issueSummary-20261227-065923
- old plan sha256: 13311602c26302c8b2f44f15e80eb489ad03ef3c412a7f09450044d7bacafcd2
- review report: .dev/reflect/pre-issue1968/review-2.md
- finding_counts: {"blocking": 4, "label_high": 0, "medium": 2, "note": 2}
- changed sections: Task 1, Task 2, Task 3

## Fix map

```fixmap-v1
{"id": "F1", "action": "applied", "reason": "Task 3 registration skips an absent guard file and a test expects exit 0."}
{"id": "F2", "action": "applied", "reason": "Task 1 reading rule now judges substitutions inside double quotes, with tests."}
{"id": "F3", "action": "applied", "reason": "Task 2 issue writes include --field and --raw-field."}
{"id": "F4", "action": "applied", "reason": "Task 2 issue writes include new."}
```
