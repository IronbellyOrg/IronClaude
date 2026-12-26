# Revision 2 log

- old package: TASK-WF-buildPart03OfThe-20261226-043628
- new package: TASK-WF-buildPart03OfThe-20261226-044505
- old plan sha256: 8b1563ae64c98ab95b1209ef860b1cb85083fd0e1ca7db0874974ed959ae9e0d
- review report: .dev/reflect/rereview-buildPart03OfThe-20261226044500/REPORT.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 6, "note": 0}
- changed sections: Constraints, Task 1, Task 2, Task 4
- route: medium

## Fix map

## Fix map

```fixmap-v1
{"id": "R1:F1", "action": "applied", "reason": "The Constraints bullet on departures from the design (line 27) now names judging a held side at the end of a run before the other side is final."}
{"id": "R1:F2", "action": "applied", "reason": "The evidence command in the Constraints (line 31) now passes the candidate's own package id as owner."}
{"id": "R2:M4", "action": "applied", "reason": "The description of `reachable` (line 111) now holds the z and r counts with the two-part condition, and the Task 2 acceptance criteria hold the two tests (line 137)."}
{"id": "R2:M5", "action": "applied", "reason": "`added.chars` is now a field read for the report only (line 28), a run-row value that can read `not recorded` (line 187) and a Task 4 test (line 206)."}
{"id": "R2:M6", "action": "applied", "reason": "The report figure in Task 4 (line 193) is now the median of the per-pair ratios, with the finding's numbers as a test (line 210)."}
{"id": "R2:M7", "action": "applied", "reason": "The refusals of `pairs` in Task 1 (line 57) now include an absent or non-text `reason`, with checks for absent and null (line 82)."}
```
