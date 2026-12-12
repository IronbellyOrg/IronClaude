# Invariant Probe Results

## Round 2.5: Fault-Finder Analysis

The fault-finder (an independent agent, not an advocate) probed the emerging consensus repairs (a) to (h) across the six categories. Evidence column shortened to the main file:line references; the full text is in the agent's return.

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | state_variables | Running `live` and `plan-writes` before the wave 9 review does not change which wave owns them (staleness marks only later waves; resume continues at the first unfinished wave) | UNADDRESSED | HIGH | Plan:266, 276; Design:452-453, 167, 607; Plan:68; Design:49 |
| INV-002 | guard_conditions | Running `live` and `plan-writes` once before review round 1 is enough (every fix cycle rebuilds, so a later live read is older than the last build) | UNADDRESSED | HIGH | REQ:513, 982, 984; Design:614, 615 |
| INV-003 | guard_conditions | "A later `plan-writes` run makes the review stale" is enforced and tested (`brief` has only an undefined "current" and no stale-review or stale-live test) | UNADDRESSED | HIGH | Plan:297, 300; REQ:513, 984; ledger.py:314 |
| INV-004 | guard_conditions | The order in repair (a) is enforced (`prepare qa --target plan` has no refusal when `apply-plan.tsv` is missing or older than the last build) | UNADDRESSED | MEDIUM | Plan:201, 97; Design:607 |
| INV-005 | state_variables | The ledger file name keyed by the input hash stays findable across rounds when `prepare qa` no longer creates it (`merge` refuses round 2 without the ledger; nothing persists its path) | UNADDRESSED | MEDIUM | Plan:89, 64, 204; Design:613; merge_cmd.py:101-108 |
| INV-006 | state_variables | A repeated `plan-writes` with unchanged inputs leaves `apply-plan.tsv` byte-equal | UNADDRESSED | MEDIUM | Plan:248, 276-281; Design:453, 607, 621 |
| INV-007 | interaction_effects | Repair (e) works whichever task writes `wave <n> not built in this version` and whenever (if written at the final close, the wave 8 end check fails through waves 9 and 10 and resume points at a wave with no verb) | UNADDRESSED | HIGH | round2-v3.md; Plan:308, 25, 101, 68; Design:49 |
| INV-008 | count_divergence | "Task 16 depends on Task 23" fits the plan's source-order execution of 30 tasks in 8 phases | UNADDRESSED | MEDIUM | Plan:199, 274; sc-implement-protocol SKILL.md:115 |
| INV-009 | count_divergence | Repair (d) has a clause to remove in Task 6 (the move-row clauses are only at Plan:276 and 279) | UNADDRESSED | LOW | Plan:85-89, 276, 279 |
| INV-010 | interaction_effects | After repair (d) a recorded `move` ruling has a harmless effect in I-1 (the story leaves the plan, the board still shows it; the only Iteration-overwrite test is lost) | UNADDRESSED | MEDIUM | Design:1130, 662, 652, 883; Plan:223, 279 |
| INV-011 | interaction_effects | Every change after the review is either inside the loop (same ledger) or outside it (new ledger) | UNADDRESSED | MEDIUM | Design:613, 633, 619, 615 |
| INV-012 | collection_boundaries | The "no pairs found" path still ends wave 4 after Task 17 makes the wave 4 end check read ledger rows | UNADDRESSED | MEDIUM | Design:161; Plan:189, 192, 211 |
| INV-013 | collection_boundaries | Empty selection, no watcher stories and a one-person team pass the repaired flow | ADDRESSED | LOW | Design:165, 169; REQ:982; Plan:44, 276, 297 (leftover: `release.status_word: backlog` removes every `approved` row while the watcher route stays) |
| INV-014 | sufficiency_challenge | The offline replay (Task 27) can run the worker waves with fixture outputs and no real worker (the preflight needs the guard and agent installed, `jq`, `realpath`, `find`, `timeout`, and a guard-log line per worker) | UNADDRESSED | HIGH | Plan:154, 64, 319-323 |
| INV-015 | sufficiency_challenge | After repair (b) the replay can produce a PASS plan ledger (the replay needs the real engine's `merge` with ledger path, doc, round, report, out; nothing hands it the path or round) | UNADDRESSED | HIGH | Plan:320, 211, 201, 322; Design:605; merge_cmd.py:22-69, 101-116 |
| INV-016 | sufficiency_challenge | Recorded worker-output fixtures can be dropped in whole (the end check refuses any byte changed outside fill markers; stub hashes depend on run id and time) | UNADDRESSED | MEDIUM | Plan:154, 211, 64, 319 |
| INV-017 | sufficiency_challenge | Task 11's open `model:` choice and the engine's review cap could block a test | ADDRESSED | LOW | test_model_alias_policy.py:80-97, 154-160; test_agent_frontmatter_policy.py:298-303; merge_cmd.py:64-69; ledger.py:144-148, 119-122 |

## Summary

- **Total findings**: 17
- **ADDRESSED**: 2
- **UNADDRESSED**: 15
  - HIGH: 6 (INV-001, INV-002, INV-003, INV-007, INV-014, INV-015)
  - MEDIUM: 8 (INV-004, INV-005, INV-006, INV-008, INV-010, INV-011, INV-012, INV-016)
  - LOW: 1 (INV-009)

Convergence gate: CONVERGENCE BLOCKED: 6 HIGH-severity UNADDRESSED invariant(s) detected. Blocking items: INV-001, INV-002, INV-003, INV-007, INV-014, INV-015. Depth is `standard`, so there is no Round 3; the six items go to the merged verdict as findings and to the return contract's `unaddressed_invariants`.
MEDIUM items (warnings, do not block convergence): INV-004, INV-005, INV-006, INV-008, INV-010, INV-011, INV-012, INV-016.
