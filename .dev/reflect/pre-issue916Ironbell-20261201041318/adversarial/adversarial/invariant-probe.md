# Invariant Probe Results

## Round 2.5 — Fault-Finder Analysis

Fault-finder: one independent opus-class general-purpose agent, not an advocate. Input: emerging consensus after Round 2 (15 of 15 points agreed), Round 1 and Round 2 transcripts, diff-analysis.md. The evidence column is the fault-finder's own and was not debated; none of these findings was raised by any of the three cards, so none carries a card citation and none is a card finding.

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | sufficiency_challenge | The consensus fix lists every caller whose model choice interacts with the new `inherit` line by naming three agents (merge-executor, implement-retry-adviser, troubleshoot-analyst) | UNADDRESSED | HIGH | `sc-troubleshoot-protocol/SKILL.md:39` says the parent "may read a specialist definition for ... model metadata"; `:406` says to "preserve its ... model override"; lines about 384-389 and 45 name specialist lenses (root-cause-analyst, quality-engineer, refactoring-expert, system-architect, performance-engineer, security-engineer, devops-architect), all among the 32. After the change that metadata reads `inherit`, which a parent could forward as a per-call value. Orchestrator re-read `SKILL.md:39` and confirms the wording; the forwarding behaviour itself is runtime behaviour the fault-finder did not observe. No branch-trace.md exists; inline source enumeration only |
| INV-002 | sufficiency_challenge | "A caller that passes a per-call model" is unambiguous, so the list of three is fixed | UNADDRESSED | MEDIUM | `sc-adversarial-protocol/SKILL.md:471` gives debate-orchestrator "Highest-capability (opus preferred)" in the same role-card form as merge-executor (`:479`); only merge-executor also has a dispatch `model:` (`:1972`). The consensus does not define what counts |
| INV-003 | collection_boundaries | Searching `src/superclaude/skills` and `src/superclaude/commands` finds every caller | UNADDRESSED | LOW | `plugins/superclaude/skills/sc-implement-protocol/refs/retry.md:172`, `:187`, `:189` carry the plugin copy of the adviser caller text; the caller list at plan line 31 omits plugin copies |
| INV-004 | sufficiency_challenge | Non-markdown files and agent-to-agent dispatch add no callers | ADDRESSED | LOW | Search of all 32 names across `src/superclaude/**/*.{py,sh,json,yaml,yml}` found only comments and a cost-band description, none setting a model |
| INV-005 | guard_conditions | The plan's greps (`grep -L '^model:'`, `grep -l '^model: sonnet'`) select the same files as `_frontmatter_model` | ADDRESSED | LOW | `^\s*model\s*:` matches exactly 17 lines in the agents folder, all in frontmatter; no CR bytes; README.md has no frontmatter. Residual edge cases: an empty `model:` returns "" not None; `^model: sonnet` would also match a suffixed value such as `sonnet[1m]` (none today) |
| INV-006 | interaction_effects | Task 9's sentence "every agent file except README.md now states one explicit model" is true | UNADDRESSED | MEDIUM | Repo-root `agents/sc-*.md` (21 tracked files) holds 20 of the 32 agents with no `model:` line, and 20 of the 21 plugin copies will lack the line after the change (plan lines 21 and 87); no test compares them except the two byte-equality tests. The sentence needs scoping to `src/superclaude/agents/`, and must not imply the adviser runs on the caller's model |
| INV-007 | interaction_effects | Widening Task 11's pytest run is safe | ADDRESSED | LOW | `tests/audit/test_dynamic_enumeration_inv_010.py:399-407` compares source `rf-qa.md` with the `.claude/agents` copy and passes only after `make sync-dev`, which Task 11 runs first and CI runs before the suite (`test.yml:38` before `:47`) |
| INV-008 | count_divergence | The test-coverage gap equals "about 16-17 tests/audit files" | UNADDRESSED | MEDIUM | Tests that read agent files also sit outside `tests/audit`: `tests/troubleshoot/test_diagnostic_worker_contract.py:15`, `test_inline_fallback_parity.py`, five files under `tests/cli`, `tests/worktree_cleanup/test_facts.py`. The fix must be the whole suite. No test breaks today |
| INV-009 | count_divergence | Task 11's "33 in all" (plan line 137) can be checked as stated | UNADDRESSED | LOW | Counts are right (50 files, 49 agents, 17 with a model line, 32 without; 9+7+4+4+8). The staged list also holds the test file, docs page, `.dev/issues/916`, `.dev/tasks`, so 33 holds only when the check filters to `*/agents/*.md` |
| INV-010 | state_variables | Task 8's temporary removal of the line is fully undone | ADDRESSED | LOW | Plan line 103 checks the line is present, not where it sits; a restore to the wrong position is not caught, but a missing line is (new test) and a drifted adviser copy is (`test_task_workspace_lifecycle.py:922`) |

## Summary

- **Total findings**: 10
- **ADDRESSED**: 4
- **UNADDRESSED**: 6
  - HIGH: 1 (INV-001)
  - MEDIUM: 3 (INV-002, INV-006, INV-008)
  - LOW: 2 (INV-003, INV-009)

## Gate result

CONVERGENCE BLOCKED: 1 HIGH-severity UNADDRESSED invariant(s) detected
Blocking items: INV-001
These invariant violations must be resolved before convergence can be declared.
Action: Address the flagged items in a subsequent debate round or acknowledge as accepted risk.

WARNING: 3 MEDIUM-severity UNADDRESSED invariant(s) detected
Items: INV-002, INV-006, INV-008
These items do not block convergence but should be reviewed.

Handling in this run: depth is standard, so there is no Round 3 and no interactive user to accept the risk. INV-001 is recorded as an unaddressed invariant in the return contract, the status is `partial`, and the merged card carries a probe-notes section that points here and carries no new citations.
