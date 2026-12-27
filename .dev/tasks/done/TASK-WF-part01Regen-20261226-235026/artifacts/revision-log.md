# Revision 4 log

- old package: TASK-WF-part01Regen-20261226-234308
- new package: TASK-WF-part01Regen-20261226-235026
- old plan sha256: da66d8592c5b94b9ea2adc580e21b2000110c4e59db976646b6c84fd28e2b3fa
- review report: .dev/reflect/rereview-TASK-WF-part01Regen-20261226-234308/review-4.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 9, "note": 0}
- changed sections: Constraints, Task 1, Task 2, Task 6, Task 7, Task 8, Task 10
- route: medium

## Fix map

| Status | Result |
|---|---|
| DONE | Applied all nine Medium findings to the copy of the plan, one exact edit at a time. No other file was changed. |
| DONE | Tried to send this to the lead session with a message. The launch guard hook blocked it (this session may not message other agents), so I did not retry and am returning it here. |
| NEXT | The lead runs the final review on the copy. I have not graded my own edits. |

The edited copy is `/tmp/sc-workflow-revise.079hpghk/TASK-WF-part01Regen-20261226-235026/TASK-WF-part01Regen-20261226-235026.md`.

I counted the bytes by hand from the edit text; no tool measured them.

| Finding | Added | Deleted | What changed |
|---|---|---|---|
| G1 | 140 | 0 | The staging rule now names its one exception. |
| G2 | 137 | 0 | New staging check for a run stopped after the index rows were written. |
| F3 | 165 | 242 | With three or more packed items, file count and bytes must be lower. |
| N8 | 278 | 34 | The rerun promise is narrower, and there is a way to finish a run stopped during removal. |
| N9 | 123 | 0 | The tests-before record is not rewritten on restart. |
| N10 | 86 | 0 | Tests now check the reported file and line. |
| N11 | 115 | 0 | A string naming only a top folder keeps nothing in the clean-up. |
| N12 | 36 | 0 | The clean-up summary file now has a byte limit. |
| N13 | 359 | 0 | The reference search also reads the freshly fetched shared branch, with one new check. |

Limits:
- The new shared-branch search (N13) covers full paths and path endings only, not bare file names or frozen study records.
- The N11 and N12 changes have no new test.
- I did not check whether a worker's launch rules allow the `git restore` step added for N8.

## Fix map

```fixmap-v1
{"id": "G1", "action": "applied", "reason": "The exact-staging rule now states the one exception that Task 2 and its checks require."}
{"id": "G2", "action": "applied", "reason": "Task 2 now has the same staging check for a run stopped after the rows were written and before removal."}
{"id": "F3", "action": "applied", "reason": "Lower file count and bytes are now required when three or more items were packed, and an explanation is allowed only below that."}
{"id": "N8", "action": "applied", "reason": "The rerun promise now covers only runs stopped before any removal, and Task 6 says how to bring back removed files and run again."}
{"id": "N9", "action": "applied", "reason": "A Constraints line now keeps an existing tests-before record when its task is restarted."}
{"id": "N10", "action": "applied", "reason": "The keep-list tests now check the reported file and line."}
{"id": "N11", "action": "applied", "reason": "The clean-up folder rule now says that a collected string naming only .dev or a first-level folder keeps nothing."}
{"id": "N12", "action": "applied", "reason": "The clean-up summary file now has the 200,000 byte limit beside its line limit."}
{"id": "N13", "action": "applied", "reason": "The reference search now also reads tracked files on the freshly fetched shared branch, with one acceptance check."}
```
