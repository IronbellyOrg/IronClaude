# Invariant Probe Results

## Round 2.5 — Fault-Finder Analysis

Fault-finder: one read-only opus agent, independent of both advocates. The orchestrator re-Read the evidence of INV-001, INV-002 and INV-007 against the files before accepting them (test_worker_contract.py:4308-4312 and 4320-4325; the pytest `-k` rule and the not-merged parametrize ids at test_closeout_protocol.py:4547-4576, 4604-4617, 4630-4659, 4662-4695; test_closeout_protocol.py:4490-4491).

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | sufficiency_challenge | Rewording three checks and adding the leftovers is enough for the plan to pass; no task is missing | UNADDRESSED | HIGH | Task 1 deletes settle.sh:1161 (`epj=$(gh pr view ...)`), a key of WRITE_VERB_CLASSIFICATION at tests/skills/test_worker_contract.py:4308-4312; test_classification_table_has_no_stale_entries (:4320-4325) fails on a stale key; no task edits that file |
| INV-002 | interaction_effects | Task 14's acceptance run (`-k "check or result_template or entry or why_token"`) passes after Task 14 | UNADDRESSED | HIGH | `-k entry` also selects 7 parametrized not-merged cases (test_closeout_protocol.py:4547-4576, 4604-4617, 4630-4659, 4662-4695) that only Task 15 removes; after Task 1 the `entry` step is `SETTLE_FAIL usage`, exit 2, so they fail at Task 14 time |
| INV-003 | state_variables | Hit sets and line numbers valid at HEAD 8ba750f63 also hold on the base of the pull request | UNADDRESSED | MEDIUM | plan Task 16 text names files only on origin/integration; same point as A-002 |
| INV-004 | guard_conditions | The Task 16 gate shows the change is green | UNADDRESSED | HIGH | gate omits tests/skills/test_worker_contract.py; no full-suite run |
| INV-005 | guard_conditions | The REQ-1 grep over plugins/superclaude stays clean | UNADDRESSED | LOW | true only because plugins/superclaude holds no sc-coordinator-protocol copy today |
| INV-006 | guard_conditions | `./artifacts/t16-leftovers.md` is unambiguous | UNADDRESSED | LOW | `./` is package-relative by the plan gate rules but Task 16 does not say so |
| INV-007 | interaction_effects | Step (d) rewording is only a wording note | UNADDRESSED | LOW | tests/skills/test_closeout_protocol.py:4490-4491 pin the phrase "never changes the `ISSUE` line" in SKILL.md and refs/result.md; a free rewording that drops it breaks the test |
| INV-008 | interaction_effects | Task 2 label `both` and Task 3 rename agree at the end | ADDRESSED | LOW | consensus C-006 |
| INV-009 | interaction_effects | Removing the entry row keeps the why-token checks true both ways | ADDRESSED | LOW | test_closeout_protocol.py:3836-3845 |
| INV-010 | interaction_effects | Command Will bullets equal SKILL Will Do bullets after Task 7 | ADDRESSED | LOW | Tasks 5 and 7 prescribe the same bullet |
| INV-011 | count_divergence | 18 reason rows become 16 and both `== 18` pins change | ADDRESSED | MEDIUM | consensus C-005 |
| INV-012 | count_divergence | The 12-file pin and the provenance row pins are unaffected | ADDRESSED | LOW | test_closeout_protocol.py:3815-3820, 4078-4084 |
| INV-013 | collection_boundaries | Slicing GOOD_LINES still works with two lines | ADDRESSED | LOW | test_closeout_protocol.py:3220, 4710; settle.sh:137-141 |
| INV-014 | state_variables | The plugin twin stays byte-identical across tasks | ADDRESSED | LOW | final state enforced by the mirror test and Task 16 `diff -r` |

## Summary

- **Total findings**: 14
- **ADDRESSED**: 7
- **UNADDRESSED**: 7
  - HIGH: 3 (INV-001, INV-002, INV-004)
  - MEDIUM: 1 (INV-003)
  - LOW: 3 (INV-005, INV-006, INV-007)

## Gate result

CONVERGENCE BLOCKED: 3 HIGH-severity UNADDRESSED invariant(s) detected
Blocking items: INV-001, INV-002, INV-004
The advocates agreed on all 15 points (score 100%) but never examined these items. Resolution used here: the three HIGH items and INV-007 are verified against the files by the orchestrator and are incorporated as findings of the merged verdict (see refactor-plan.md, changes 6 to 9). With that incorporation the HIGH items are addressed in the merged output; no further debate round was run (depth standard has no Round 3). INV-003 (MEDIUM), INV-005 and INV-006 are recorded as a Medium finding and Notes.
