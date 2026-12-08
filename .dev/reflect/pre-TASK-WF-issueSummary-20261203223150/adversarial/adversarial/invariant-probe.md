# Invariant Probe Results

## Round 2.5: Fault-Finder Analysis

Fault-finder: independent agent (opus class, not an advocate). It checked each row against the repo with read-only git grep, Read and sed and ran no tests. The orchestrator re-verified INV-006, INV-011 and INV-012 itself.

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | state_variables | Deleting an agent file with its `_BODY_SHA256` entry keeps the frontmatter policy test green | ADDRESSED | LOW | tests/agents/test_agent_frontmatter_policy.py:310-316; Tasks 3 to 5 delete both |
| INV-002 | state_variables | Committed retire data stays equal to generator output after each removal | ADDRESSED | LOW | scripts/gen_retired_install_data.py:110-129; tests/cli/test_install_retired_files.py:127-132; test is skipped when tag v5.0.0 is missing (:49-53), so a shallow CI clone would not catch a missed regeneration |
| INV-003 | state_variables | Retire step only removes copies whose bytes match a release tag (NEW-1) | ADDRESSED | MEDIUM | commits 345cd3880 and 125e03473 changed the three agents after v6.1.0 (orchestrator re-ran `git log v6.1.0..HEAD`); how installs reach users not checked |
| INV-004 | state_variables | Only test_dnsp_all_agents_fail_bypass.py pins the Fix Cycles text (NEW-2) | ADDRESSED | MEDIUM | the inlined rule must match the fixture byte for byte; Task 5's short pytest list is enough |
| INV-005 | interaction_effects | The rf-task-builder mentions in the hidden-input fixtures can be reworded file by file | UNADDRESSED | LOW | tests/audit/test_hidden_input_guard.py:207-214 requires header_empty_done.md and header_populated_done.md to have the same Execution Context sha256; both name rf-task-builder (header_empty_done.md:50, header_populated_done.md:53) so both edits must be identical |
| INV-006 | guard_conditions | After Task 4, `git grep -n "template 02\|02_mdtm_template_complex" -- src/superclaude/agents` prints nothing (plan Task 4) | UNADDRESSED | HIGH | rf-team-lead.md:351, :418, :462 still match and the file is deleted only in Task 5; no debate file mentions "template 02" |
| INV-007 | guard_conditions | Task 2's `git grep tech-research rf-qa.md` passes after rewording line 308 only | ADDRESSED | LOW | line 308 is the only match; no test pins that text |
| INV-008 | guard_conditions | A stale `.claude/agents` copy breaks the agent policy tests | ADDRESSED | LOW | `_AGENT_DIRS` covers only src and plugin (test_agent_frontmatter_policy.py:16-19); only `make verify-sync` is affected |
| INV-009 | count_divergence | 54 agents and nothing else pins that number | ADDRESSED | LOW | `git ls-files src/superclaude/agents` gives 56 entries minus README.md and `__init__.py`; the 58-row pin is separate (consensus finding) |
| INV-010 | collection_boundaries | An empty list or a shrinking list still behaves | ADDRESSED | LOW | RETIRED_AGENTS from empty to 3 entries handled (generator line 177; install_retired_files.py:187,200); `_MEMORY_PROJECT` over existing files; five rf-*.md files remain for tests/agents/test_tavily_tool_parity.py:133,146 |
| INV-011 | interaction_effects | Retire data can travel with each removal PR while that PR's whole-word name grep prints nothing | UNADDRESSED | HIGH | the regenerated src/superclaude/cli/install_retired_data.py (RETIRED_AGENTS at :31) and the expected list in tests/cli/test_install_retired_files.py:170 carry the removed names as keys, so the plan's `git grep -n -w <agent> -- src tests plugins` matches them; the grep needs exclusions for those two files |
| INV-012 | interaction_effects | Reordering the three removal PRs fixes the name-grep failures | UNADDRESSED | MEDIUM | the three agents name each other (orchestrator count: executor names builder 4 and team-lead 8; builder names executor 2 and team-lead 7; team-lead names executor 6 and builder 7), so every order leaves a failing name grep unless each grep excludes the files still pending removal, or all three go in one PR |
| INV-013 | interaction_effects | Tasks 2 and 5 both edit rf-qa.md, Tasks 3 to 5 edit rf-task-researcher.md, without breaking line references | ADDRESSED / UNADDRESSED cosmetic | LOW | Task 2 rewords line 308 in place; rf-task-researcher line numbers shift but the plan says to rewrite by sentence |
| INV-014 | interaction_effects | Template and rf-qa edits keep the review-rule bullets word for word | ADDRESSED | LOW | tests/skills/test_review_severity_rule.py:181-193 covers skill_template.md, rf-qa.md, rf-qa-qualitative.md; Tasks 4 and 5 run tests/skills |
| INV-015 | sufficiency_challenge | Tasks 3 to 5 pass in CI though their acceptance lists omit tests/cli | ADDRESSED | MEDIUM | tests/cli/test_install_retired_files.py:127-132 and the expected list at :170 fail once the first agent file is deleted |
| INV-016 | sufficiency_challenge | The plugin mirror needs no change | ADDRESSED | LOW | plugins/superclaude/agents holds no rf-* file; none of the three names appears under plugins |

## Summary

- **Total findings**: 16
- **ADDRESSED**: 11 (counting INV-013 as addressed for rf-qa)
- **UNADDRESSED**: 5 (INV-005, INV-006, INV-011, INV-012, INV-013 partly)
  - HIGH: 2 (INV-006, INV-011)
  - MEDIUM: 1 (INV-012)
  - LOW: 2 (INV-005, INV-013 cosmetic)
- Gate result: **CONVERGENCE BLOCKED**: 2 HIGH-severity UNADDRESSED invariant(s): INV-006, INV-011. At depth standard there is no Round 3, so the items are carried into the merged output as findings F-01 and F-06 and listed in `unaddressed_invariants` of the return contract; they were not debated in a further round.
- Warning (does not block): MEDIUM UNADDRESSED INV-012 (carried into F-01).
