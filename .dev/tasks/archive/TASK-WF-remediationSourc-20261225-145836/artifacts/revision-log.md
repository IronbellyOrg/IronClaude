# Revision 1 log

- old package: TASK-WF-remediationSourc-20261225-141708
- new package: TASK-WF-remediationSourc-20261225-145836
- old plan sha256: 25af66f1f0614afa02750c532830e635d6c1bf19beaddaa13143845f94016a5f
- review report: .dev/reflect/pre-TASK-WF-remediationSourc-20261225-141708-20261225142256/review-card.md
- finding_counts: {"blocking": 2, "label_high": 2, "medium": 3, "note": 1}

## Fix map

pass_kind: blocking

Reviser: workflow-reviser (observed model claude-sonnet-5-6). Byte size before 21,877, after 21,964. M1: 111 added, 82 deleted. M2: 59 added, 1 deleted.

## Fix map

```fixmap-v1
{"id": "M1", "action": "applied", "reason": "In Task 1 I removed the timing test from the list of refusal lists re-run under the second program name, and narrowed the 'must fail today' bullet for swapped rows to those that exit 0 today."}
{"id": "M2", "action": "applied", "reason": "In the Task 1 'Timing:' paragraph the new row now repeats 3000 times instead of 5000 (48,019 bytes, under the 65,536-byte cutoff), and the M1 change to the list also removes the other oversized second-name rows."}
```
