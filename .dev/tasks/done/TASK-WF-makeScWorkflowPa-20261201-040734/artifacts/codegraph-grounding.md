# Codegraph grounding

## Run state

- index_state: stale (the codegraph status of 2026-12-01 reports pending references from an interrupted index run)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-898
- access mode: Grep, Glob and Read floor. The change is to protocol text, not to code symbols.

## Resolved symbols

- Wave 4 reflect call text: src/superclaude/skills/sc-workflow-protocol/SKILL.md, lines 91 and 93 (read in this session)
- Tracked plugin mirror of the same file: plugins/superclaude/skills/sc-workflow-protocol/SKILL.md (Wave 4 lines 87 to 95 identical to src, checked with diff)
- Existing guards: tests/commands/test_workflow_command.py, functions `test_wave_4_names_the_nested_reflect_directory_under_unattended`, `test_final_reflect_pre_precedes_contract_and_handoff`, `test_plugin_mirror_matches_src`

## Dependents

- Any other file that quotes the call text `/sc:reflect --mode pre --spec <pkg>/source.md --tasklist <pkg>/<id>.md` (Grep): tests/commands/test_workflow_command.py only asserts the substring, so a clause added after it keeps that test passing.

## Pre-check

- 3 tasks: files exist, guard tests resolve, 0 unnamed dependents.
