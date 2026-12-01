# Revision 1 log

- old package: TASK-WF-remediationSourc-20261201-051840
- new package: TASK-WF-remediationSourc-20261201-063716
- old plan sha256: 7fb81c45d856dc74d7877bff052957e6f60bf1a800468c29330b9cfd7ad335ad
- review report: .dev/reflect/pre-remediationSourc-20261201052421/REPORT.md
- finding_counts: {"blocking": 3, "label_high": 0, "medium": 3, "note": 6}

## Fix map

## Fix map

```fixmap-v1
{"id": "B1", "action": "applied", "reason": "Branch (a) is recorded as a Constraints bullet, and Task 4 now replaces the pinned line 616 row in tests/skills/test_worker_contract.py, runs that test, and lists the file as changed."}
{"id": "B2", "action": "applied", "reason": "The Task 8 gates bullet now requires each gate to pass, logs a failure not caused by this change next to the same failure on the earlier commit and stops for the owner, and requires a failure caused by this change to be fixed."}
{"id": "B3", "action": "applied", "reason": "A mypy baseline before any test edit (Task 1) and a mypy run in the Task 8 gate list, with an acceptance bullet that allows no new error beyond the baseline."}
```
