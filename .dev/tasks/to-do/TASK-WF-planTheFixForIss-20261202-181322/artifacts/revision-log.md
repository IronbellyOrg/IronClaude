# Revision 2 log

- old package: TASK-WF-planTheFixForIss-20261202-180908
- new package: TASK-WF-planTheFixForIss-20261202-181322
- old plan sha256: 954382889db8bf3f148781fd41767a4b7b599bef32ec4d8f83df96921106e0d6
- review report: .dev/reflect/pre-planTheFixForIss-20261202-175500/re-review-2.md
- finding_counts: {"blocking": 2, "label_high": 0, "medium": 2, "note": 1}

## Fix map

## Fix map

```fixmap-v1
{"id": "F1", "action": "applied", "reason": "Added Task 11 to Task 14's Depends on line, which names only lower task numbers."}
{"id": "F2", "action": "applied", "reason": "Moved the copy-and-hash overlay into Task 13 after worktree creation, and changed Task 14 to sync before every run and rerun and to check the recorded hashes in summary.md."}
```
