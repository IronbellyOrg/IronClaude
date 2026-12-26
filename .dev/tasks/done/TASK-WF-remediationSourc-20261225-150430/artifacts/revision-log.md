# Revision 2 log

- old package: TASK-WF-remediationSourc-20261225-145836
- new package: TASK-WF-remediationSourc-20261225-150430
- old plan sha256: 92f01cce863070992e5202b72f7fb672b84ace6761b5547a6e63eff9bdf5c54d
- review report: .dev/reflect/pre-TASK-WF-remediationSourc-20261225-141708-20261225142256/rereview/review-2.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 3, "note": 1}
- route: medium

## Fix map

pass_kind: medium

Reviser: workflow-reviser (observed model claude-sonnet-5-6). Bytes added and deleted, counted by hand by the reviser: R2:M3 212 added, 0 deleted; R2:M4 63 added, 0 deleted; R2:M5 158 added, 0 deleted.

## Fix map

```fixmap-v1
{"id": "R2:M3", "action": "applied", "reason": "Task 2 now runs every swapped blocked row as both the bare and the path form under distinct keys, and its acceptance check says so."}
{"id": "R2:M4", "action": "applied", "reason": "Task 6 now depends on Tasks 4 and 5, with the reason stated in its acceptance check."}
{"id": "R2:M5", "action": "applied", "reason": "Task 7 and its acceptance check now include the out-of-date statements near lines 84, 1494, 1698, 2021 and 2033, leaving dated probe records as history."}
```
