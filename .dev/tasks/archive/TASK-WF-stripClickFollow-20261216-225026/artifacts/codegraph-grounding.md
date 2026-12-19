# Codegraph grounding

## Run state

index_state=fresh access=mcp checked_at=2026-12-16T22:51Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1 projectPath=/home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1 (codegraph_status: 4666 files, 0 changes since index)

## Resolved symbols

All five tasks edit Markdown or test constants. Resolved by Read and Grep (the targets are text sections and two module constants): `TABLE_FORMS` and `USAGE_FLAGS` in `tests/commands/test_iteration_clickup_command.py`; `check_*` functions and the paired-negatives block in `tests/skills/test_iteration_clickup_protocol.py`; the sections named in `./source.md` in `SKILL.md`, the command, `docs/user-guide/commands.md` and `docs/designs/sc-iteration-clickup.md`.

## Dependents

- `USAGE_FLAGS` and `TABLE_FORMS` are used only by `check_usage`, `check_examples` and `check_removed_flag` of the same test file.
- The command's Boundaries are compared with `SKILL.md` by `check_boundaries`; Task 1 does not touch Will Do or Will Not Do.
- `tests/skills/test_iteration_plan_protocol.py` is imported by the protocol test and is not edited.

## Pre-check

Files named by the tasks exist; the removed tests, the three design page statements and the `--take-over` text were found at the places the source gives (Grep). No dependent is left unnamed.
