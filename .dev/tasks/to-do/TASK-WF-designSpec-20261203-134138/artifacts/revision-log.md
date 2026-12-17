# Revision 4 log

- old package: TASK-WF-designSpec-20261203-133402
- new package: TASK-WF-designSpec-20261203-134138
- old plan sha256: 2c4df8736bf346c61b0593f0ba1f17b934062ae5bcaa29882188fe1ab8b5df67
- review report: /tmp/wf706_rereview_report.md
- finding_counts: {"blocking": 1, "label_high": 0, "medium": 1, "note": 2}

## Fix map

```fixmap-v1
{"id": "N1", "action": "applied", "reason": "Task 8 now migrates the exact-key golden test in tests/sweep/test_cli_contract.py (_ROW gains detail, _WORKTREE gains branch and origin_repo), names it a second guard beside the test_report.py one, and has a matching acceptance criterion."}
{"id": "N2", "action": "applied", "reason": "Task 16's facts-only branch now sets ASK_RELAY_LINE_ENABLED to True if Task 15 shipped it False, with a matching acceptance criterion; Task 15's text already agreed and was left unchanged."}
```
