# Revision 2 log

- old package: TASK-WF-hookCommands-20261227-134329
- new package: TASK-WF-hookCommands-20261227-134621
- old plan sha256: 601a4b64822ecb0bddd6cd2e4250919dab77dd64d761e8eca65c082543bc3e01
- review report: .dev/reflect/pre-hookCommands-r2/review.md
- finding_counts: {"blocking": 2, "label_high": 0, "medium": 4, "note": 0}
- changed sections: Task 1, Task 2

## Fix map

```fixmap-v1
{"id": "B1", "action": "applied", "reason": "Task 2: a scored change needs the hook in both the commit and its first parent."}
{"id": "B2", "action": "applied", "reason": "Task 1: missing names added to the patterns, with a test."}
```
