# Invariant Probe Results

## Round 2.5 — Fault-Finder Analysis

Source: rounds/r25-faultfinder.md (verbatim entries, condensed). The "After response round" column records the invariant-response round (rounds/r3inv-v1.md, r3inv-v2.md, r3inv-v3.md).

| ID | Category | Assumption | Status | Severity | Evidence | After response round |
|----|----------|------------|--------|----------|----------|----------------------|
| INV-001 | state_variables | A launched agent in scope can have a pull request number | UNADDRESSED | HIGH | contract:337 full-submit refused until A5; handoff.py:527 `SUBMIT_AUTHORIZED = False`; launch-prompt.md:34 level full "open no pull request"; :27 worktree bans `/sc:pr-submit`; :74 `pull_request: <the number, or none>` | ADDRESSED: accepted by all three, folded into C-008's owner question |
| INV-002 | state_variables | The notice can fire on the normal grant-row path | UNADDRESSED | HIGH | plan:35 orders only the number save before the rename; contract:356 "Right after `complete` the coordinator renames `result.md`" | ADDRESSED: C-008 Blocking (Decision) rests on it |
| INV-003 | sufficiency_challenge | A notice mark alone yields one notice | UNADDRESSED | MEDIUM | needs trigger on saved number, a named checks read, a save that does not wait for complete, PR still open | Medium, folded into C-008 fix |
| INV-004 | state_variables | "asks nothing until it is fixed" includes asking later | UNADDRESSED | HIGH | plan:39 single trigger "After a closeout"; source:98 "after the person unpins it the next wake asks the delete question once"; plan:130 keeps only the first half | ADDRESSED: Blocking (Missing), unanimous |
| INV-005 | sufficiency_challenge | Task 6 pins the not-done idle check and "sends nothing" | UNADDRESSED | HIGH | `idle-prompt probe` occurs 3 times in plan:33-40 (orchestrator recount: 3); no phrase holds "sends nothing" | ADDRESSED: Blocking (Missing), unanimous |
| INV-006 | sufficiency_challenge | C-001 fix catches the mutation | ADDRESSED | LOW | trace of `_pm_problems` | ADDRESSED |
| INV-007 | guard_conditions | Missing grant row needs no further statement | UNADDRESSED | MEDIUM | plan:36 mark set at the question; only closeout is under the grant row | Medium; C-009 Note to Medium |
| INV-008 | guard_conditions | Mark is safe when the yes never comes | ADDRESSED | LOW | source:38 | ADDRESSED |
| INV-009 | count_divergence | 492 + 7 words under 500 | ADDRESSED | MEDIUM | tests/core/test_how_we_work_worktree_policy.py:185-212; HOW-WE-WORK.md:357-366 | ADDRESSED; C-015 fix budget 1 word |
| INV-010 | count_divergence | worktrees.md at most 110 lines | ADDRESSED | LOW | `wc -l` 90 (orchestrator re-run: 90), 91 after Task 3 | ADDRESSED |
| INV-011 | collection_boundaries | A later `pull_request: none` result does not erase a saved number | UNADDRESSED | MEDIUM | launch-prompt.md:74, :24; plan:35 | Medium, unanimous |
| INV-012 | collection_boundaries | The walkthrough's second pull request has a producer | UNADDRESSED | MEDIUM | plan:37 instruction covers no pull request; launch-prompt.md:69 | Medium; joins C-008's owner question (V1, V2) |
| INV-013 | interaction_effects | Existing `_duties()` tests keep passing | ADDRESSED | LOW | test_worker_contract.py:906, :4015-4025 | ADDRESSED |
| INV-014 | interaction_effects | Not-done send respects "the only typing is the two continuation bullets" | UNADDRESSED | LOW | test_worker_contract.py:3804-3810; plan:126 test name | Medium (all three raised it from Low) |
| INV-015 | sufficiency_challenge | C-006 is Medium | UNADDRESSED | MEDIUM | source:105 conditional | Medium kept, unanimous (plan is a rule plus tests) |
| INV-016 | sufficiency_challenge | C-004 fix is enough | ADDRESSED | LOW | markers unique in plan:39 | ADDRESSED |

## Summary

- **Total findings**: 16
- **ADDRESSED** (at probe): 6
- **UNADDRESSED** (at probe): 10
  - HIGH: 4 (INV-001, INV-002, INV-004, INV-005)
  - MEDIUM: 5
  - LOW: 1
- **After the invariant-response round**: HIGH UNADDRESSED = 0. The four HIGH items were accepted by all three advocates and either became Blocking findings (INV-004, INV-005), became C-008's premise (INV-002) or joined C-008's owner question (INV-001).
- Gate: CONVERGENCE BLOCKED after Round 2.5 (INV-001, INV-002, INV-004, INV-005); unblocked after the response round.
