# Revision 2 log

- old package: TASK-WF-designSpec-20261223-000648
- new package: TASK-WF-designSpec-20261223-002508
- old plan sha256: d952a3f00d82f68294d83e0065d13629336c977d56119dc206f3606abb0f6268
- review report: .dev/reflect/pre-handoffV2plan-20261222223804/rereview-1/REPORT.md
- finding_counts: {"blocking": 3, "label_high": 0, "medium": 14, "note": 4}

## Fix map

## Fix map

```fixmap-v1
{"id": "F1", "action": "applied", "reason": "Changed hunks: the Task 13 body sentence starting 'A `draft-2` reply must also hold a `## Fix map` heading', the Task 13 check ending 'passes mode `draft` (F1)', the Task 14 sentence starting '`revise` bundles the blocking findings with the ledger row ids', the Task 17 check text 'in the Task 13 form, keyed by the ledger row id', the Task 28 revise-mode sentence naming the `L1`, `L2` form, and the Task 28 check ending 'passes `findings.parse_fixmap` with `ok` true (F1)'."}
{"id": "F2", "action": "applied", "reason": "Changed hunks: the Task 10 `write_run_tiers` text 'keeps only models with `route_ok` true, in seat order (F2; ...)', the Task 10 exclusion-test fixture wording and new test (d), the Task 15 sentence 'A resolution with fewer than 3 reviewers or a non-empty `skipped_slots` ...' and its `grok-4.7` 2-model `tier4` test, and the Task 17 re-dispatch text 'never to a model without `route_ok`; F2' with its PARTIAL test clause."}
{"id": "F3", "action": "applied", "reason": "Changed hunks: the Task 11 publish step 're-hash the covered prefix of the log (F3: only through `intake.rehash_prefix(log, covered_end)` ...', the Task 12 prepare text 'it is the only verb that reads log content ... not yet listed in Revision 1 of `./source.md`', and the Task 12 check naming `intake.rehash_prefix` as the only other code that opens the log; `./source.md` was not edited, as instructed."}
```
