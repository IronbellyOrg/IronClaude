# Revision 2 log

- old package: TASK-WF-issue1623TheCoor-20261222-173739
- new package: TASK-WF-issue1623TheCoor-20261222-175837
- old plan sha256: 832b5919bc79f84f6bb11d786c2ec283aef78ef575ab383bbb5014b542457ed0
- review report: .dev/reflect/pre-issue-1623-20261222174600/merged-review.md
- finding_counts: {"blocking": 4, "label_high": 0, "medium": 4, "note": 3}

## Fix map

## Fix map

```fixmap-v1
{"id": "B1", "action": "applied", "reason": "Task 9 body and its pinned test bullet now use the id of the worker's question message as shown by orca orchestration check as the reply --id value, and send nothing and relay the ask to the person when that id is unknown."}
{"id": "B2", "action": "applied", "reason": "Task 3 body no longer adds the 'Several questions in one selection' relay line, and the acceptance bullet that pinned it, the last bullet's 'two new lines' and the heading's 'and the relay body' were narrowed to match."}
{"id": "B3", "action": "applied", "reason": "Task 9 body and test bullet and Task 10 paragraph and test bullet now say that a fact or owner reply needs no live words and only the Decide kind waits for them."}
{"id": "B4", "action": "applied", "reason": "Task 6 owner kind now quotes the effective answer (last valid corrected event, else the answered event) with that event's channel and date, and its acceptance bullet adds a test with a later corrected event."}
```
