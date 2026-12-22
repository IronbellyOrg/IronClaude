# Revision 1 log

- old package: TASK-WF-designSpecRev1-20261221-210251
- new package: TASK-WF-designSpecRev1-20261221-224625
- old plan sha256: 8f1024b650b65c8fb96129658281f3c9a6231dd2111b0c26a35ad2e7c282f773
- review report: .dev/reflect/pre-designSpecRev1-20261221210822/REPORT.md
- finding_counts: {"blocking": 2, "label_high": 2, "medium": 6, "note": 14}

## Fix map

## Fix map

```fixmap-v1
{"id": "M-01", "action": "applied", "reason": "Task 1 bullet 4 now uses `git diff --cached --name-only -- . ':(exclude).dev/tasks'` from the repository root with the staged-package explanation, so a staged `.dev/tasks` no longer fails the bullet (hunk: Task 1 acceptance bullet 4)."}
{"id": "M-02", "action": "applied", "reason": "Edited the 13 sites E1 to E13 (Constraints lines 21, 23 and 26, Task 3 bullet 2, the Task 4 and Task 5 opening sentences and fallback bullets, the Task 6 condition, the Task 7 skip sentence and bullet, the Task 8 skip phrase, and the Task 10 trigger, T6 and bullet wording), adding the package-glob marker command with the exit-2 rule, the `closing check: 0 paths` and `FALLBACK:` lines with `path:line` citations, and the restore list covering re-render files."}
```
