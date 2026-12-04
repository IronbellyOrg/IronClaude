# Revision 2 log

- old package: TASK-WF-issueSummary-20261204-061559
- new package: TASK-WF-issueSummary-20261204-064938
- old plan sha256: 8f0f5b4a3f21b579c67432acbdcd2a4c4524e59e729d0349476de923ba32aef4
- review report: /home/coder/workspaces/worktrees/IronClaude/issue-954/.dev/reflect/pre-issueSummary-20261204061920/REPORT.md
- finding_counts: {"blocking": 3, "label_high": 3, "medium": 5, "note": 17}

## Fix map

## Fix map

```fixmap-v1
{"id": "B1", "action": "applied", "reason": "Task 5's acceptance now names the Task 6 text as the exception to `read (kept copy)`, and Task 6 says it updates the Task 5 and Task 8 tests that build an Orca row with no dispatch_ended."}
{"id": "B2", "action": "applied", "reason": "The second-Run decision is listed in the Constraints, and Task 10 and its acceptance now use a dispatch admitted after Tasks 1 to 9 on the bound Run, with the executor never creating a Run and stopping blocked until the owner decides in chat."}
{"id": "B3", "action": "applied", "reason": "Task 7 now says a guard-refused row has no contract so no kept copy is read for it, and its last test is replaced by the guard-refused-with-no-contract case and the kept blocked copy classified blocked_contract (waiting) by rule 1."}
```
