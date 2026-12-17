# Invariant Probe Results

## Round 2.5: Fault-Finder Analysis

Fault-finder: independent agent (model alias opus), read-only, not an advocate. Its reply is condensed here without changing a finding; the evidence column keeps its file:line citations (`TASK` = the plan file, `LK` = `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py`). It reported what it Read itself: the whole plan, LK 240-275, 754-770, 820-835, 1470-1565 and the order of the table checks at 972/976, the apply tests 739-813 and 1680-1719, the claim-wiring test 630-703, `tests/estimate/test_estimate_table.py` 14-262, the CLI defaults. Not checked by it: the debate files and the artifacts-path finding.

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | sufficiency_challenge | Task 1 says its new tests fail before the code change "because the route line is not raised"; fixing (a) and (b) alone makes every acceptance check achievable | UNADDRESSED | HIGH | T-02, T-03, T-05 and T-06 only check the route line did not change; LK holds no `_raise_route`, `_ROUTE_LINE` or route handling and nothing after the `_headline` call at LK:1552 changes it, so those four pass before the change; T-09 fails before only because `el._raise_route` does not exist; TASK:44-52, TASK:80, LK:1552 |
| INV-002 | interaction_effects | Repair (a) is made by moving the table rebuild alone | UNADDRESSED | MEDIUM | if the rebuild runs right after Task 6, four passages still say otherwise: Task 6's last acceptance bullet ("fails until Task 13", TASK:158), Task 5's second acceptance bullet (TASK:139), Task 13's "Depends on: Task 12" and "every other edit task is done" (TASK:236-238), and the Constraints line that calls Task 6 the last edit before the rebuild (TASK:23) |
| INV-003 | state_variables | Task 11 is the only task whose acceptance the out-of-date table breaks | ADDRESSED | LOW | Task 7 runs the claim-wiring tests whose shipped-files test expects basis "repository not covered", which is checked first (LK:972) before the definitions check (LK:976); Tasks 4 and 12 run only the docstring and rebuild tests |
| INV-004 | guard_conditions | T-26 and T-27 fail before their edits | ADDRESSED | LOW | the new text "``adopted_arm`` is null" is not part of the existing "``adopted_arm`` is not null" (LK:258); `rebuild.py:3` names `.dev/estimation/tools/rebuild.py` and never `--rescan-transcripts` |
| INV-005 | collection_boundaries | The T-21 cases 2.005 to 2.01 and 4.285 to 4.29 come out as stated | ADDRESSED | LOW | values are converted through text, not floats (LK:754-757); `_show` rounds half up (LK:765-769) |
| INV-006 | count_divergence | The old-text search in Task 7 leaves nothing behind | ADDRESSED | LOW | under `src/` the old wording appears only at SKILL.md:107, claim.md:68 and estimate.md:33, 40, 63, plus docs/designs:77 and estimator-status.md:7, and Tasks 6 and 7 edit each; note: Task 6's check `grep -c 'only complex classes reach the floor'` already prints 0 on the base commit, so it can never fail |
| INV-007 | guard_conditions | The Task 13 command overwrites the shipped table file | ADDRESSED | LOW | `--out` and `--definitions` default to the shipped table and definitions (`cli.py:136-145`); the header has no timestamp (`tests/estimate/test_estimate_table.py:25-35`) |

## Summary

- **Total findings**: 7
- **ADDRESSED**: 5
- **UNADDRESSED**: 2
  - HIGH: 1 (INV-001)
  - MEDIUM: 1 (INV-002)
  - LOW: 0

Judge note: before the probe ran, the judge had independently noticed the INV-001 flaw while checking Task 3 (the same pattern as QA-02) and confirmed it by reading Task 1's text and reasoning over the code; the fault-finder confirmed it from the code without being told which task to look at.
