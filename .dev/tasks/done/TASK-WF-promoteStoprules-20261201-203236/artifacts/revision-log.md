# Revision 1 log

- old package: TASK-WF-promoteStoprules-20261201-200120
- new package: TASK-WF-promoteStoprules-20261201-203236
- old plan sha256: 5d9dfb7d832d8cd7fd0d368fdd4afec1dba22ea86e34d1e88240487e1532774b
- review report: .dev/reflect/pre-promoteStoprules-20261201200318/REPORT.md
- finding_counts: {"blocking": 3, "label_high": 0, "medium": 7, "note": 4}

## Fix map

## Fix map

```fixmap-v1
{"id": "F1", "action": "applied", "reason": "The conflict statement and the Task 2 and Task 4 pass counts now go to ./artifacts/pr-body.md, with a Task 6 bullet that greps it for review-ledger/1, #549, plan owner and the pass counts, and the Constraints line now points at that file."}
{"id": "F2", "action": "applied", "reason": "Task 3 acceptance now has a --report-dir count of 0 that ignores exit status and a diff against src/superclaude/commands/spec-panel.md limited to stoprule's own differences, so a wrong adoption can fail a named bullet."}
{"id": "F3", "action": "applied", "reason": "Both git status --short checks, in Task 1 and Task 6 acceptance, now use --untracked-files=all so new folders are not collapsed to one line."}
```
