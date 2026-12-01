# Revision 3 log

- old package: TASK-WF-designSpecR1-20261129-013127
- new package: TASK-WF-designSpecR1-20261129-030501
- old plan sha256: 904a89a021adf6253c0e88fecc25b4002019ca1961b9755cdd66534e472dee0d
- review report: .dev/tasks/archive/TASK-WF-designSpecR1-20261129-013127/artifacts/re-review-2.md
- finding_counts: {"blocking": 1, "label_high": 0, "medium": 1, "note": 2}

## Fix map

# Fix map (surgical repair, cycle 3, of TASK-WF-designSpecR1-20261129-013127)

Reviser: workflow-reviser (Read, Edit, Grep, Glob). Findings repaired, on the owner's approval (Clay): M-1 (Blocking, Safety) and M-2 (Medium). M-3, M-4, N-4, N-5 and the older Medium findings were left alone.

```fixmap-v1
{"id": "M-1", "action": "applied", "reason": "Task 11 per-claim rows are now for public repositories only, a non-public repository gets counts only in the committed file and its rows go to local/evidence/registry-per-claim-local.md, the acceptance line is narrowed, a fixture test is added, and Task 13's exclusions line is narrowed to counts per reason."}
{"id": "M-2", "action": "applied", "reason": "Task 5's guard now reads survey.json and survey-local.json from 'the input folder of the build' (pending/ and local/pending/ for the first build, the first snapshot's folders for the Task 11 rebuild), Task 11 points at that term, and an acceptance check for the rebuild guard is added."}
```

Bytes (hand-counted by the reviser, no shell): added about 1,059, deleted about 53.
