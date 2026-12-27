# Revision 3 log

- old package: TASK-WF-planSource0708-20261227-024613
- new package: TASK-WF-planSource0708-20261227-025559
- old plan sha256: b1f679e5ff8a6feec3529f73ead762ab38a625fd7cf34f4df2e7a88982f0ad71
- review report: .dev/reflect/rereview-planSource0708-20261227025500/REPORT.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 11, "note": 1}
- changed sections: Constraints, Task 2, Task 4, Task 5, Task 6, Task 7, Task 10, Task 12
- route: medium

## Fix map

| Status | Result |
|---|---|
| DONE | All 11 listed Medium findings are applied to the candidate plan. Nothing was run and I did not grade the result. |
| NEXT | None for me. |

The message to the team lead was blocked by the launch-level guard hook (a check that stops this session from messaging other agents). I did not try another way, so this reply is the only copy of the result.

Candidate, the only file edited: `/tmp/sc-workflow-revise.9rlio2sn/TASK-WF-planSource0708-20261227-025559/TASK-WF-planSource0708-20261227-025559.md`

**Bytes added and deleted per finding** (counted by hand, because I have no shell):

| Finding | Added | Deleted |
|---|---|---|
| R2:F2 | 313 | 0 |
| R3:M1 | 270 | 32 |
| R3:M2 | 114 | 0 |
| R3:M3 | 143 | 0 |
| R3:M4 | 155 | 0 |
| R3:M5 | 84 | 0 |
| R3:M6 | 175 | 0 |
| R3:M7 | 134 | 48 |
| R3:M8 | 192 | 0 |
| R3:M9 | 453 | 0 |
| R3:M10 | 929 | 0 |
| **Total** | **2962** | **80** |

**Two fixes differ from the report's wording:**
- **Code export that lost files (R3:M9):** the plan may rebuild the export without voiding the run only if no helper call ran since a freeze check that found the export complete. A loss found after a batch still voids, because those calls may have read a damaged export.
- **Two public result files from one run (R3:M6):** the check compares the public `result.md` with the masked text of the local one, because the public write masks it a second time.

**To confirm at plan approval:** "If it keeps happening" (a reply served by the wrong model) is read as the second such call in one stage.

**Not covered:** for R3:M1, saving the list of export files is stated with the freeze function (Task 2). It is not repeated at the `freeze` step (Task 5) or in the list of `local/` files in the Constraints.

## Fix map

```fixmap-v1
{"id": "R2:F2", "action": "applied", "reason": "The readings list and the PLAN.md rule now use the requirement's words about stopping and reporting, with a second call of a stage as a reading to confirm at plan approval."}
{"id": "R3:M1", "action": "applied", "reason": "The plan now says where the export list is saved, that the check names a changed, added or removed export file by path, and that the void moves the list."}
{"id": "R3:M2", "action": "applied", "reason": "The limit sentence on a void folder with no scored call now also covers a scored run voided before any collect."}
{"id": "R3:M3", "action": "applied", "reason": "The hand rules of PLAN.md now put reader_packets after check_answers and check_packets after every reader usage row."}
{"id": "R3:M4", "action": "applied", "reason": "The packet path is made absolute before the call and one test with a relative path is required."}
{"id": "R3:M5", "action": "applied", "reason": "The reads and searches of the lib search record are now listed in the trial evidence file."}
{"id": "R3:M6", "action": "applied", "reason": "Task 12 now ties the public result.md to its run folder, narrowed to the redact-masked text so that the second masking cannot fail a good pair."}
{"id": "R3:M7", "action": "applied", "reason": "The decide step prints the stop-rule reason only on a complete stage, and its criterion says so."}
{"id": "R3:M8", "action": "applied", "reason": "The repeated rating rows after an interrupted reader collect are stated as a limit, with no code."}
{"id": "R3:M9", "action": "applied", "reason": "The rebuild with no void is worded as an exception for a removed export file with no frozen file changed and no call run since a clean export check, and the Task 10 criterion names it so that it holds beside the F1 void rule."}
{"id": "R3:M10", "action": "applied", "reason": "The size line now gives the unmeasured estimate by file, keeps the three aims and 360, applies its stop rule to a file, and gives the fall-back order."}
```
