# Revision 2 log

- old package: TASK-WF-designSpec-20261216-175846
- new package: TASK-WF-designSpec-20261216-190119
- old plan sha256: 3e2f82b74aa845a65ab333b182cc32e6e989ca59bb1c674cd2db1b3918c75e4d
- review report: .dev/reflect/pre-TASK-WF-designSpec-20261216-175846-20261216180245/REPORT.md
- finding_counts: {"blocking": 2, "label_high": 2, "medium": 4, "note": 14}

## Fix map

## Fix map

```fixmap-v1
{"id": "D-01", "action": "applied", "reason": "Changed hunks: the Task 7 body sentence that now says an id marked non-blocking, or absent from the block but present in the older text as a whole token, counts 0 and never refuses (only an id absent from the whole older report is refused), and Task 7 acceptance bullet 2, which now refuses only a missing or duplicate prior line and an id found nowhere in the older report and states the absent-id and non-blocking-id test pair."}
{"id": "D-02", "action": "applied", "reason": "Changed hunks: the Task 3 body line `reading: strict` or `reading: loose`, Task 3 acceptance bullet 1, which now requires `reading: strict` and says a loose or missing answer leaves Task 3 open and stops the run with the rework in a new plan (the old loose-answer bullet 2 is deleted), and the Task 6 last acceptance bullet, which now also requires that the owner-confirmation file says `reading: strict`."}
```
