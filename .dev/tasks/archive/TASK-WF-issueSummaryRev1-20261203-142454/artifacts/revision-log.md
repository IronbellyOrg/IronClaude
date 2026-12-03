# Revision 2 log

- old package: TASK-WF-issueSummaryRev1-20261203-141926
- new package: TASK-WF-issueSummaryRev1-20261203-142454
- old plan sha256: dc702bff4be33afd24c650dc72f4a8706284c423822c920ae37517874b2d3de2
- review report: .dev/reflect/pre-issueSummaryRev1-20261203142031/REPORT.md
- finding_counts: {"blocking": 3, "label_high": 0, "medium": 4, "note": 0}

## Fix map

## Fix map

```fixmap-v1
{"id": "F1", "action": "applied", "reason": "Task 2 now governs a full-submit record with any single printable second line of at most 255 characters, and the invalid-line tests in Tasks 2, 3 and 5 use the real selector with a non-matching line counted as no branch."}
{"id": "F2", "action": "applied", "reason": "Task 4 now scans every git word and dashed git word per its own segment ahead of the command-position continue, with the find -exec case refused and the two && cases allowed."}
{"id": "F3", "action": "applied", "reason": "Task 3 now refuses pushes whose source is neither the recorded branch nor HEAD and Task 4 refuses git stash -a, --all or a cluster with a as FORCEADD, with the listed refused and allowed cases added."}
```
