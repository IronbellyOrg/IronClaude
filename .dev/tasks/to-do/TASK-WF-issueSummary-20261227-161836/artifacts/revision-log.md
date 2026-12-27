# Revision 2 log

- old package: TASK-WF-issueSummary-20261227-161541
- new package: TASK-WF-issueSummary-20261227-161836
- old plan sha256: 56503b424e161be3bc2d56bf4948c8d6d3ceca536287fd2a21abbf20f6c9afe0
- review report: .dev/reflect/re-issueSummary-2/REPORT.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 9, "note": 2}
- changed sections: Constraints, Task 1, Task 3, Task 4, Task 7, Task 8, Task 10, Task 12
- route: medium

## Fix map

## Fix map

```fixmap-v1
{"id": "R2:M1", "action": "applied", "reason": "Tasks 4, 7, 10 and 12 run the named test folders, with tests/vcs added in Task 12."}
{"id": "R2:M2", "action": "applied", "reason": "Task 4 checks staged files outside .dev/ before the commit."}
{"id": "R2:M3", "action": "applied", "reason": "The delivery constraint opens each part's pull request after its implement run."}
{"id": "R2:M4", "action": "applied", "reason": "Each fixed line in the pull request body names its commit id."}
{"id": "R2:M5", "action": "applied", "reason": "Task 3 includes commands/cleanup-audit.md."}
{"id": "R2:M6", "action": "applied", "reason": "Task 1's criteria add the other path faults."}
{"id": "R2:M7", "action": "applied", "reason": "Task 1 matches folder rules at the top of the target."}
{"id": "R2:M8", "action": "applied", "reason": "Task 8's refusal sentence goes to standard error."}
{"id": "R2:M9", "action": "applied", "reason": "The implement request names the part's task numbers."}
```
