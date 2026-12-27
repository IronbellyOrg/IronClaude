# Revision 2 log

- old package: TASK-WF-ruleCheck-20261227-074647
- new package: TASK-WF-ruleCheck-20261227-080425
- old plan sha256: 1c7f54f98f643962675259da71978aef8bf1949951614a6877c30af0f3126c71
- review report: .dev/reflect/rereview-ruleCheck-20261227075300/card.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 5, "note": 6}
- changed sections: Task 2, Task 3, Task 4
- route: medium

## Fix map

```fixmap-v1
{"id": "F3", "action": "applied", "reason": "Task 4: a change to a listed file means a new freeze record and new hashes."}
{"id": "F4", "action": "applied", "reason": "Task 4: the experiment plan and scorer copies are listed as not frozen."}
{"id": "F5", "action": "applied", "reason": "Task 2: only a non-zero count on one side fails a model."}
{"id": "N1", "action": "applied", "reason": "Task 3: both sums, the reasons and any refused file are recorded."}
{"id": "N2", "action": "applied", "reason": "Task 4: a criterion records the stop condition per session."}
```
