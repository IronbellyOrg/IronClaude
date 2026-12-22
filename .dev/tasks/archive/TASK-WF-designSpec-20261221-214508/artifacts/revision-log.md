# Revision 2 log

- old package: TASK-WF-designSpec-20261221-210348
- new package: TASK-WF-designSpec-20261221-214508
- old plan sha256: 52d4ddb63293cff441e76d85031bdc976a3df9cfb62b83594ca3ae02d264d7b7
- review report: .dev/reflect/pre-designSpec-20261221210928/REPORT.md
- finding_counts: {"blocking": 5, "label_high": 0, "medium": 8, "note": 6}

## Fix map

## Fix map

```fixmap-v1
{"id": "F1", "action": "applied", "reason": "Task 4: added the row-to-source mapping (pr:, inbox:, else workers via obs.complete), moved the workers marker to _seed and old-file load, and added empty-old-baseline and workers-only-old-baseline tests in its acceptance criteria."}
{"id": "F2", "action": "applied", "reason": "Task 5 'Where the record lives': added the paragraph naming _accept and deliver in pending.py with the limited carry-over of held_at and joined_at records, plus two delivery-level tests in the tests paragraph."}
{"id": "F3", "action": "applied", "reason": "Task 7: the 'leaves both files as they are' sentence now reads never deleted and never reset to a clean value with the counters allowed to rise, and the acceptance test is pinned on that wording with planted state."}
{"id": "F4", "action": "applied", "reason": "Task 5 fixture search widened to all of tests/coord_watch and tests/engine with the four named files, sort test added to the moved list, Task 5 run command widened to tests/engine, Task 6 ordering claim and Task 8 status claim changed to 'after the Task 5 fixture moves'."}
{"id": "F5", "action": "applied", "reason": "Task 5 now adds pr_new, pr_gone and inbox_new to KIND_ORDER as urgent kinds, and the KIND_ORDER sentences in Task 11 and Task 12 now say the kinds already exist and are not added again."}
```
