# Codegraph grounding

## Run state

- index_state: fresh
- checked_at: 2026-12-14T19:46:00-06:00 (US Central)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/cap-removal
- projectPath: /home/coder/workspaces/worktrees/IronClaude/cap-removal
- access: MCP `codegraph_status` (5796 files indexed, 0 added, 0 modified, 0 removed since the index)
- tokens: none. Note: the symbols this plan touches are module constants and test functions whose uses are plain names in the same file, so the lookups below used Grep and Read, which are the floor and normal evidence.

## Resolved symbols

- `tests/skills/test_release_prep_protocol.py`: `test_skill_is_at_most_80_lines` (lines 56-57), `test_the_folder_holds_exactly_one_file` (lines 60-61); `FOLDER` and `TEXT` stay in use by other tests.
- `tests/commands/test_release_prep_command.py`: `test_command_is_at_most_70_lines` (lines 66-67).
- `tests/skills/test_release_testing_protocol.py`: constants `SKILL_CAP`, `PROMOTE_CAP`, `RUN_CAP` (lines 58-60); `test_line_caps_are_asserted` (lines 268-271).
- `tests/commands/test_release_testing_command.py`: `COMMAND_CAP` (line 15), `test_command_is_at_most_95_lines` (lines 124-125).
- `tests/skills/test_release_testing_templates.py`: `BODIES` (lines 28-40), `test_body_template_keeps_the_create_headings_and_markers` (lines 71-76), `test_check_fails_when_a_heading_is_removed` (unpack at line 89).
- `docs/designs/sc-release-testing.md`: lines 3, 13, 14, 29, 31-42, 44, 236, 398.

## Dependents

- `SKILL_CAP`, `PROMOTE_CAP`, `RUN_CAP`: used only at `tests/skills/test_release_testing_protocol.py:269-271` (Grep over `tests/`). `PROMOTE_MD` and `RUN_MD` stay in use at lines 576-1068 of the same file and must not be removed.
- `COMMAND_CAP`: used only at `tests/commands/test_release_testing_command.py:125`.
- `BODIES[name]` tuples: unpacked at `tests/skills/test_release_testing_templates.py:73` (`path, budget, marker`) and `:89` (`path, _, marker`); indexed at `:80` (`BODIES["test"][0]`). Dropping the middle element needs all three updated.
- `docs/designs/sc-release-testing.md` is not read by any test (Grep over `tests/` for the file name found no reader of its size text).

## Pre-check

Checked 14 Dec 2026, 7:50 PM US Central, with Grep (floor): all 9 tasks name files that exist; every quoted site of Task 8 resolves to its stated line of `docs/designs/sc-release-testing.md` (3, 13, 14, 29, 31, 44, 236, 398); the five test functions named by Tasks 3, 4, 5 and 6 are defined at the stated lines. No dependent of a touched symbol is left unnamed: the three `BODIES` readers are named in Task 7 and the readers of `PROMOTE_MD` and `RUN_MD` are kept. 9 of 9 tasks checked, 0 problems.
