# Revision 2 log

- old package: TASK-WF-regenerateSource-20261225-042104
- new package: TASK-WF-regenerateSource-20261225-043030
- old plan sha256: 32c8322eaaa51dfd6b62e6dc00c2d17a4d098cd917aeef32601b40f1d8e9f522
- review report: .dev/reflect/pre-regenerateSource-20261225042104-r3/REPORT.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 12, "note": 4}
- route: medium

## Fix map

## Fix map

```fixmap-v1
{"id": "R2:F7", "action": "applied", "reason": "Task 1's 'existing text stays unchanged' sentence now narrows the old state-files claim, and Task 6's opening-paragraph sentence also narrows it and adds exit code 6."}
{"id": "R2:F8", "action": "applied", "reason": "Task 4's 'Holding both' step now reads the branch again and returns wrong-branch, with a matching test case."}
{"id": "R2:F9", "action": "applied", "reason": "Task 4's test list gains a case for an unstaged local deletion that records the observed git result."}
{"id": "R2:F10", "action": "applied", "reason": "Task 1's limits sentence is corrected, and Task 1 and Task 4 now release the run-ledger lock before the start check, with a matching test case."}
{"id": "R2:F11", "action": "applied", "reason": "Task 1's branch-status bullet now lists FETCH_HEAD, downloaded objects and the conditional remote-tracking reference update."}
{"id": "R2:F12", "action": "applied", "reason": "Task 2 now reports a timed-out fetch as fetch-failed with a test, and Task 5's exit-3 sentence excludes the fetch."}
```
