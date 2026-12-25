# Revision 5 log

- old package: TASK-WF-planInput2-20261225-072231
- new package: TASK-WF-planInput2-20261225-073144
- old plan sha256: dcc987dc1a80f38f1bb09287744f25ed3783b5cd02795677af168e806325186f
- review report: .dev/reflect/rereview-issue1264-b/review-3.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 4, "note": 2}
- route: medium

## Fix map

All four Medium findings are repaired in the candidate plan. It still needs the final review, and I gave it no verdict. I could not send this to the team lead as a message because the session's launch guard blocked it, so it is returned here only.

| Status | Result |
|---|---|
| DONE | Repaired the four listed Medium findings with 7 exact-text edits. |
| NEXT | Final review of the candidate. |

Candidate: `/tmp/sc-workflow-revise.v_90enly/TASK-WF-planInput2-20261225-073144/TASK-WF-planInput2-20261225-073144.md`

Bytes per finding (counted by hand, because I have no shell):

| Finding | Added | Deleted |
|---|---|---|
| R1:R3-1 | 159 | 0 |
| R2:M-03 | 420 | 68 |
| R2:M-04 | 323 | 53 |
| R2:M-05 | 378 | 0 |

The file still has 125 lines, and a search found no checkbox lines, numbered list lines or long dashes. I ran no tests.

## Fix map

```fixmap-v1
{"id": "R1:R3-1", "action": "applied", "reason": "Task 3 and the engine guide note now say the wake needs a row the watcher reads in full, and the note says a row with an unread note, including every person-started row, wakes nobody."}
{"id": "R2:M-03", "action": "applied", "reason": "Task 3 now copies the request runs onto two row fields and sets the mark after classify() from the waiting kind it returned, with the runs used only in the report text."}
{"id": "R2:M-04", "action": "applied", "reason": "Task 2 now puts the unread helper-log count in the coverage field of one row with a fixed reason, and the two acceptance tests were changed to match, including a count that differs between the two scans."}
{"id": "R2:M-05", "action": "applied", "reason": "Task 3 now has the report section print the four missing limits."}
```
