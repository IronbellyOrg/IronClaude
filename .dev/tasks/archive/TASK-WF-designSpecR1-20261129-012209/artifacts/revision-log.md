# Revision 1 log

- old package: TASK-WF-designSpecR1-20261129-002528
- new package: TASK-WF-designSpecR1-20261129-012209
- old plan sha256: 936702e3037161af6c412f698681472fb74aa74577e2625be5e5ea5c8bf2e417
- review report: .dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/REPORT.md
- finding_counts: {"blocking": 5, "label_high": 3, "medium": 6, "note": 2}

## Fix map

# Fix map (surgical repair of TASK-WF-designSpecR1-20261129-002528)

Reviser: workflow-reviser (Read, Edit, Grep, Glob). Findings repaired: the 5 Blocking findings of the second review (C-002, C-004, C-005, C-006, X-001) and, by the owner's delegate instruction, the 2 Medium findings that rest on a decision (C-003, C-007). The decisions applied are in the brief; Medium findings C-001, C-010, C-011, C-012 and Notes C-008, C-014 were left alone.

```fixmap-v1
{"id": "C-002", "action": "applied", "reason": "One test_gh_calls.py is created in Task 3 (every tools/*.py by glob, run-time argument check); Tasks 2 and 4 now point at it and the per-module grep wording is gone."}
{"id": "C-004", "action": "applied", "reason": "Task 1 saves policy-hash.txt (one line per hash with a reason); the Task 6 builder, which Tasks 8 and 11 reuse, refuses on a mismatch, and a reasoned new line is the re-freeze rule."}
{"id": "C-005", "action": "applied", "reason": "Constraint line 26 and the Task 1 acceptance now exempt margin, confusion cap and minimum coverage (O-9) as owner_value true, illustration null, with a reason."}
{"id": "C-006", "action": "applied", "reason": "Task 7 accepts issue-<N> or issue-<N>- in a cwd component, keeps the number boundary, and gains an issue-834-clean test and an issue-72 against issue-721 test."}
{"id": "X-001", "action": "applied", "reason": "Task 11 returns three accounting outputs per pull request, checks that their sum equals the acquired paths, counts files_truncated separately, and the planted-path test removes one path from all three outputs."}
{"id": "C-003", "action": "applied", "reason": "finalize moves both pending roots (interval file included), only Task 8 calls it, and Task 11 rebuilds from the first snapshot's folders into a new pending folder with no acquisition."}
{"id": "C-007", "action": "applied", "reason": "survey.json stores read time and claimed issue numbers, Task 4 scans every closed issue's comments for the marker, and the Task 5 guard fails only on fewer acquired than listed."}
```

Bytes (the reviser had no Bash, so these are character estimates): added about 4,080, deleted about 1,065; measured file size 38,224 before, 38,443+ after (see `artifacts/plan.diff`).

Follow-up edit before placement (same reviser, one Edit): `{"id": "C-002", "action": "applied", "reason": "Deleted the Task 2 acceptance line that pointed at the Task 3 test, and added nothing in its place."}` (an acceptance line of Task 2 must not rest on a file only Task 3 creates).
