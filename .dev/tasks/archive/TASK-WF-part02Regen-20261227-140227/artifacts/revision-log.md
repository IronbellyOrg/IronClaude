# Revision 1 log

- old package: TASK-WF-part02Regen-20261227-135911
- new package: TASK-WF-part02Regen-20261227-140227
- old plan sha256: c890fc6e8bc8cb6ffdcd877195380b040bec2a6a7bec7a3269bb8d0165903d7d
- review report: .dev/reflect/rereview-TASK-WF-part02Regen-20261227-135911/REPORT.md
- finding_counts: {"blocking": 3, "label_high": 0, "medium": 5, "note": 0}
- changed sections: Task 1, Task 2, Task 4

## Fix map

## Fix map

```fixmap-v1
{"id": "F1", "action": "applied", "reason": "Task 2, line 57, nested-checkout sentence: added the state where everything is pushed but at another commit than recorded to the states in which .dev no longer counts as another checkout."}
{"id": "F2", "action": "applied", "reason": "Task 1, line 40, removal case: added deleting the parent modules folder only if empty, then an unforced git worktree remove; Task 2, line 57, fallback sentence: allowed exactly those two deletions, after the bundle was verified or when the state read shows nothing to save."}
{"id": "F3", "action": "applied", "reason": "Task 4, line 92, ignore-rule sentences: only rules starting with .dev/ or !.dev/ today are rewritten with a leading slash and all others, such as secrets/ and private/, are copied unchanged; Task 4, line 99, acceptance check: added that issues/1/secrets/x and issues/1/private/x are ignored."}
```

