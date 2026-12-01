# Revision 2 log

- old package: TASK-WF-estimatorPlanSou-20261201-010852
- new package: TASK-WF-estimatorPlanSou-20261201-013246
- old plan sha256: 8e4e3cbb97e8a16aa6f234cc8ee2476799924e7364fc56549247364ad90575a0
- review report: .dev/reflect/pre-TASK-WF-estimatorPlanSou-20261201-010852-20261201012000/REPORT.md
- finding_counts: {"blocking": 4, "label_high": 2, "medium": 6, "note": 5}

## Fix map

# Fix map (workflow-reviser, cycle 1)

```fixmap-v1
{"id": "B1", "action": "applied", "reason": "Task 2 creates .dev/estimation/tools/conftest.py putting the repository root on sys.path, with an alone-run acceptance bullet; Tasks 3 and 4 refer to it."}
{"id": "B2", "action": "applied", "reason": "Task 4 no longer runs scope_check.py; scope_check.py and test_scope_check.py stay unchanged and the latter passes in the folder run; test_rebuild.py removed."}
{"id": "B3", "action": "applied", "reason": "Task 9 compares the 50 records with a subsystems.paths list and tests the 5 no-linked-pr records separately."}
{"id": "B4", "action": "applied", "reason": "Task 6 writes Phases and Shadow records in final text, Tasks 17 and 18 leave refs/estimate.md alone, Task 7 ships the table and tests its shipped hashes (FR-67), Task 18 re-checks it."}
{"id": "OWNER", "action": "applied", "reason": "Task 1 writes and tests a committed raw-manifest.json (path, size, sha256) while raw/ stays ignored; Constraints say the manifest is committed."}
```
