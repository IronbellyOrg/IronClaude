# Revision 2 log

- old package: TASK-WF-designSpecR1-20261129-012209
- new package: TASK-WF-designSpecR1-20261129-013127
- old plan sha256: 492dbcbea20b5c39b383d584fcd30acd9022880a1d437ec911832b1633c19fbf
- review report: /tmp/r721_rereview1_full.md
- finding_counts: {"blocking": 2, "label_high": 0, "medium": 3, "note": 0}

## Fix map

# Fix map (surgical repair, cycle 2, of TASK-WF-designSpecR1-20261129-012209)

Reviser: workflow-reviser (Read, Edit, Grep, Glob). Findings repaired: the 2 Blocking findings of the re-review (N-1, N-2) and, by the owner's delegate instruction, the 2 Medium findings that rest on a decision (N-3, N-4). N-5 (no failing control case in the gh-call test) was left alone.

```fixmap-v1
{"id": "N-1", "action": "applied", "reason": "Task 2, Task 6, Task 11 body and acceptance, and Task 14 now say Tasks 8 and 11 call finalize and the Task 11 snapshot has its own identifier."}
{"id": "N-2", "action": "applied", "reason": "The list and read time are committed for public repositories only; non-public ones go to survey-local.json, and Task 3, the Task 5 guard and tests, and Task 11's input agree."}
{"id": "N-3", "action": "applied", "reason": "The list holds closed claimed issues only, and the guard compares issue numbers per repository, failing on a listed number that was not acquired."}
{"id": "N-4", "action": "applied", "reason": "Task 14 allows .dev/estimation/, so the hash file moved to .dev/estimation/policy-hash.txt and Task 6 gained the different-hash-line test."}
```

Bytes (hand-counted by the reviser, no shell): added about 2,015, deleted about 679.
