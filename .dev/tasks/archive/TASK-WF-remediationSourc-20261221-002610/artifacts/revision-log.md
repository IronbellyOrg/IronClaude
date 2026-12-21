# Revision 1 log

- old package: TASK-WF-remediationSourc-20261220-234135
- new package: TASK-WF-remediationSourc-20261221-002610
- old plan sha256: 51843e1a58403790018d07532e35cbe9ce014a43ad7dac0745cc3e631aaac383
- review report: .dev/reflect/pre-remediationSourc-20261220234450/REPORT.md
- finding_counts: {"blocking": 1, "label_high": 0, "medium": 6, "note": 3}

## Fix map

## Fix map

```fixmap-v1
{"id": "M1", "action": "applied", "reason": "Edited the Task 2 dependency line, the Task 2 body sentence and the Task 2 Acceptance bullets (new membership test moved to tests/pr_submit/test_pre_pr_checks.py, with Depends on: Task 1), the Task 4 closing clause (static pins now in a new tests/pr_submit/test_pr_open_check.py), and the Task 7 opening words (Create changed to Append to), so no task edits test_conflicts_core.py or test_conflict_sync_protocol.py."}
```
