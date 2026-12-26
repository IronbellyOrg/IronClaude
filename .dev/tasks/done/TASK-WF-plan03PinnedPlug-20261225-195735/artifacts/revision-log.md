# Revision 2 log

- old package: TASK-WF-plan03PinnedPlug-20261225-195407
- new package: TASK-WF-plan03PinnedPlug-20261225-195735
- old plan sha256: 5a900975b60b9dd01001f7b9f3be1449fe045adedb2c553398ac29b912121747
- review report: .dev/tasks/archive/TASK-WF-plan03PinnedPlug-20261225-195407/artifacts/reflect-2/REPORT.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 6, "note": 0}
- route: medium

## Fix map

# Fix map of the Medium pass (reviser: workflow-reviser, pass_kind: medium)

Bytes added and deleted per finding: R2:M1 497 and 45; R2:M2 372 and 0; R2:M3 511 and 33; R2:M4 342 and 0; R2:M5 141 and 0; R2:M6 61 and 31.

After the pass the coordinator ran the three affected test files once with the new command prefix (an empty temporary home, the three folder overrides unset) on the unchanged code: 268 passed.

## Fix map

```fixmap-v1
{"id": "R2:M1", "action": "applied", "reason": "The pull request line now states that the by-hand run is not acceptance check 4 and what must happen before the sub-issue closes, and Task 6 calls its logs this build's evidence only."}
{"id": "R2:M2", "action": "applied", "reason": "The pull request line now asks whoever runs check 4 to record the installed commit and the message of a second install, and to report any mismatch."}
{"id": "R2:M3", "action": "applied", "reason": "The isolation constraint now gives the command prefix that sets a temporary home and unsets the folder overrides before the code loads, and the Task 6 by-hand run points to it."}
{"id": "R2:M4", "action": "applied", "reason": "The pull request line now names the two documents that will be out of date and says this change answers open question C3."}
{"id": "R2:M5", "action": "applied", "reason": "The pull request line now names the two earlier safety test files that are run again."}
{"id": "R2:M6", "action": "applied", "reason": "Task 6 now places the by-hand settings file at .claude/settings.json inside the temporary folder."}
```
