# Revision 3 log

- old package: TASK-WF-issue1623TheCoor-20261222-175837
- new package: TASK-WF-issue1623TheCoor-20261222-180357
- old plan sha256: a3b37d5842200df2cc2190c4f5731e606a3f9ff1be24cb5bb340dc6386ff568c
- review report: .dev/reflect/rereview-issue-1623-20261222/review-3.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 4, "note": 2}
- route: medium

## Fix map

## Fix map

```fixmap-v1
{"id": "R2:MD1", "action": "applied", "reason": "Task 10 paragraph now says a Decide answer is a recommendation and the ask stays open, so the S14 never-covered-by-an-earlier-grant sentence is unchanged."}
{"id": "R2:MD2", "action": "applied", "reason": "The live-gate bullet now states that shadow-phase asks are recorded as decided, so build refuses them as already_decided, a later route --live is an event_conflict, and only later-seen asks can be answered."}
{"id": "R2:MD3", "action": "applied", "reason": "The Task 8 sent acceptance now lists the --since omitted, older-than-since, later escalate, inclusive boundary and Decide-record-time cases as clauses."}
{"id": "R2:MD4", "action": "applied", "reason": "The reserved_action rule and Task 5 now match on word stems, and the Task 5 tests must cover merging, deleted, pushed, published and granted in the question, a label and an effect."}
```
