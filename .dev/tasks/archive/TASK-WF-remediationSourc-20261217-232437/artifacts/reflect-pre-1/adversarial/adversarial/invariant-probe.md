# Invariant Probe Results

## Round 2.5 — Fault-Finder Analysis

Assembled by the debate-orchestrator at 2026-12-18T00:12:42Z from the fault-finder's verbatim output (round-2-5-fault-finder.md, same folder; it carries the full evidence and the gate enumerations). Fault-finder: sonnet, independent of all three advocates. Category 6 (sufficiency_challenge) evidence is an inline source-file gate enumeration, because no branch-trace.md exists for this package. Status is read against the emerging consensus (consensus-summary.md): ADDRESSED means the consensus (including its suggested fixes) or the plan handles the point.

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | sufficiency_challenge | After plan line 66 is replaced with "stop and ask" and a classifier-to-to_json test is added, the producer pin at source.md:30 is met (and the plan as written is not already enough) | ADDRESSED (by the consensus fix; the plan as written does not meet it) | HIGH | Plan Task 3 payload is one transcript row, lifecycle "unknown" (tests/sweep/test_watch_contract.py:30-59; classify.py:949-954); consensus route passes gates P1-P5 (test_classify.py:137-151, 218-257; classify.py:106, 121-122, 1060; report.py:886-891, 958-960). Confirms C-001; no grade change |
| INV-002 | sufficiency_challenge | The plan plus the fixes alone makes the replay at source.md:29 print complete = True and tick outcome = None | ADDRESSED (reduced payload) | MEDIUM | Gates G1 to G15 traced from observation.py:212-273 to pending.py:402-451, all pass; replay_tick.py:11-12 takes the root from the payload so the root gate proves nothing about a real root. No grade change |
| INV-003 | state_variables | Row.cleaned (plan line 106) means "worker cleaned up and its contract gone", so returning [] for every fingerprint field is safe | UNADDRESSED | MEDIUM | probes.py:2318-2326 keeps both a read source and a gone source for a dispatch when a contract candidate was read; observation.py:162-167 then yields only the gone text, so the row is settled, gone_only and cleaned although a contract was read; NOTE_DUPLICATE_DISPATCH / NOTE_KEPT_CONFLICT (classify.py:80, 82) are not unread triggers; Part B would swallow a real result_changed or class_changed on a finished baseline. NEW finding the cards missed; Medium, not Blocking |
| INV-004 | collection_boundaries | The planned test matrix covers the shapes of the live payload | UNADDRESSED | MEDIUM | live-payload-reduced.json has 14 gone source rows for 11 dispatches (three dispatches repeated, lines 78-89, 90-101, 126-137); no planned case pins "same gone reason twice"; Task 4's replay (plan line 84) would catch a list-vs-set bug once, but it is not a retained test. NEW finding |
| INV-005 | sufficiency_challenge | The goal "watcher seeds" holds on the real host, not only the reduced copy | UNADDRESSED (residual by design) | LOW | A non-settled removed worker, an outside root gap or an unscanned transcript source keeps a real host at not_seeded (classify.py:949-954; observation.py:251-254; tier1-observation.md:43, 141). Caveat for the PR text, not a plan defect |
| INV-006 | count_divergence | Counts agree: 13 members, 23 rows, 13 of 411, 11 + 2 | ADDRESSED | LOW | live-payload-reduced.json row ids and notes; plan line 119 (2+5+4+1+1); wording nit: member "absent" is not a source (probes.py:2293-2299). Confirms C-008, C-009 |
| INV-007 | count_divergence | "more than STUCK_TICKS scans" and "300 s apart" are consistent with production constants | ADDRESSED | LOW | changes.py:36-39, 238-244, 266-271; test_module.py:44 fixes observed_at, so a test must vary it (plan line 99 guards this) |
| INV-008 | guard_conditions | Non-string, absent or oddly cased lifecycle never exempts a row; dispatch id and gone text match exactly | ADDRESSED | LOW | observation.py:134-158, 189; classify.py:1059; probes.py:2273, 2133; [INFERRED] a briefly unavailable volume reads as gone (probes.py:2138-2141) |
| INV-009 | guard_conditions | Dropping the exit note for a settled row never hides an unreadable transcript | ADDRESSED | LOW | classify.py:272-275, 523-524; observation.py:37-48; models.py:185 |
| INV-010 | interaction_effects | Leaving lifecycle out of WATCH_CONSUMED_FIELDS and the quiet fingerprint cannot make the watcher read a stale lifecycle | ADDRESSED | LOW | contract.py:44-67; module.py:218-234, 309-312, 330; test_watch_contract.py:127-130 forbids a TYPES entry |
| INV-011 | interaction_effects | Part A and Part B keep counters and candidates consistent; new_decision still fires | ADDRESSED | LOW | changes.py:266-271, 298-308; a cleaned row gaining waiting_kind is synthetic (classify.py:490-498, 1131-1132) |
| INV-012 | collection_boundaries | Empty and one-element inputs behave | ADDRESSED | LOW | observation.py:189-197, 273; changes.py:164, 177-203; pending.py:309, 374 |
| INV-013 | interaction_effects | Task order and helper changes create no untested step; Row gains a defaulted field | ADDRESSED | LOW | observation.py:62-74, 260-270; changes.py:305; test_module.py:56 hardcodes result None, so "result unknown" in plan lines 94, 96 needs the same override as rule (widens the C-003 fix) |

## Summary

- **Total findings**: 13
- **ADDRESSED**: 10
- **UNADDRESSED**: 3
  - HIGH: 0
  - MEDIUM: 2 (INV-003, INV-004)
  - LOW: 1 (INV-005)
- HIGH-severity UNADDRESSED items: none. INV-001 is HIGH but ADDRESSED by the consensus fix, so the invariant probe gate does not block convergence. `unaddressed_invariants` for the return contract: [].
- MEDIUM UNADDRESSED items are warnings only (they do not block convergence): INV-003, INV-004.
- Category 6 (sufficiency_challenge) answered with evidence: INV-001, INV-002, INV-005 plus the 15-gate and 5-gate tables at the end of round-2-5-fault-finder.md.
