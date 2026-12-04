# Revision 2 log

- old package: TASK-WF-issueSummary-20261201-072658
- new package: TASK-WF-issueSummary-20261201-073231
- old plan sha256: 6d012aab47c11aaa806e0910e9d633f80fc646c46a95ef2b618e350bc839ef44
- review report: .dev/reflect/pre-issuesummary-20261201062942-r2/re-review-2.md
- finding_counts: {"blocking": 2, "label_high": 0, "medium": 3, "note": 1}

## Fix map

## Fix map

```fixmap-v1
{"id": "F1", "action": "applied", "reason": "The not-retained branch now skips Task 2 as well, and Task 6 depends on Task 5 plus Task 2 only when the wording is retained."}
{"id": "F2", "action": "applied", "reason": "The command and the coverage gate entry now use <id>, the original Run or the Run the owner names, and the not-the-original recording rule is kept."}
```
