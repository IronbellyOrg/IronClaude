# Revision 1 log

- old package: TASK-WF-c1C3Source-20261208-174549
- new package: TASK-WF-c1C3Source-20261208-180345
- old plan sha256: 84fc3969d1bdcb64e9b7cbc85534b0e7d2ae0526342f3d803b5586a74cf428c0
- review report: .dev/reflect/pre-c1C3Source-20261208175001/REPORT.md
- finding_counts: {"blocking": 1, "label_high": 0, "medium": 2, "note": 3}

## Fix map

## Fix map

```fixmap-v1
{"id": "F1", "action": "applied", "reason": "The fixture now puts the human user record first, then the 300 KiB instructions attachment, then two assistant records. The before-log now requires case 1 to fail on the old window with both tail_complete is False and ask_coverage_unknown is True observed."}
```
