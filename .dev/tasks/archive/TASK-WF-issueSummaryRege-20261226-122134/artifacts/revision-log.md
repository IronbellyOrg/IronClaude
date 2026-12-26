# Revision 1 log

- old package: TASK-WF-issueSummaryRege-20261226-110426
- new package: TASK-WF-issueSummaryRege-20261226-122134
- old plan sha256: dd5ca39c329a4037151f8e989f8192d6f4215a7afc9e219cbe6ea28f41942697
- review report: .dev/reflect/pre-issueSummaryRege-20261226111055/REPORT.md
- finding_counts: {"blocking": 6, "label_high": 0, "medium": 0, "note": 1}
- changed sections: Constraints, Task 1, Task 2, Task 3, Task 4

## Fix map

## Fix map

```fixmap-v1
{"id": "M1", "action": "applied", "reason": "Changed the Task 2 capture-group sentence, the pattern block, all five 'What each part does' bullets (one edit that also serves M2, M3, M6), the Constraints short-value rule (also M3) and added the Task 1 'Quote characters' test bullet, with the pattern edit also serving M2, M3, M4 and M6."}
{"id": "M2", "action": "applied", "reason": "Added the Constraints 'Known limits' bullet (also M3), rewrote 'Accepted over-removal' (also M3), extended the test-source-line rule, added the Task 1 'What stands next to an unquoted value', 'Known limits' and 'Accepted over-removal' bullets, and extended the unchanged-text list (also M3) and the already-passing acceptance line (also M6)."}
{"id": "M3", "action": "applied", "reason": "Added the Task 1 'Signs after a colon' test bullet, while the colon-shape pattern, its explanation and the short-value rule are in the hunks counted under M1."}
{"id": "M4", "action": "applied", "reason": "Changed the Constraints trial-record bullet, added the Task 1 'A text cut in part today' bullet, rewrote the 'Long lines' bullet, the _find_spans bullet (also M6) and the allowed-imports sentence, and added the t2-trial.md acceptance line in Task 2."}
{"id": "M5", "action": "applied", "reason": "Replaced the first sentence of the Task 3 test_review_handoff_accept.py bullet with three cases, each on a freshly prepared run."}
{"id": "M6", "action": "applied", "reason": "Rewrote the Constraints marker rule, added the Task 1 'Markers' test bullet, replaced the Task 4 brief sentence and widened its explanation sentence, with the pattern and _find_spans parts in hunks counted under M1 and M4."}
```
