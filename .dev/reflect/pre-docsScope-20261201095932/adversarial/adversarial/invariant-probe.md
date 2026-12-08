# Invariant Probe Results

## Round 2.5 — Fault-Finder Analysis (opus; full text in debate-transcript.md "Round 2.5")

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | interaction_effects | A closing commit task captures the finished package | UNADDRESSED | HIGH | `sc-implement-protocol/refs/managed-workspace.md:46-70` (final review and archive run after the last task; move to `done/` needs a new `git add`, `:36`); `src/.../refs/commit-step.md:139` |
| INV-002 | guard_conditions | The executor will carry out a plan step that commits | UNADDRESSED | HIGH | `.claude/commands/sc/implement.md:101`, `~/.claude/commands/sc/implement.md:100`, `managed-workspace.md:72,76`; installed skill has no `refs/commit-step.md` |
| INV-003 | interaction_effects | Bare `git diff` checks still mean something after a commit | UNADDRESSED | HIGH | Plan lines 56, 70, 81 use bare `git diff`; `managed-workspace.md:55` |
| INV-004 | collection_boundaries | Adding `test_issue_protocol.py` by name completes Task 1's test set | UNADDRESSED | MEDIUM | `tests/skills/test_issue_worker_agents.py:420` also reads every ref by glob |
| INV-005 | state_variables | The test enforces none of the 12 tier1b lines | UNADDRESSED | MEDIUM | `tests/skills/test_model_alias_policy.py:348` pins `audit-scanner` |
| INV-006 | guard_conditions | `uv run ruff` matches CI | UNADDRESSED | MEDIUM | `pyproject.toml:50-54` pins `ruff==0.15.20`; `.venv/bin` has no ruff |
| INV-007 | guard_conditions | The no-picker-id rule needs no check | UNADDRESSED | MEDIUM | `test_model_alias_policy.py:110,251-266` does not scan `docs/` |
| INV-008 | sufficiency_challenge | The Task 5 fix makes the note accurate | UNADDRESSED | MEDIUM | `sc-workflow-protocol/refs/remediation.md:71`; `inventory:17,24,34` |
| INV-009 | collection_boundaries | It is clear which paths the commit includes | UNADDRESSED | LOW | untracked `.dev/reflect/pre-docsScope-*`, `.dev/issues/916/docs-scope.md`, `result.md` |
| INV-010 | count_divergence | `grep -h "^model:"` equals the test's frontmatter read | UNADDRESSED | LOW | grep counts any line; test reads the header only (`:122-135`) |
| INV-011 | count_divergence | The exact counts 14/2/2/2/32 hold | ADDRESSED | — | live agent files |
| INV-012 | collection_boundaries | Limiting searches to `*.py` removes non-test files | ADDRESSED | — | Task 3 search on `*.py` returns only test files |

## Summary

- **Total findings**: 12
- **ADDRESSED**: 2
- **UNADDRESSED**: 10
  - HIGH: 3
  - MEDIUM: 5
  - LOW: 2

## Status after merge (Step 4)

| ID | Resolution in the merged verdict |
|----|----------------------------------|
| INV-001, INV-002, INV-003 | Resolved together: the consensus remedy "add a commit task" is rejected. C-003 becomes a Medium plan-text fix: the plan states that the commit is made after `/sc:implement` archives the package, not by a task. With no commit inside the run, the bare `git diff` checks stay valid (INV-003) and no step asks the executor to commit (INV-002). |
| INV-004 | Medium finding M6: widen the Task 1 test set (all `tests/skills/test_issue_*.py`, `*.py` only) |
| INV-005 | Folded into blocking finding M3: Task 1 lists `audit-scanner` as enforced by the test, the other 11 as true today |
| INV-006 | Medium finding M8: pin `ruff==0.15.20` in the Constraints |
| INV-007 | Folded into blocking finding M1: the check searches the whole developer-guide paragraph for `claude-gw-` |
| INV-008 | Folded into Medium finding M7 (Task 5 qualifiers, plus the `CLAUDE_CODE_SUBAGENT_MODEL_FORCE` caveat) |
| INV-009, INV-010 | Notes (staging list; derived counts recorded under M2) |
