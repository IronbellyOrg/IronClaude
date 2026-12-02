# Revision 1 log

- old package: TASK-WF-implementIssue10-20261202-072416
- new package: TASK-WF-implementIssue10-20261202-075451
- old plan sha256: cc5b00162b978a0538a93dcae16c8c04b1d86de86c634c57a657357c9aee6765
- review report: .dev/reflect/pre-implementIssue10-20261202072658/REPORT.md
- finding_counts: {"blocking": 2, "label_high": 0, "medium": 8, "note": 6}

## Fix map

## Fix map

```fixmap-v1
{"id": "M1", "action": "applied", "reason": "Added test_review_panel.py and test_review_panel_live7.py to the Constraints allowed test files, edited only if Task 7 relaxes that file's wonsol assert, leaving Task 7 unchanged."}
{"id": "M2", "action": "applied", "reason": "Task 6 now compares the confirmed count with open blocking rows from claims (priors excluded) and the critical-plus-major count with rows from no-prior claims, and the Status map bullet asserts the two prior rows separately."}
```
