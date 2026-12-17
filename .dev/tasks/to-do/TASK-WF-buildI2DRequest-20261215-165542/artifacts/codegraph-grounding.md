# Codegraph grounding

## Run state

- index_state: fresh (codegraph_status: 0 added, 0 modified, 0 removed)
- checked_at: 2026-12-15 UTC
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
- note: the work is text edits to markdown refs and tests; the lookups used the Grep and Read floor (the request names every file and line itself).

## Resolved symbols

- S/refs/*.md (sixteen refs), S/SKILL.md, S/data/error-codes.json, src/superclaude/commands/iteration-plan.md, docs/user-guide/commands.md: exist (listed at the start of the run).
- S/scripts/lib/*.py named by each task: exist (listed at the start of the run).

## Dependents

- tests/skills/test_iteration_plan_protocol.py pins refs and the error table (REF_PHRASES, MAP_CONDITIONS, SELECT_CONDITIONS, ASSIGN_PHRASES, SKILL_PHRASES).
- tests/skills/test_iteration_plan_return_contract.py, tests/commands/test_iteration_plan_command.py, tests/docs, and the ClickUp tests (eight imported names).

## Pre-check

- Pending, written after the plan review.
