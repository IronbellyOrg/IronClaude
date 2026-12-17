# Invariant Probe Results

## Round 2.5: Fault-Finder Analysis

Independent fault-finder (opus alias), read-only; every cited line was re-Read by it. Findings are reproduced from its returned message; the orchestrator did not alter status or severity.

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | state_variables | The two separately declared copies of the round constants change together and cannot drift | ADDRESSED | LOW | fsm.py:32-33, loop_guard.py:19-20; Task 2 criteria and Task 10 agreement assertion |
| INV-002 | state_variables | The round budget belongs to a run; the run log never stores `max_rounds`, so a run resumed after the upgrade takes the new default (4 instead of 2) | UNADDRESSED | LOW | run_log.py:215-228 stores `round_counter` and `effective_max_rounds` but not `max_rounds`; fsm.py:88; plan Constraints (line 19) silent on resumes |
| INV-003 | guard_conditions | Parser accepts 6, rejects 7; the error text is a hand-typed literal edited separately | ADDRESSED | LOW | fsm.py:45, fsm.py:136-139; Task 1 and Task 9 |
| INV-004 | count_divergence | Task 10's default-budget halt case needs the first findings plus at least 4 residual re-reviews (5 cycles); the end of the list counts as a clean re-review | ADDRESSED | LOW | fsm.py:1133, 1136-1141, 1252-1255; test_loop_guard.py:84-89 |
| INV-005 | count_divergence | Four fix pushes plus `round_counter == 4` identifies a real fourth round; a timed-out re-review leaves the counter at 3 | ADDRESSED | LOW | fsm.py:1136, 1239-1243, 1248; loop_guard.py:30 |
| INV-006 | collection_boundaries | Zero budget, empty findings and the fallback clamp still behave with default 4 | ADDRESSED | LOW | fsm.py:1144-1146, fsm.py:979, fsm.py:185; refs/loop-guard.md:50 |
| INV-007 | interaction_effects | The new default does not alter the Tier 2 conflict rule beyond making it affordable at counter 0 to 2; Tier 2 is off by default | ADDRESSED | LOW | conflicts.py:974-975, fsm.py:39, test_conflicts_core.py:982-983, test_conflict_e2e.py:560,643,809,824,936 |
| INV-008 | interaction_effects | Nothing outside pr-submit limits a review loop to fewer rounds; the session-wide output style says a review loop runs at most 2 fix cycles (never a fourth review) unless the protocol defines its own severity model and says so, and the pr-submit skill never says so | UNADDRESSED | MEDIUM | src/superclaude/output-styles/pragmatic.md:243-245; docs/developer-guide/review-severity-rule.md:27, 48, 108; no "own severity model" text under sc-pr-submit-protocol; plan lines 66 and 179 |
| INV-009 | sufficiency_challenge | Fixing M1 to M6 alone lets Task 14 produce four fix pushes; but findings that re-grade to Low or Nit, outside the diff, or low confidence are only reported (no fix cycle, no push), so Task 14 needs staged findings that are in the diff and Medium or above after re-grading | UNADDRESSED | MEDIUM | severity_router.py:47, 51-52, 58, 174-186, 203-207; fsm.py:485, 1160-1163; plan line 179 |
| INV-010 | guard_conditions | CI repair pushes cannot use up rounds in the middle of the review loop | ADDRESSED | LOW | SKILL.md:262, 336 |

## Summary

- **Total findings**: 10
- **ADDRESSED**: 7
- **UNADDRESSED**: 3
  - HIGH: 0
  - MEDIUM: 2 (INV-008, INV-009)
  - LOW: 1 (INV-002)

Gate result: no HIGH-severity UNADDRESSED item, so convergence is not blocked. The two MEDIUM items are warnings and are carried into the merged verdict as Medium findings.

Fault-finder's stated limit: it did not trace whether `plan_dispatch` spends one round per file batch in the live skill, and INV-008 depends on how a live agent weighs the style rule against the skill, which only a live run can show.
