# Invariant Probe Results

## Round 2.5: Fault-Finder Analysis

Fault-finder: independent agent (opus class, not an advocate); read-only; ran no tests. Every cited file and line was read in its session.

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | state_variables | Pin-table line numbers the plan cites are right (291, 292, 294, 47, 172); table holds 54 entries | ADDRESSED | LOW | tests/agents/test_agent_frontmatter_policy.py:47, 172-176, 248-302; 54 agent files |
| INV-002 | count_divergence | Row count goes 58 to 57 to 52; handled_elsewhere lines are 498, 500, 512, 513, 514; the `.dev` copy is tracked and byte-identical | ADDRESSED | LOW | tests/skills/fixtures/review_severity_cap_edits.yaml:110-151; tests/skills/test_review_severity_rule.py:285; `cmp` and `git ls-files` |
| INV-003 | state_variables | Adding `--tag v6.1.0` lists nothing new except the removed agents | ADDRESSED | MEDIUM | src/superclaude/cli/install_retired_data.py:11; no deletions between v6.1.0 and HEAD under agents; the only problem is the plan line 24 wording |
| INV-004 | guard_conditions | `rf_team_lead_text` has exactly four users | ADDRESSED (consensus blocker) | HIGH | tests/audit/test_dnsp_all_agents_fail_bypass.py:376, 396, 403, 645 |
| INV-005 | guard_conditions | Rewriting only "live teammate" template sentences clears the zero-match searches | ADDRESSED (consensus finding), evidence reaches further | MEDIUM | non-teammate occurrences also in agent_template_analysis.md:684 (`recipient: "rf-team-lead"`) and in the modularization templates pipeline-complete_report_template.md (lines 5, 22, 24, 29, 48, 58-127) and track-scope-map_template.md (lines 5-99) |
| INV-006 | interaction_effects | Copying the Fix Cycles line into rf-analyst, rf-qa, rf-qa-qualitative trips a line scanner | ADDRESSED (checked, no gap) | LOW | tests/skills/test_review_severity_rule.py:310-358, :437; tests/skills/test_review_old_rule_scan.py; tests/audit/test_severity_floor_unweakened.py:97-151; tests/skills/test_review_prompt_overrides.py:217-226 |
| INV-007 | interaction_effects | "Directly after the bullet" is unambiguous, count check returns 1 per file | ADDRESSED (checked) | LOW | rf-analyst.md:75-76, rf-qa.md:83-84, rf-qa-qualitative.md:84-85 |
| INV-008 | interaction_effects | Line numbers cited in Tasks 4 and 5 still hold after earlier tasks' edits | UNADDRESSED | LOW | Task 3 deletes whole lines (rf-task-researcher.md:40, :59, rf-assembler.md:47), shifting later refs; inserting after rf-qa.md:83 moves 419 to 420; searches still work, only citations go stale |
| INV-009 | collection_boundaries | Shrinking lists become empty or stop checking | ADDRESSED (checked) | LOW | `_MEMORY_PROJECT` stays non-empty; tests/agents/test_tavily_tool_parity.py:132-146 still finds 5 rf-* files; no test pins an agent count |
| INV-010 | sufficiency_challenge | `make verify-sync` passes after an agent is deleted | ADDRESSED (Constraints line 21) | LOW | Makefile:218-224, 296-300 |
| INV-011 | sufficiency_challenge | The 5.0.0-install upgrade test survives retiring rf-task-executor | ADDRESSED (checked) | LOW | tests/cli/test_install_retired_files.py:604-664, 99-103 |
| INV-012 | sufficiency_challenge | The Task 1 page stays accurate after Tasks 3 to 5 | UNADDRESSED | LOW | plan lines 32 and 41 promise a row for each of the 54 files; no later task updates the page; no test checks it |
| INV-013 | guard_conditions | Tasks 3 and 5 searches catch a hit in tests/audit/test_hidden_input_guard.py that the plan does not clear | ADDRESSED (checked) | LOW | test_hidden_input_guard.py names only the builder (lines 12, 63, 83, 96, 150, 157), cleared by Task 4; docs/developer-guide/review-severity-rule.md:68 is the row Task 5 edits |

## Summary

- **Total findings**: 13
- **ADDRESSED**: 11
- **UNADDRESSED**: 2
  - HIGH: 0
  - MEDIUM: 0
  - LOW: 2 (INV-008, INV-012)
- Gate result: no HIGH or MEDIUM UNADDRESSED invariant; convergence is not blocked by the invariant gate. INV-008 and INV-012 are carried into the merged card as Notes; INV-005 extends the template finding.
