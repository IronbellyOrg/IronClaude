---
adversarial_status: partial-inline
note: debate run inline by one agent; no independent judges, no convergence score computed
---
# Merged requirements
1. Remove `memory: project` from rf-qa, rf-qa-qualitative, rf-analyst, rf-assembler, rf-team-lead, rf-task-executor; bodies byte-identical (P2).
2. Add a test that only rf-task-builder and rf-task-researcher declare `memory:`.
3. Phase 2 (owner approval, after a reader check): shrink the orchestrator section in three agents with rewritten DNSP tests (P3).
4. Reject on-demand phase loading for gate agents (P1).
5. Hand rank 1 / 2 / 3 / 4 the larger levers found: tools allowlists, Skill removal from leaf reviewers, CLAUDE.md size, omitClaudeMd.
