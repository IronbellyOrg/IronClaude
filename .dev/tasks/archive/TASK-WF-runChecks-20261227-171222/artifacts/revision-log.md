# Revision 2 log

- old package: TASK-WF-runChecks-20261227-170834
- new package: TASK-WF-runChecks-20261227-171222
- old plan sha256: dc517e6620203225b9f60b7883f28351b0005bbf037a8778fb3b3f4426037848
- review report: .dev/reflect/pre-runChecks-r2/review.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 7, "note": 1}
- changed sections: Task 2, Task 3, Task 4
- route: medium

## Fix map

## Fix map

```fixmap-v1
{"id": "R1:M1", "action": "applied", "reason": "A failed call is now charged the higher of 0.25 USD and any reported cost, and the results file says how many charges are estimates."}
{"id": "R1:M2", "action": "applied", "reason": "Missing token counts on a failed call are now saved as null instead of 0."}
{"id": "R1:M3", "action": "applied", "reason": "The caller now removes the exact gateway token from its error text before raising."}
{"id": "R2:F3", "action": "applied", "reason": "A reading step that stops partway still writes the file that scoring reads, no reply file is deleted, and the one rerun is named as round 2."}
{"id": "R2:F4", "action": "applied", "reason": "Both checks are now run and their calls counted together before the first paid call."}
{"id": "R2:F5", "action": "applied", "reason": "The hook check will store the refused command and its message as two separate redacted fields, added before the freeze."}
{"id": "R2:F6", "action": "applied", "reason": "Code and control items are now committed before the freeze, and only the two freeze files are committed after it."}
```
