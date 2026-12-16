# Codegraph grounding

## Run state

- index_state: fresh
- access: mcp
- checked_at: 2026-12-16T22:29:30Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
- projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
- tokens: none (the status answer read "Changes since index: 0 added, 0 modified, 0 removed"; markdown files are not indexed, so the graph says nothing about the prose files of this plan)

## Resolved symbols

The source names prose files (not indexed) and these code points, read with Grep and Read as the floor:

- `abandon_started` in `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workers.py:599-616` (graph: one caller)
- `_worker` in `src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:837` (the take-over branch)
- `WAIT_CODES`, `prints_block` in `scripts/lib/closeout.py:65-72`; `_status` in `scripts/iterplan.py` (the `--stop` wait branch, about line 2503)
- `apply.py:85` (`review.refuse_while_blocking` in the approved write); `intake.py:655-680` (the amend refusals)
- test helpers `DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section`, `_table_rows` of `tests/skills/test_iteration_plan_protocol.py`

## Dependents

- `abandon_started`: caller `_worker` (`scripts/iterplan.py:837`); no task changes code, so nothing to keep working.
- `tests/skills/test_iteration_plan_protocol.py` is imported by `tests/commands/test_iteration_plan_command.py` (`DENY_BRANCHES`, `DENY_NAMES`) in this checkout, and by the ClickUp skill's tests in another worktree (`iteration-clickup-build-c1`, the eight names): Task 9 keeps all eight importable.
- The command test header `OPTIONS_HEADER = ["Flag", "Takes", "Default", "Meaning", "Needs or refuses"]` (`tests/commands/test_iteration_plan_command.py:119`) follows the fifth column of the command: Task 10 changes it to follow Task 2.
- Two scratch scripts under `.dev/brainstorms/20261209-iteration-planning-skill/probe-i2d` and `probe-i2e` name the protocol test; they are not tests and are not run by it.

## Pre-check

Checked with Grep, Read and one `codegraph_callers` call (index fresh) before the reflect call: the files each task names exist (the skill's `SKILL.md`, its 12 refs, `data/error-codes.json`, the command, the user guide, the design page, the two test files, and the exemplar files `tests/skills/test_closeout_protocol.py`, `tests/skills/test_issue_protocol.py`, `tests/commands/test_closeout_command.py`); the code lines the tasks cite resolve (`workers.py:599` is `abandon_started`, `iterplan.py:1083` is the `waiting` list of `check cards`, `apply.py:85` is `review.refuse_while_blocking`, `closeout.py:65-72` holds `WAIT_CODES` and `prints_block`). Dependents of the touched symbols that no task names: none in this checkout; the other worktree's copy of the command test (`iteration-clickup-build-c1`) and the two scratch probe scripts under `.dev/brainstorms/20261209-iteration-planning-skill/` are outside the plan. No `graph:*` token was needed.
