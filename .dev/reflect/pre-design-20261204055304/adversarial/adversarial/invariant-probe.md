# Invariant Probe Results

## Round 2.5: Fault-Finder Analysis

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | sufficiency_challenge | Once N1 is fixed, every pinned check passes for any rewording of Task 4's parenthetical | UNADDRESSED | MEDIUM | The mutation test removes the first copy of each of the six `GUARANTEE_LIMITS` phrases (tests/skills/test_issue_protocol.py:2633-2634); a phrase that occurs twice in claim.md:106 defeats it. The plan says only "reword" (plan:65, :69-70). Task 4 should say that each pinned phrase occurs once and avoid the overclaim words (:2553-2557) |
| INV-002 | guard_conditions | Task 5's added assertions pin the new step 4a wording | UNADDRESSED | LOW | Step 4a already holds `route-floor check --json` (claim.md:109), so `"floor" in lines[four_a]` is true on the old and new text; only `result line` absent and `reason` present bite. The JSON keys exist (cli.py:982-983) |
| INV-003 | state_variables | The guarantee paragraph stays one line | UNADDRESSED | LOW | `guarantee_paragraph` needs exactly one stripped line that starts `What the check` (tests/skills/test_issue_protocol.py:2564-2568); Task 4 must edit claim.md:106 in place. `enforce` starts no agent, so "an agent started outside `launch` and `enforce`" is a wording point only |
| INV-004 | interaction_effects | Tasks 1, 3 and 4 collide on tests that pin the same text | ADDRESSED | LOW | `STAGE_TEXT_PINS` cover steps 1, 2, 4, 5 and the locator, not claim.md:106 or :109 (tests/skills/test_issue_protocol.py:2392-2424); H2 pins sit at tests/skills/test_worker_contract.py:4764-4789 (F8) |
| INV-005 | interaction_effects | Task 2's `run_enforce(**env)` and the floor call in `enforce` break existing callers | ADDRESSED | LOW | Existing callers pass `level` positionally (tests/skills/test_issue_orca_worktree.py:2109, :2124, :2137, :2152, :2164); the default stub exits 0 (:79-92) |

count_divergence and collection_boundaries: no finding. `GUARANTEE_LIMITS` grows from 5 to 6 and only the two guarantee tests use it; claim.md, the guarantee text and the "result line" wording appear in no other file.

## Summary

- **Total findings**: 5
- **ADDRESSED**: 2
- **UNADDRESSED**: 3
  - HIGH: 0
  - MEDIUM: 1 (INV-001, warning only)
  - LOW: 2

Gate result: no HIGH-severity UNADDRESSED invariant, so convergence is not blocked. INV-001 is logged as a MEDIUM warning and folded into the N1 repair.
