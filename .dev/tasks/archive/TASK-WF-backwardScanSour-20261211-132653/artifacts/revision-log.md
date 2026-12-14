# Revision 1 log

- old package: TASK-WF-backwardScanSour-20261211-125852
- new package: TASK-WF-backwardScanSour-20261211-132653
- old plan sha256: e6c4af141a38194e086ae3a6b4ebd0da7ad3a177edebb9c778fc323a65252a6c
- review report: .dev/reflect/pre-backwardScanSour-20261211130057/REPORT.md
- finding_counts: {"blocking": 2, "label_high": 2, "medium": 6, "note": 4}

## Fix map

## Fix map

```fixmap-v1
{"id": "N1", "action": "applied", "reason": "Task 3 parse-count criterion now reads at most 2 x the lines read plus the number of chunks, counted with the shared `_json_or_none` over a file of at least four chunks, so a loop that re-parsed earlier chunks would still exceed it."}
{"id": "N2", "action": "applied", "reason": "Task 4 sentence 'an unknown tail can only mean the cap was hit' replaced so the cap row is also added when the tail is not readable and not complete (a last record larger than the cap), plus one new acceptance criterion for that case giving the cap row and complete False."}
```

Reviser note (not applied): the trigger "not readable and not complete" can also add a cap row for a file that stopped at a person's reply but holds no record with both a timestamp and a session id; the row still fails closed.
