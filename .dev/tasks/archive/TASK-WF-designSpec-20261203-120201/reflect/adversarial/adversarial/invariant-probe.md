# Invariant Probe Results

## Round 2.5: Fault-Finder Analysis

Fault-finder: sonnet-class read-only reviewer profile, independent of both advocates. Status ADDRESSED or UNADDRESSED means: handled by the emerging consensus after Round 2.

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | sufficiency_challenge | A Q3 gate on Task 8 alone is enough. Design `source.md:25` says a No drops `detail.dimensions`, and `source.md:109` has the lifecycle word come from those dimensions, yet Tasks 12, 13 and 16 build on the lifecycle word. With Q3 = No an executor builds a lifecycle word with no producer. | UNADDRESSED | HIGH | `source.md:25,109,175-178`; plan lines 116, 173, 187, 228 |
| INV-002 | interaction_effects | Making Task 16 depend on Tasks 14 and 15 is a free fix. Task 15 ends in a stop report when the answer is "B and c", the answer the plan quotes. | UNADDRESSED | HIGH | plan lines 28, 213, 217 |
| INV-003 | state_variables | The skew rule is only a label: age can be negative; the plan does not say whether a skewed read counts as a good or last-good read, and Task 12 exports the age in whole seconds. | UNADDRESSED | MEDIUM | `source.md:164-166,182,184`; plan lines 159, 173 |
| INV-004 | guard_conditions | Skipping the read when mtime and size are unchanged keeps the age correct. The age depends on the clock, and a skipped read can keep cached data past the four-times-limit expiry; the plan does not say age and expiry are recomputed each cycle. | UNADDRESSED | MEDIUM | plan lines 159, 162; `source.md:165,184,203` |
| INV-005 | state_variables | "Scope root and Runs match" in Task 11 equals the design's test; the design compares against the failed read's folder and a failed read has no scope. | UNADDRESSED | MEDIUM | plan line 159; `source.md:184` |
| INV-006 | count_divergence | The three allowed export fields and the marker test stay correct after adding the verbatim facts; `policy`, `safe_to_close.reason`, `summary`, `branch` and links are not in the forbidden list or the marker test. | UNADDRESSED | MEDIUM | plan lines 173, 176; `source.md:194,198` |
| INV-007 | collection_boundaries | A limit measured on the 100-session fixture is safe; the real file also holds `transcript:` person rows, `asks` and `detail` on every row, and the plan does not say the fixture includes them. | UNADDRESSED | MEDIUM | plan line 145; `source.md:150,190,255` |
| INV-008 | collection_boundaries | Row handling is complete; for a `row_id` that does not start with `orca:` (such as `transcript:<sid>`) the plan does not say whether it is skipped, counted in "sweep rows N" or in `bad_rows`. | UNADDRESSED | MEDIUM | plan lines 145, 187; `source.md:169,190` |
| INV-009 | interaction_effects | The added dependencies keep the plan orderly; Task 12 numbered before Task 13 while depending on it breaks the numeric-order convention and needs renumbering. No cycle arises (chains: 11, 13, 12 and 13, 14, 16). | UNADDRESSED | LOW | plan lines 169-171, 183-185 |
| INV-010 | sufficiency_challenge | Areas neither card read are sound. Task 14 puts the open-session line next to the dispatch id while the design puts it in the unavailable-facts list; Task 13 has no dependency on Task 9 although V-13 limits the "same facts" claim. | UNADDRESSED | LOW | plan lines 130, 187, 200; `source.md:138,193` |
| INV-011 | guard_conditions | A Medium grade for the unrecorded owner answers is enough; the plan flags the conflict (line 24) but Tasks 6 to 17 are gated on "has answered with option (a)", so an executor that finds "1) A" passes the gate. | ADDRESSED | MEDIUM | plan lines 24, 87, 143 |

## Summary

- **Total findings**: 11
- **ADDRESSED**: 1
- **UNADDRESSED**: 10
  - HIGH: 2 (INV-001, INV-002)
  - MEDIUM: 5 unaddressed (INV-003 to INV-008 except none; counted: INV-003, 004, 005, 006, 007, 008 = 6)
  - LOW: 2

Orchestrator corrections to the counts above: MEDIUM unaddressed = 6 (INV-003 to INV-008); the ADDRESSED row INV-011 is MEDIUM.

## Gate result

CONVERGENCE BLOCKED: 2 HIGH-severity UNADDRESSED invariants (INV-001, INV-002). Standard depth has no Round 3, so these were not debated again. The orchestrator checked both against the plan and design text: INV-001 follows from `source.md:25` ("No: `detail.dimensions` is dropped") and plan lines 116 and 187; INV-002 follows from plan lines 28, 213 and 217. Both are carried into the merged findings (refactor-plan.md changes 1 and 8) as incorporated findings, not as resolved debate points, and are listed in `unaddressed_invariants` in the return contract.
