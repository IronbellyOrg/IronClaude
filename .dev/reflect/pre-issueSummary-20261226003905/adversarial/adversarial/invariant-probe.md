# Invariant Probe Results

## Round 2.5 — Fault-Finder Analysis

Full evidence text for every row: `debate/invariant-probe-raw.md` (the fault-finder's own file, unedited).

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | count_divergence | The plan's trims offset its added text, so keeping the stop cases leaves the guide section 2 to 8 words over 500 | UNADDRESSED | MEDIUM | Measured with `wc -w`: section 499; trims 33, draft 31; plan as written lands at 497; keeping "several worktrees" alone gives 499 (fits); keeping both cases gives 506 (6 over). Correct range is 0 to 6 over |
| INV-002 | interaction_effects | Dropping the edit of `CLAUDE.md` line 155 leaves `CLAUDE.md` in agreement with the changed guide | UNADDRESSED | MEDIUM | `CLAUDE.md:155` says "Two exceptions, as in the guide"; the guide draft (plan line 65) adds a list headed "Exceptions:" with five other items; `tests/core/test_claude_md_worktree_rule.py:59` shows the count is deliberate |
| INV-003 | sufficiency_challenge | Dropping the pointer from `CLAUDE.md` line 128 is alone enough for the size test to pass | UNADDRESSED | MEDIUM | Room 61 bytes; line 128 without the pointer nets minus 1; line 132's replacement text exists nowhere and must then name the section itself; Task 3 (plan line 90) still does not run `tests/core/test_project_claude_md_absolute_rules.py` |
| INV-004 | guard_conditions | The launch-prompt checksum defect can be corrected by dropping the edit | UNADDRESSED | MEDIUM | `source.md:80` (REQ-1418004) requires the pointer in the rendered prompt; only remedy is a new digest at `tests/skills/test_issue_protocol.py:2840`, which needs a written exception to plan lines 22 and 161; precedent at lines 2821-2839 |
| INV-005 | collection_boundaries | The three pins are the only checksum or size locks on files the plan edits | ADDRESSED | LOW | `STAGE_TEXT_PINS` (`tests/skills/test_issue_protocol.py:2761-2842`) does not pin Wave 7 of `refs/claim.md`; no other hit in the 19 test files the plan names |
| INV-006 | collection_boundaries | "Tasks 3 to 9" excuses every pointer file that fails after Task 2 | ADDRESSED | LOW | Each of the other 15 files of plan line 43 is edited by one of Tasks 3 to 9 |
| INV-007 | guard_conditions | Adding a login to the examples trips no other guard | ADDRESSED | LOW | `tests/identity/test_no_typed_names.py:1-5,49-53` scans branch role names only; `tests/core/test_how_we_work_worktree_policy.py:66` accepts such a name |

## Summary

- **Total findings**: 7
- **ADDRESSED**: 3
- **UNADDRESSED**: 4
  - HIGH: 0
  - MEDIUM: 4
  - LOW: 0

WARNING: 4 MEDIUM-severity UNADDRESSED invariant(s) detected
Items: INV-001, INV-002, INV-003, INV-004
These items do not block convergence but should be reviewed. Each is carried into the merged verdict as a condition on the correction of the finding it touches.
