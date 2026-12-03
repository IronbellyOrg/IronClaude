# Revision 3 log

- old package: TASK-WF-finishIssue721Th-20261203-202429
- new package: TASK-WF-finishIssue721Th-20261203-205450
- old plan sha256: 8bae75cca07df2bc006fbd08b8b5f82f405a210cdfea50f87fa72998924cf77c
- review report: .dev/reflect/revise-TASK-WF-finishIssue721Th-20261203-202429-20261203/REPORT.md
- finding_counts: {"blocking": 2, "label_high": 0, "medium": 0, "note": 0}

## Fix map

```fixmap-v1
F1: applied - E1 replaced the refused rebuild command with the recorded refusal and a fresh-build script spec, and E2 changed the refusal-stop paragraph to a script-failure stop plus an appended "Fresh build" evidence section.
F2: applied - E3 replaced the unpassable input_snapshot check with policy_sha256 and registry_sha256 checks, and E4 added the requirement that the evidence file still begins with its refusal record.
```
