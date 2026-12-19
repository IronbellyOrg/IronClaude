# Codegraph grounding

## Run state

- index_state: fresh
- access: mcp
- checked_at: 2026-12-16T23:42:30Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
- projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
- tokens: none (the status answer read "Changes since index: 0 added, 0 modified, 0 removed"; markdown files are not indexed, so the graph says nothing about the prose files of this plan)

## Resolved symbols

The source names prose files (not indexed) and these code points, read with Read as the floor:

- `install_hashes`, `check_install`, `reset_config_baseline`, `refuse_if_stopped`, `hold`, `take_over` in `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/state.py:179-205` and `:663-723`; `quiet_status` at `:747`
- the worker wave start and end checks in `scripts/lib/workers.py:256-263` and `:500-509`
- `session_id` in `scripts/iterplan.py:240`; the lock gate in `_main` at `:390-400`; the `waiting` branch of `check cards` at `:1083-1100`
- `outcome_of`, `NEXT_UNBUILT` and the unbuilt-wave escalation in `scripts/lib/closeout.py:60`, `:250-256`, `:260`
- `check_cap` in `scripts/lib/qa.py:120-140`; `decide` and the repeat-run branch in `scripts/lib/apply.py:208` and `:478-481`; the `approved` branch of the ready check in `scripts/lib/readycheck.py:344-357`
- the test functions of `tests/skills/test_iteration_plan_protocol.py` (ten) and `tests/commands/test_iteration_plan_command.py` (nine), and the helpers `DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section`, `_table_rows`

## Dependents

- The Will Not bullet of `SKILL.md` and the Boundaries bullets of the command are compared by `test_boundaries_match_the_skill_will_do_and_will_not_do` (`tests/commands/test_iteration_plan_command.py:172`); a change to one must be made in the other.
- The error table of `SKILL.md` is compared with `data/error-codes.json` by code only (`test_every_error_code_is_in_the_skill_table_and_the_data_and_the_reverse`); a changed Behavior cell is not compared.
- `tests/skills/test_iteration_plan_protocol.py` is imported by `tests/commands/test_iteration_plan_command.py` (`DENY_BRANCHES`, `DENY_NAMES`) and by the ClickUp skill's tests in another worktree; this plan edits no test file.
- The design page is read by no iteration-plan test; `tests/docs/test_watcher_docs_wording.py` and the install tests read other files of `docs/`.

## Pre-check

Pending the reflect call (Wave 4); the files each task names exist (checked with Read of the lines the source cites at base 4cf7e6969).
