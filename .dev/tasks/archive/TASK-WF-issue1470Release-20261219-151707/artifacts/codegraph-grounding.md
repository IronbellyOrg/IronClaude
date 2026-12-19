# Codegraph grounding for TASK-WF-issue1470Release-20261219-151707

## Run state

- index_state: fresh
- checked_at: 2026-12-19T15:19:00Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1470
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1470
- access: mcp (codegraph_status answered "0 added, 0 modified, 0 removed"; search, node, callers and impact are listed)
- tokens: none

## Resolved symbols

- `scripts/release_prep.py`: `_facts` (line 659, the three-candidate printer to remove), `cmd_propose` (683, its only caller), `_leg_entries_kept` (839), `_section` (310), `_vt` (217), `_show` (305), `_tags` (221), `_git_failed` (242), `refuse` (186), `emit` (178), `LEGS` and `_run_legs` (1092).
- `scripts/gen_retired_install_data.py`: `_shipped_files` (82), `_shipped_skills` (110), `REPO`, `COMMANDS_DIR`, `COMMAND_EXCLUDE`, `AGENTS_DIR`, `AGENT_EXCLUDE`.
- `CHANGELOG.md` lines 7 to 37: six `###` headings under `[Unreleased]`, all already labelled `Changed:` or `New:`.

## Dependents

- `_facts`: one caller, `cmd_propose` (scripts/release_prep.py:683). No other file calls it.
- `_section`: callers `_leg_unreleased_empty`, `_facts`, `_leg_entries_kept`, `_tree_step`, `_leg_section_ok` in `scripts/release_prep.py`, and `_cut_changelog` in `scripts/release_prep_write.py:54`. The change leaves `_section` as it is.
- `_leg_entries_kept`: used only through the `LEGS` table of `_run_legs`; its tests are in `tests/release_prep/test_check.py`.
- Tests that hold unlabelled `### New` base fixtures that the new label check would fail: `tests/release_prep/conftest.py:56` and `:224`, `tests/release_prep/test_check.py:11,17,570,575,658,659,669,670`.
- Test that pins the three candidates: `tests/release_prep/test_propose.py:366` (`test_propose_readonly_no_version_prints_facts_and_picks_none`) and `:511`.
- Test that pins the import list of the script: `tests/release_prep/test_script_rules.py:141`.
- Prose-pinning tests of the owner-types-it wording: `tests/skills/test_release_prep_protocol.py` (the test at line 83 and the one at line 104) and `tests/commands/test_release_prep_command.py:95`.
- Existing numeric-sort test for 6.9.0 and 6.10.0: `tests/release_prep/test_propose.py:158`.

## Pre-check

Checked with codegraph (fresh) and Grep, 2026-12-19: every file the five tasks name exists; `cmd_propose`, `_leg_entries_kept`, `_section`, `_vt`, `_show` resolve in `scripts/release_prep.py`; `_shipped_files`, `_shipped_skills`, `REPO`, `COMMANDS_DIR`, `COMMAND_EXCLUDE`, `AGENTS_DIR`, `AGENT_EXCLUDE` resolve in `scripts/gen_retired_install_data.py`; the three prose-pinning tests and `test_propose_readonly_no_version_prints_facts_and_picks_none` exist under the names the plan gives; the fixture lines the plan lists still hold `### New`.
Dependents of the touched symbols that no task names: `tests/release_prep/test_script_rules.py` also pins that the script text types no concrete branch name and holds only read verbs (the new code must add neither), and `tests/skills/test_release_prep_runs_post_release.py` reads the skill text (named in Task 4's acceptance criteria). No other gap found.
