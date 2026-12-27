# Invariant Probe Results

## Round 2.5: Fault-Finder Analysis

Run by the same agent as Round 2 (fallback_mode: true), not by an independent fault-finder.

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | sufficiency_challenge | Changing the row count alone makes the Decide step test pass | ADDRESSED | HIGH | Lines 116 and 119 also pin text Task 2 rewrites; the F1 repair covers all three |
| INV-002 | interaction_effects | The test repair can wait until Task 4 | ADDRESSED | MEDIUM | Task 2's test list (plan line 83) omits the file; the repair belongs in Task 2 |
| INV-003 | guard_conditions | No dispatch word already stands before the new step heading | ADDRESSED | MEDIUM | SKILL.md lines 1 to 51 hold none of worker-start, task-create, dispatch, run-create |
| INV-004 | count_divergence | Six table rows stay inside the row limit | ADDRESSED | LOW | MAX_ALLOWED_ROWS = 12 (test_coordinator_protocol.py line 49) |
| INV-005 | state_variables | Task 5 and 6 diff checks still see earlier tasks' changes | UNADDRESSED | LOW | Plan lines 161 and 186 use git diff; a commit between tasks would change what it shows |
| INV-006 | collection_boundaries | No other text calls the skill a bare skeleton | UNADDRESSED | LOW | src/superclaude/core/HOW-WE-WORK.md line 301; outside the spec, noted by reviewer 1 |

## Summary

- **Total findings**: 6
- **ADDRESSED**: 4
- **UNADDRESSED**: 2
  - HIGH: 0
  - MEDIUM: 0
  - LOW: 2
