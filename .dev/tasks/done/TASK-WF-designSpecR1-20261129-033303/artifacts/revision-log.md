# Revision 5 log

- old package: TASK-WF-designSpecR1-20261129-032432
- new package: TASK-WF-designSpecR1-20261129-033303
- old plan sha256: c67fc48b9d04cf483d4342dd239a1a7a0571f3d0751a244c62f8c46f084fa79d
- review report: /tmp/r721_review5_card.md
- finding_counts: {"blocking": 2, "label_high": 0, "medium": 2, "note": 1}

## Fix map

# Fix map (surgical repair of TASK-WF-designSpecR1-20261129-032432, review 1 of the owner revision)

Reviser: workflow-reviser (Read, Edit, Grep, Glob), plan only (the spec snapshot `source.md` stays as it is; `place` rebuilds it from the old package). Findings repaired: Q-1 and Q-2 (Blocking), Q-3, Q-4 (Medium), Q-5 (Note), plus the Task 13 wording of A-4 that the reviser noticed (filed under Q-5).

```fixmap-v1
{"id": "Q-1", "action": "applied", "reason": "The owner revision is now a Constraint bullet, the P1 to P3 run receives it, and Task 14 no longer cites a section 13 of source.md."}
{"id": "Q-2", "action": "applied", "reason": "Added event_span_hours to the Task 8 records and made the Task 8 test and the Task 12 identity check read it, skipping null records."}
{"id": "Q-3", "action": "applied", "reason": "Stated the overlapping-sessions limit in the Task 8 bucket definition and in the Task 12 caveat, with no new field."}
{"id": "Q-4", "action": "applied", "reason": "Added `type` to the key list of the FR-71 Constraint."}
{"id": "Q-5", "action": "applied", "reason": "Overhead components now always means the three allowance buckets, other_idle_hours is the fourth, A-5 has one reason, and Task 13 states A-4 with its illustration 7200 and A-5 with no value, as Task 1 does."}
```

Bytes (hand-estimated by the reviser, no shell): net about +2,100.
