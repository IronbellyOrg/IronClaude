# Codegraph grounding: TASK-WF-buildI2ERequest-20261215-213322

## Run state

- index_state: fresh (`codegraph_status`: 5702 files indexed, 0 added, 0 modified, 0 removed since the index)
- checked_at: 2026-12-15T21:33Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
- projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
- access mode: MCP tools (`mcp__codegraph__*`)
- graph tokens: none

## Resolved symbols

The source names code in `src/superclaude/skills/sc-iteration-plan-protocol/scripts/`. The five lookups below were resolved with `codegraph_search`; every other cited line of the source is re-read by the task that uses it (the source's own rule), so it is not resolved here.

- `worker_ids_for`: `scripts/lib/workers.py:636` (matches the verification's `workers.py:636-642`)
- `failed_jobs_stall`: `scripts/lib/workers.py:589` (matches `workers.py:588-595`)
- `install_hashes`: `scripts/lib/state.py:663` (matches `state.py:663-678`)
- `check_install`: `scripts/lib/state.py:687` (matches `state.py:687-691`)

## Dependents

The work edits text, so the dependents are the files that read the text:

- `tests/skills/test_iteration_plan_protocol.py` (pinned phrase lists `REF_PHRASES`, `SKILL_PHRASES`, `MAP_CONDITIONS`, `SELECT_CONDITIONS`, `ASSIGN_PHRASES`; the table-equals-data test for `SKILL.md` and `data/error-codes.json`; the eight names the ClickUp skill's tests import)
- `tests/commands/test_iteration_plan_command.py` (`CORRECTED_SENTENCES`, `COMMAND_ONLY_SENTENCES`, `GUIDE_ONLY_SENTENCES`; reads the command and `docs/user-guide/commands.md`)
- `tests/skills/test_iteration_plan_return_contract.py` (reads `refs/return-contract.md`)
- `docs/designs/sc-iteration-plan.md` and `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md` (design copies that restate error rows and a few sentences)
- `refs/apply.md` also names `E-ITER-KIND-NOT-APPROVED` (a hit of `git grep`), so the F5 fix reaches it
- `make sync-dev` copies the skill and command to `.claude/` (never staged)

## Pre-check

All 41 files the 13 tasks name (the 12 refs, `SKILL.md`, the three data files, `iterplan.py`, 24 lib scripts, the command, the guide, both design copies and the three test files) exist. The symbols resolved above match the line numbers the plan cites. The dependents listed above are each named by a task (tests by Task 10, design copies by Task 9, `refs/apply.md` by Task 6). Dependents no task names: `tests/skills/iteration_plan/` unit tests read the code, not the text, so they need no edit.
