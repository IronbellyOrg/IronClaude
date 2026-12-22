# Revision 1 log

- old package: TASK-WF-designSpec-20261222-063104
- new package: TASK-WF-designSpec-20261222-071237
- old plan sha256: 87ab5f497c9a5b0bba9662b944f687c351d79e101eff7f4b27363da19f600021
- review report: .dev/reflect/pre-designSpec-20261222063558/REPORT.md
- finding_counts: {"blocking": 3, "label_high": 3, "medium": 5, "note": 3}

## Fix map

## Fix map

```fixmap-v1
{"id": "D-001", "action": "applied", "reason": "Edited the Constraints owner-decisions bullet (deleted the split-counts-as-no clause, added the three OD-2 behaviours and 'OD-2 stop (the run is not started)'), the Task 8 gate wording, and the Task 11 parenthetical to '(OD-1 no, OD-2 split)'."}
{"id": "D-002", "action": "applied", "reason": "Edited the Task 11 acceptance criteria: the `git diff --cached --name-only` criterion now allows paths under `.dev/tasks/`, and one new regression-gate criterion (five-path pytest, optional landed test files, make lint, git diff --check, make test or a named clean-origin/integration failure) was added."}
{"id": "D-003", "action": "applied", "reason": "Rewrote the Constraints 'unanswered or no answer means stop' clause, the Task 4 pair rule, the Task 7 stop sentence and the Task 11 opening sentence, and added a Gate branch criterion to Tasks 4, 7, 8, 9 (OD gate) and Tasks 5, 6, 10 (dependency gate)."}
```
