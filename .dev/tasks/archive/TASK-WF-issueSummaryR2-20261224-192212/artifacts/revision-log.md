# Revision 2 log

- old package: TASK-WF-issueSummaryR2-20261224-191941
- new package: TASK-WF-issueSummaryR2-20261224-192212
- old plan sha256: fddd14a29d323dd8889d493fb905ff83d8a371f17ea774165c5d677c2df548e5
- review report: .dev/reflect/pre-issue-1717-r2-20261224193000/rereview-3.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 12, "note": 1}
- route: medium

## Fix map

## Fix map

```fixmap-v1
{"id": "R1:F1", "action": "applied", "reason": "The constraint now requires the approval request to name the exception and to say that refusing it sends the plan back for work that closes it."}
{"id": "R2:M2", "action": "applied", "reason": "Task 1 now names the three failing test files with their lines and says the two gateway saved results are recorded again."}
{"id": "R2:M3", "action": "applied", "reason": "Task 1 now says a direct resolve_slot call with only already-seated, non-repeatable models raises ExclusionExhausted, which resolve turns into the stop message, and names the test lines that change."}
{"id": "R2:M4", "action": "applied", "reason": "Task 3 now reuses case_audit.READER_MODEL and says to change the assertion at test_decide_arm.py line 354."}
{"id": "R2:M5", "action": "applied", "reason": "The Task 2 test command and the full suite run now use env -u T2ProxyKey."}
{"id": "R2:M6", "action": "applied", "reason": "Task 2 now requires the pool-too-small message to say that GLM slots are not counted."}
{"id": "R2:M7", "action": "applied", "reason": "The known limits now say every real swarm run leaves GLM slots out."}
```
