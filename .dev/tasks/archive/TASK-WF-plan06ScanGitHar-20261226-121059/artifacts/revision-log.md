# Revision 4 log

- old package: TASK-WF-plan06ScanGitHar-20261226-115247
- new package: TASK-WF-plan06ScanGitHar-20261226-121059
- old plan sha256: f5878c551575669795ee5eecef98a029dc5605b2d5d2f2ae748187a76e1692d0
- review report: .dev/reflect/pre-TASK-WF-plan06ScanGitHar-20261226-115247-final/REPORT.md
- finding_counts: {"blocking": 1, "label_high": 0, "medium": 6, "note": 0}
- changed sections: Task 1, Task 2

## Fix map

Reviser output (agent reviser-c4, pass_kind: blocking, id H1), copied from its reply.

Size: 48,240 bytes before, 48,669 after (429 more).

| Finding | Where | Bytes added | Bytes deleted |
|---|---|---|---|
| H1 | line 40, cost sentence | 79 | 70 |
| H1 | line 72, settings rules | 339 | 0 |
| H1 | line 85, test cases | 81 | 0 |
| H1 total | | 499 | 70 |

## Fix map

```fixmap-v1
{"id": "H1", "action": "applied", "reason": "Line 40 (cost bracket now covers every setting the call reads), line 72 (version read with --type=int and compared only as git prints it, switch read with --type=bool, rejected value is not checked) and line 85 (Task 2 test cases abc, 1k and maybe) were edited."}
```
