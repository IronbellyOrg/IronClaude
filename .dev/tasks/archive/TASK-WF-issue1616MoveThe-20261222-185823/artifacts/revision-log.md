# Revision 2 log

- old package: TASK-WF-issue1616MoveThe-20261222-184439
- new package: TASK-WF-issue1616MoveThe-20261222-185823
- old plan sha256: 54797dd7f55cff3dd340b1988dfc8368f649a74b30d2b9932d178bb613ee9cb0
- review report: .dev/reflect/pre-issue1616MoveThe-20261222175310/re-review-1/REPORT.md
- finding_counts: {"blocking": 3, "label_high": 0, "medium": 4, "note": 2}

## Fix map

## Fix map

```fixmap-v1
{"id": "F1", "action": "applied", "reason": "Added a tier clause (a TIER <tier>: ... -> <native>; answered line replaces the REQUEST alias= line for a tier picker id) in the Constraints attribution rule at line 26, in the Task 5 status sentence and its fake-log acceptance test, in the Task 6 observation list and probe-notes acceptance, and in the Task 8 gold acceptance."}
{"id": "F2", "action": "applied", "reason": "Task 5 now gives --probe a required --expect <native id> that skips verify and reads no models.json, cases.json or manifest.json, with a matching acceptance test, and the two Task 6 command lines pass --expect gpt-6.1-terra and --expect claude-opus-5-5."}
{"id": "F3", "action": "applied", "reason": "In Task 4 the build-gold hunk drops --checkout-root and the root-based parse_list, and instead requires status served and check ok (recorded by run while the checkout existed) and parses the reply without a root."}
```
