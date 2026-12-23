# Revision 8 log

- old package: TASK-WF-designSpecR1-20261223-033855
- new package: TASK-WF-designSpecR1-20261223-034832
- old plan sha256: 7949abb456db8e4977b18649e6af5f18c534d871a1a16aa9f6e004d76be722fc
- review report: .dev/tasks/archive/TASK-WF-designSpecR1-20261223-033855/artifacts/re-review-2.md
- finding_counts: {"blocking": 4, "label_high": 0, "medium": 3, "note": 1}

## Fix map

## Fix map

```fixmap-v1
{"id": "F1", "action": "applied", "reason": "Task 1's function description takes the whole content of the file, and its first acceptance line adds the long, ordinarily named file whose result lines start after a heading."}
{"id": "F2", "action": "applied", "reason": "Task 13's byte-source sentence reads size, line count and content from the blob for pathless and candidate checks, and an acceptance line adds the staged 1,001-line log."}
{"id": "F3", "action": "applied", "reason": "Task 1's three-folder exemption is limited to documents; *.log and *.jsonl there stay generated logs."}
{"id": "F4", "action": "applied", "reason": "Task 1's planning basenames use *plan*.md and *design*.md, source files are excluded from generated artifacts, and the acceptance line names transcripts.py as not generated."}
```
