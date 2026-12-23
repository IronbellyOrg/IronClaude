# Revision 4 log

- old package: TASK-WF-issue1599WithThe-20261222-184033
- new package: TASK-WF-issue1599WithThe-20261222-184246
- old plan sha256: 94e7680e918352a79e4e92bd12110009067bf94d506255175cb2acda070195a0
- review report: .dev/reflect/pre-issue1599WithThe-20261222182002/rereview-3/REPORT.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 1, "note": 0}
- route: medium

## Fix map

```fixmap-v1
{"id": "R3:F2", "action": "applied", "reason": "Both Task 6 criteria now require the test to adopt result.snapshot as the stored baseline (a DetectorState built from it, as on an accepted send) before the third and the returning observations, since Detection.state() keeps the old baseline."}
```
