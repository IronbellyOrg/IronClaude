# Revision 1 log

- old package: TASK-WF-issueSummary-20261211-151827
- new package: TASK-WF-issueSummary-20261211-162715
- old plan sha256: 633a63fbfc513c6bffda444f250d8c7c5ae0892d7b4071a92a38292266580bfe
- review report: .dev/reflect/pre-issue1273-20261211152509/REPORT.md
- finding_counts: {"blocking": 3, "label_high": 0, "medium": 2, "note": 5}

## Fix map

## Fix map

```fixmap-v1
{"id": "F-1", "action": "applied", "reason": "Edited the Constraints generation sentence, Task 5's sync-dev step (now runs the generator with --check and stops with a message naming the --write command), the undo sentence of Task 5's third acceptance bullet (generator --write first, then make sync-dev), and added one acceptance bullet in CI's order."}
{"id": "F-2", "action": "applied", "reason": "Edited Task 5's third acceptance bullet in both places so that make verify-sync after a deliberate drift exits with status 2 instead of 1."}
{"id": "F-3", "action": "applied", "reason": "Rewrote Task 9's body and acceptance bullets to target the D08 guide (Step 2 lines 73-83, Step 10 lines 316-328, Step 4 stand-in lines 137 and 161), with D09 named only as a superseded record that is not edited."}
```
