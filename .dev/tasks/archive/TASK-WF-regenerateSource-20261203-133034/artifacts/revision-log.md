# Revision 3 log

- old package: TASK-WF-regenerateSource-20261203-132138
- new package: TASK-WF-regenerateSource-20261203-133034
- old plan sha256: dff8d2c25e6c2e052c73523881e603f5aae34b09e8f0f59f19b026b954f20a4f
- review report: .dev/tasks/archive/TASK-WF-regenerateSource-20261203-132138/artifacts/review-regenerate.md
- finding_counts: {"blocking": 3, "label_high": 3, "medium": 5, "note": 3}

## Fix map

## Fix map

```fixmap-v1
{"id": "S1", "action": "applied", "reason": "The insteadOf recipe is replaced by the canned-reply fetch recipe in Constraints, and Tasks 5, 8 and 9 each point at it in one clause."}
{"id": "S2", "action": "applied", "reason": "Task 8 acceptance now has a bullet for archive --as --apply through main with a failed process scan, with and without a live Orca terminal."}
{"id": "S3", "action": "applied", "reason": "Task 10 now replaces the command-file write sentence with the three-way description, updates the pinned test assertion, keeps the coordinator sentences, and adds an acceptance bullet."}
```
