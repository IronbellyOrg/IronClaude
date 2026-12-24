# Revision 1 log

- old package: TASK-WF-issueSummary-20261224-050910
- new package: TASK-WF-issueSummary-20261224-053129
- old plan sha256: 78f31dfe7327cd1f46b717bc703f38a425da645b7cfd0fff8625f9bbeb955e41
- review report: .dev/reflect/pre-TASK-WF-issueSummary-20261224-050910/REPORT.md
- finding_counts: {"blocking": 3, "label_high": 2, "medium": 3, "note": 2}

## Fix map

## Fix map

```fixmap-v1
{"id": "F1", "action": "applied", "reason": "F1: in the two opening paragraphs of Task 1, the cursor pattern and page limit are now defined in engine/orca.py, engine/allowlist.py imports them, and orca.py is stated never to contain the word \"allowlist\"."}
{"id": "F2", "action": "applied", "reason": "F2: in Task 2, the relay.py paragraph now starts a later page only while the pages so far took under the new 10-second constant RUN_PAGES_WINDOW_S, and a new acceptance bullet after the NO_TIME one adds the slow-first-page test and puts the constant into the worst-case guard test."}
{"id": "F3", "action": "applied", "reason": "F3: in Task 4, the finish_attempt sentence and the second acceptance bullet now let only a degraded attempt start degraded_since (failed, interrupted and running keep it, success clears it), and the Task 4 title and the Goal line were reworded to match."}
```
