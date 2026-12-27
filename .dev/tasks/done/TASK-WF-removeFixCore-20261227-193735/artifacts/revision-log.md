# Revision 2 log

- old package: TASK-WF-removeFixCore-20261227-193057
- new package: TASK-WF-removeFixCore-20261227-193735
- old plan sha256: b230e987d78c34ca13e46dbb241695b4f75448fae73827c588cbc0d2625b1997
- review report: /home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/reflect/pre-removeFixCore-r4/coordinator.md
- finding_counts: {"blocking": 1, "label_high": 0, "medium": 4, "note": 3}
- changed sections: Task 1, Task 2

## Fix map

## Fix map

F1 was applied by the restricted reviser (marked (C1) in the plan). F2 to F8 are not blocking; the worker added them to the copy by hand, because the coordinator asked for F2 to F4 and did not object to F5 to F8.

```fixmap-v1
{"id": "F1", "action": "applied", "reason": "Each pytest call gets its own new empty HOME and TMPDIR, with a marker-file test."}
```
