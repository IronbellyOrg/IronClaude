# Revision 1 log

- old package: TASK-WF-issueSummary-20261227-022549
- new package: TASK-WF-issueSummary-20261227-030504
- old plan sha256: 0e84639757154b84aa80bf8936f447d2a63c96243bf08dc944f7c8b26e95d2f4
- review report: .dev/reflect/pre-issueSummary-20261227023056/REPORT.md
- finding_counts: {"blocking": 1, "label_high": 0, "medium": 6, "note": 5}
- changed sections: Task 2

## Fix map

## Fix map

pass_kind: blocking. Bytes: 14092 before, 14697 after; M1 added 675, deleted 70.

```fixmap-v1
{"id": "M1", "action": "applied", "reason": "In Task 2, the 'Where the template is' bullet now locates it from the repository root, the 'Check' bullet requires a unique file outside the checkout and an ok result, a new 'Send' bullet sends that same file with --body-file and rechecks after changes, and a new acceptance criterion tests the --body-file sentence."}
```
