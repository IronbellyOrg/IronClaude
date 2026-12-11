# Revision 2 log

- old package: TASK-WF-backwardScanSour-20261211-132653
- new package: TASK-WF-backwardScanSour-20261211-133632
- old plan sha256: b976c2224d88e3a90e7af771c440ec6fc78d1f12d166208130acbf55308dde5e
- review report: .dev/reflect/pre-backwardScanSour-20261211130057/REPORT.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 6, "note": 4}

## Fix map

## Fix map

```fixmap-v1
{"id": "N5", "action": "applied", "reason": "Task 4 text returns the budget-stop reason as the skipped-file row's text; the budget-stop criterion says the reason equals the skipped-file row's reason exactly."}
{"id": "N6", "action": "applied", "reason": "Task 2 layout uses pad=100 (about 110,000 bytes, above the patched tail of 65,536 and below the patched cap of 262,144)."}
{"id": "INV-001", "action": "applied", "reason": "Task 4 text and criterion and Task 5 growing-file text state three reads and at most 3 x the cap per file."}
{"id": "INV-002", "action": "applied", "reason": "Task 3 loop text splits lines with decode then splitlines; new criterion with a raw U+2028 fixture."}
{"id": "INV-003", "action": "applied", "reason": "Task 3 stop test asks has_human_reply of the new chunk's records only; new criterion counts records passed (at most 2 x records)."}
{"id": "INV-010", "action": "applied", "reason": "New Task 6 criterion lists budget-skipped files with their mtimes and says whether a live session was skipped."}
```
