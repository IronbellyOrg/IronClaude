# Revision 1 log

- old package: TASK-WF-designSpecRegen1-20261222-090400
- new package: TASK-WF-designSpecRegen1-20261222-101948
- old plan sha256: bc99f1a072343b1bbc2cf0ecd33f3835c8075f6f269b18f554e4471bbf0ea21d
- review report: .dev/reflect/pre-TASK-WF-designSpecRegen1-20261222-090400-20261222090939/REPORT.md
- finding_counts: {"blocking": 5, "label_high": 0, "medium": 15, "note": 5}

## Fix map

```fixmap-v1
{"id": "N-01", "action": "applied", "reason": "Task 4 writer paragraph now has record.json carry no outcomes and a merged_outcomes(folder) built from all timing-*.json plus the collected list, Task 4 maxfail test and Task 10 baseline rule use it, and Task 6 gained an -n 2 acceptance bullet that every executed id has its real outcome."}
{"id": "N-02", "action": "applied", "reason": "Task 12 lint paragraph now ends with a check --phase job --lane lint-serial step, Task 13 asserts every recorded lane has a job-check step, and Task 10 gained a bullet that the serial record's collected list equals the tests of tests/cli/test_verify_sync_hooks.py."}
{"id": "N-03", "action": "applied", "reason": "Task 15 now defines S-04 as every id of the guard file except functions whose name starts with test_speed_, and its S-03/S-04 acceptance bullet rejects every such id."}
{"id": "N-04", "action": "applied", "reason": "Task 12 adds a workflow_dispatch boolean input baseline (default false) that appends --baseline to every check step, its Start state bullet and Task 13 assert it with triggers and branch lists unchanged, and Task 19 baseline step uses that input and states the runs do not add --durations=0 because the recorder's timing files supply per-item seconds."}
{"id": "N-05", "action": "applied", "reason": "Task 14 requires one pytest invocation per trial through an argument file or xargs -s 1000000 (with a test assertion bullet), and Task 4 makes the recorder refuse to overwrite an existing record.json with an acceptance bullet."}
```
