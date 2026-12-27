# Revision 1 log

- old package: TASK-WF-issueSummary-20261226-230000
- new package: TASK-WF-issueSummary-20261226-234254
- old plan sha256: 2a69286204c48423dc5e9d5f9b8941ed57caeaee4dc56271531d46773f9805be
- review report: .dev/reflect/pre-issue-775-20261226230709/REPORT.md
- finding_counts: {"blocking": 4, "label_high": 0, "medium": 2, "note": 5}
- changed sections: Task 2, Task 3, Task 4, Task 5

## Fix map

pass_kind: blocking

Size: 44,310 bytes before and 45,751 after (1,590 added, 149 deleted).

| Finding | Bytes added | Bytes deleted |
|---|---|---|
| M1 | 274 | 0 |
| M2 | 284 | 95 |
| M3 | 315 | 49 |
| M4 | 717 | 5 |

## Fix map

```fixmap-v1
{"id": "M1", "action": "applied", "reason": "Line 67 (comment text) and lines 151 and 152 (coordinator bullet) now say 'new work', with the citation on lines 67 and 149, and line 119 adds the test for a claimed issue moved to Implement, re-armed and found cancelled."}
{"id": "M2", "action": "applied", "reason": "Line 72 redefines noted_at, line 74 keeps it only when the row was last seen not more than 14 days before now and treats a malformed row as absent, and line 78 tests kept at 13 days and new at 20 days."}
{"id": "M3", "action": "applied", "reason": "Line 180 replaces 'during a rate-limit wait only the note is written' with the finding's sentence word for word and adds the full-disk limit."}
{"id": "M4", "action": "applied", "reason": "Line 107 holds audit write errors until after the loop, line 106 sets the stop-calling mark before any write, line 119 adds the double-failure test, line 133 gains 'when it can be written', and line 180 says 'the notice step's only local record'."}
```
