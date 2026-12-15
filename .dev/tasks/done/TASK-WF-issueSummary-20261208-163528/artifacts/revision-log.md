# Revision 1 log

- old package: TASK-WF-issueSummary-20261208-160723
- new package: TASK-WF-issueSummary-20261208-163528
- old plan sha256: 5eca421d34d948d6b3cd7495528d6215410d9bd0233218c92c39ed1cc6221460
- review report: .dev/reflect/pre-issueSummary-20261208160851/REPORT.md
- finding_counts: {"blocking": 3, "label_high": 1, "medium": 4, "note": 4}

## Fix map

## Fix map

```fixmap-v1
{"id": "MF-1", "action": "applied", "reason": "The free-gate grep now matches only definitions and timing.* calls of the deleted helpers in tests/paid excluding test_harness.py, and the Task 1 acceptance criterion matches."}
{"id": "MF-2", "action": "applied", "reason": "The capture files are now conditional on C4.json (or the stopped case JSON) showing the stopping assertion, and a missing capture is read as deferred by Task 4 without a rerun."}
{"id": "MF-3", "action": "applied", "reason": "Task 4 reads the captures from the attempt folder in which C4 ran to completion, names it in u3-gate-reading.md, and its acceptance criteria say so."}
```
