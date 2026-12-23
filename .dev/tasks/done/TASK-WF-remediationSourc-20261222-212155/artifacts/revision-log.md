# Revision 1 log

- old package: TASK-WF-remediationSourc-20261222-202535
- new package: TASK-WF-remediationSourc-20261222-212155
- old plan sha256: e16fb678962c8dcf202f6cf711ff3540ed51e558f0d0fabbe8ef455c8fc3a845
- review report: .dev/reflect/pre-remediationSourc-20261222202847/REPORT.md
- finding_counts: {"blocking": 1, "label_high": 1, "medium": 1, "note": 4}

## Fix map

## Fix map

```fixmap-v1
{"id": "F1", "action": "applied", "reason": "New Task 1 (the allowed NONE_BASH rows plus the five worker allowed rows, a -vv run against the unedited hook saved to ./artifacts/before-edit-refusals.txt, and a check for exactly 28 + 5 LL-ESCAPE failures) now comes before the hook edit; the hook edit is Task 2 with 'Depends on: Task 1', Tasks 4 and 6 re-run the same rows after the edit, and a second reviser call corrected the evidence path to package-relative form and added the blank line before Task 6's acceptance criteria."}
```
