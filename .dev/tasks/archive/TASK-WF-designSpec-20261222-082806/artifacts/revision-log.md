# Revision 1 log

- old package: TASK-WF-designSpec-20261222-074708
- new package: TASK-WF-designSpec-20261222-082806
- old plan sha256: 3acb2e4fc0b573e9f34580ce080126a46852c288ade00140b54c2bae644e6582
- review report: .dev/reflect/pre-designSpec-20261222075058/REPORT.md
- finding_counts: {"blocking": 2, "label_high": 2, "medium": 6, "note": 6}

## Fix map

## Fix map

```fixmap-v1
{"id": "B-01", "action": "applied", "reason": "Edited the Task 4 acceptance criterion on candidate line 95 so the split-file requirement covers only `Cross-repository:` lines whose `linked:` value is `none` or `pending` and whose target is eligible, with an unwritten-handoff warning (never a stop) for ineligible targets and no file for an already linked one, matching line 90."}
{"id": "B-02", "action": "applied", "reason": "Edited the Task 3 chain-test sentence on candidate line 74 so the test imports `World` for the fake home, hook, jq copy and agent copy, passes `--home` and `--jq` to `_script`, and counts those added test lines in the line budget of Constraints."}
```
