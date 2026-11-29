# Revision 1 log

- old package: TASK-WF-remediationSourc-20261128-222728
- new package: TASK-WF-remediationSourc-20261129-002119
- old plan sha256: 652f00895ce5ead2f1741f36a68c9f4de6565532b90ce722904fd0eb3ec0f2bc
- review report: .dev/reflect/pre-TASK-WF-remediationSourc-20261128-222728-20261128223057/REPORT.md
- finding_counts: {"blocking": 3, "label_high": 0, "medium": 3, "note": 4}

## Fix map

## Fix map

```fixmap-v1
{"id": "M-1", "action": "applied", "reason": "Constraints line 25 now points to a new final Phase 5 / Task 6 that dispatches and records the 30 CI runs per R-1, and the issue 352 sentence is kept."}
{"id": "M-2", "action": "applied", "reason": "Task 4 now appends the five tuning variables to the tag-file fixture's delete tuple and requires the four named tests to pass with them exported, saving the before-edit failing list in t5-whole-files.log."}
{"id": "M-3", "action": "applied", "reason": "The 'only if make lint requires it' condition is replaced by named uvx ruff@0.15.20 format steps in Tasks 1, 3 and 4, plus a Task 5 format --check src/ tests/ criterion that records the ruff version."}
```
