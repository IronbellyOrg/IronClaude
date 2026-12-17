# Invariant Probe Results

## Round 2.5: Fault-Finder Analysis

The fault-finder (sonnet class, independent of both advocates) returned six entries. The orchestrator re-checked INV-001, INV-002 and INV-006 against the repository before filing them; the Status and Severity columns show the values after that check.

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | guard_conditions | Task 3 can reword rf-qa line 146 and still pass the DNSP wrapper-text guards | ADDRESSED | LOW | Fault-finder: the guards require literals such as R-122 and Path A in every wrapper source. Orchestrator check: in rf-qa.md those literals sit at lines 83 and 420, not in the line 146 paragraph, so Task 3's edit does not touch them; Task 3 already requires the Fix Cycles line to stay unchanged |
| INV-002 | interaction_effects | Tasks 10 to 12 can edit templates freely; only Task 8 warns about pinned fixtures | UNADDRESSED | LOW | Fault-finder: fixture rows name skill_template.md, three qa-research templates and both workflow templates. Orchestrator check: tests/skills/test_review_severity_rule.py:274-280 decides a row by text presence (`row["old"] in text or row["new"] not in text`), not by line number, so line shifts do not fail it; the remaining gap is that Task 12 has no pytest acceptance although it edits fixture-listed templates |
| INV-003 | state_variables | Stale dev copies of the six agents could fail `make verify-sync` | ADDRESSED | LOW | The dev agents folder is absent in this worktree (ls printed 0 entries); already covered by C-005 |
| INV-004 | count_divergence | The plan's counts are right and "20 agents" is the only stale count | UNADDRESSED | LOW | Counts verified (52 to 46 files, 45 agents, 17 blocked, 9 registry keys, 45 pins). Further "20" wording at tests/agents/test_agent_frontmatter_policy.py:142, 150, 155 and the test name `test_three_rf_agents_have_no_skill_tool` (line 210); same family as C-007 |
| INV-005 | collection_boundaries | An empty `_MEMORY_PROJECT` makes the memory test pass trivially | ADDRESSED | LOW | tests/agents/test_agent_frontmatter_policy.py:171-178 still asserts no agent has `memory: project`; the detector can still fail (lines 233-236) |
| INV-006 | sufficiency_challenge | Fixing exactly the consensus findings is sufficient for Task 17 to pass | UNADDRESSED | MEDIUM | The two downstream conditions the fault-finder named (INV-001, INV-002) did not hold after the orchestrator check. The orchestrator also grepped the repository root files, scripts, .github, Makefile and config files for the six names: no hits. Not proven sufficient (tests were not run); residual risk stays open and is recorded here |

## Summary

- **Total findings**: 6
- **ADDRESSED**: 3
- **UNADDRESSED**: 3
  - HIGH: 0
  - MEDIUM: 1 (INV-006, a non-blocking warning)
  - LOW: 2
- Convergence gate: no HIGH + UNADDRESSED item, so convergence is not blocked. The MEDIUM item is logged as a warning.
