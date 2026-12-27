# Revision 1 log

- old package: TASK-WF-planSource0708-20261227-011800
- new package: TASK-WF-planSource0708-20261227-023545
- old plan sha256: 96eddc985d5e64bbbf30082433854b47c9553f33fc2ea658f221cc149df38b0c
- review report: .dev/reflect/pre-planSource0708-20261227012300/REPORT.md
- finding_counts: {"blocking": 8, "label_high": 2, "medium": 10, "note": 0}
- changed sections: Constraints, Task 3, Task 4, Task 5, Task 6, Task 8, Task 10, Task 11

## Fix map

All 8 blocking findings (B1 to B8, from the review report) are repaired on the candidate plan. I left the Medium findings alone and give no PASS. My send to `team-lead` was blocked by the launch-level guard hook, so this reply is the only copy of the report.

| Status | Result |
|---|---|
| DONE | Repaired B1 to B8 in the candidate plan |
| NEXT | The team lead has the candidate reviewed again |

Candidate plan: `/tmp/sc-workflow-revise.wx88fpuf/TASK-WF-planSource0708-20261227-023545/TASK-WF-planSource0708-20261227-023545.md`

Size: 39,216 bytes before and 44,070 after (5,072 added, 218 deleted). I measured the totals and each finding's net change on the file. The split into added and deleted rests on my hand count of the replaced words.

| Finding | What it was about | Bytes added | Bytes deleted |
|---|---|---|---|
| B1 | A helper call that left no session record | 1,376 | 116 |
| B2 | An out-of-date code copy could be frozen | 767 | 52 |
| B3 | A blocked draft could drop out of the pass rule (includes the test shared with B8) | 394 | 5 |
| B4 | A rejected reader reply | 252 | 9 |
| B5 | A reply file edited after it was collected | 571 | 4 |
| B6 | A reply served by another model | 619 | 32 |
| B7 | "No package left out" printed when stage 1 is incomplete | 619 | 0 |
| B8 | A secret-like phrase stopping the scoring | 474 | 0 |

I ran no tests and edited only the candidate. Two risks for the next review:
- **B6:** I used the report's words, so the new acceptance check names only changed frozen files and helper definition files. It no longer names a changed code copy or other tracked file, though every step still stops on those.
- **B2:** the new rule to repeat the folder search call sits beside an older rule that starts a new helper call only when its input file changed. A builder could read the two as conflicting.

## Fix map

```fixmap-v1
{"id": "B1", "action": "applied", "reason": "The word `none` path and its failed row are in the Task 4 `collect` bullet (with the `collect.py` edit), with tests in the Task 4 and Task 5 criteria, the hand rule in Task 6 and Task 10, and one reading in Constraints."}
{"id": "B2", "action": "applied", "reason": "The Task 5 `freeze` bullet now rebuilds the export after the two refusals, with a test sentence in the freeze-again criterion of Task 5 and a fix-round rule in Task 8."}
{"id": "B3", "action": "applied", "reason": "The Task 5 `reader_packets` bullet now appends the `scan` rows to the ratings file, and the made-up-run criterion holds a blocked-draft test that ends in FAIL."}
{"id": "B4", "action": "applied", "reason": "The Task 5 `collect` bullet now covers every `failed:` status and the empty check row, with a rejected-reply test in the made-up-run criterion."}
{"id": "B5", "action": "applied", "reason": "The Task 4 `collect` bullet saves the record path, the `check_answers` bullet loads the reply with `collect.load_reply`, a Task 4 criterion tests both faults, and Constraints holds the reading."}
{"id": "B6", "action": "applied", "reason": "The `verify` criteria of Task 10 and Task 11 no longer need a void for a differing served model, Task 6 says such a model never voids, and Constraints holds the reading."}
{"id": "B7", "action": "applied", "reason": "Task 3 gained the third change (to `score.outcome`), Task 5 gained its test criterion, and Constraints holds the reading."}
{"id": "B8", "action": "applied", "reason": "The Task 5 `score` bullet passes `write_rows` a scan that reports no hit, the Task 6 limits and Constraints state it, and the blocked-draft test (tagged B3, B8) checks it."}
```
