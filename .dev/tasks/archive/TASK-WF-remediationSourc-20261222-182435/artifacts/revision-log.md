# Revision 1 log

- old package: TASK-WF-remediationSourc-20261222-181522
- new package: TASK-WF-remediationSourc-20261222-182435
- old plan sha256: 9894620afed0f506d4d7257fb646d04a943e0b8b554c4eb081c7415cac8b4cb5
- review report: .dev/reflect/pre-remediationSourc-20261222181703/REPORT.md
- finding_counts: {"blocking": 2, "label_high": 0, "medium": 4, "note": 2}

## Fix map

## Fix map

```fixmap-v1
{"id": "F1", "action": "applied", "reason": "Edited the Task 4 acceptance bullet that began 'The 25 s test and the 35 s and 45 s cases failed on the unfixed code' so that only the 25 s test and the 35 s case must fail first, the 45 s case is a guard that passes before and after (F1), and all pass after the change."}
{"id": "F2", "action": "applied", "reason": "Edited the Task 3 body sentence 'Add a small test in tests/sweep/test_inbox_source.py or the existing probes test file that already builds a Budget' by deleting the probes-test-file alternative so the test stays in tests/sweep/test_inbox_source.py."}
```
