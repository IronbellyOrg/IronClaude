# Invariant Probe Results

## Round 2.5 — Fault-Finder Analysis

Fault-finder: one read-only opus agent. The orchestrator re-Read INV-007 (the sentence occurs only at refs/settle.md:36, src and plugin copy) and INV-008 (tests/skills/test_closeout_protocol.py:4278-4281).

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | state_variables | Interim mismatch between Task 2 and Task 3 | ADDRESSED | LOW | settle.sh:134-136, refs/settle.md:61, plan Task 2 |
| INV-002 | guard_conditions | `settle.sh entry` and `task --issue-open` fall to SETTLE_FAIL usage; no live caller | ADDRESSED | LOW | settle.sh:1240, 1337 |
| INV-003 | count_divergence | Tasks 11 and 12 catch every stale count | UNADDRESSED | LOW | docs/designs/sc-closeout.md:157 "The three optional flags" |
| INV-004 | count_divergence | 18 to 16 pin and provenance counts | ADDRESSED | LOW | refs/settle.md:46-63; test lines 3248, 3835, 4081 |
| INV-005 | collection_boundaries | Task 15 selector picks only passing tests | ADDRESSED | LOW | tests lines 3201 to 4708 |
| INV-006 | collection_boundaries | Task 17 grep over plugins finds no coordinator text | ADDRESSED | LOW | grep of plugins/superclaude |
| INV-007 | interaction_effects | No conflict with issue 1053 | UNADDRESSED | MEDIUM | the 1053 sentence is only at refs/settle.md:36 |
| INV-008 | sufficiency_challenge | Pinned phrases of step (c) | UNADDRESSED | LOW (graded Medium by the orchestrator, same class as the earlier M-9) | test lines 4270-4283 |
| INV-009 | sufficiency_challenge | Task 11 lists every entry mention | UNADDRESSED | LOW | design lines 78, 134, 173 |
| INV-010 | sufficiency_challenge | The remedy alone makes every check pass in order | UNADDRESSED | LOW | no other pinned text found; make test and ruff have no baseline (unverified) |

## Summary

- **Total findings**: 10
- **ADDRESSED**: 5
- **UNADDRESSED**: 5
  - HIGH: 0
  - MEDIUM: 1 (INV-007)
  - LOW: 4

## Gate result

No HIGH UNADDRESSED item: the invariant gate does not block convergence. The MEDIUM and LOW items are incorporated as findings R2-3, R2-4, R2-8 and R2-9 of the merged verdict; INV-010's unverified baseline is a note in the merged verdict.
