# Revision 2 log

- old package: TASK-WF-plan05FreshnessS-20261225-144558
- new package: TASK-WF-plan05FreshnessS-20261225-145708
- old plan sha256: e9ce963bee3c010c791e3ed91f04638f0dc5bb1a8d0355fca49b2ea2862e7759
- review report: .dev/reflect/rereview-plan05FreshnessS-20261225-3/re-review-3.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 3, "note": 1}
- route: medium

## Fix map

# Fix map of the Medium pass (findings M2, M3, M5 of review 2)

Reviser: agent type workflow-reviser. Bytes per finding, counted by the reviser by hand: M2 added 389, deleted 15; M3 added 342, deleted 0; M5 added 114, deleted 88. The reviser's reply gave the three lines below without the code fence; the orchestrator added the fence and changed nothing else.

Finding M4 of review 2 (which counter file each script keeps) was not in the brief: the script that lists the Medium ids keys a finding by its first cited plan line, and M4 shares plan line 55 with M3. It stays open and is reported as a follow-up.

## Fix map

```fixmap-v1
{"id": "R2:M2", "action": "applied", "reason": "The timeout test now states its data (over 5000 lines, at least one record kept and one dropped), a 15-second test limit and that the first run fails on changed bytes."}
{"id": "R2:M3", "action": "applied", "reason": "The per-turn script's reminder test now places a pending file named from `a b` with `auggie` registered and the project listed, and its excuse for passing before the fix is narrowed to `a/b`."}
{"id": "R2:M5", "action": "applied", "reason": "Every case now runs with both switch-off variables removed, and the duplicate clause on the two warning cases is deleted."}
```
