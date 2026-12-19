# Codegraph grounding

## Run state

- index_state: fresh
- access: mcp
- checked_at: 2026-12-16T19:53:00Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1
- projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1
- tokens: none (the index is Python and YAML only, so markdown files of the skill are read with Read and Grep, the floor)

## Resolved symbols

- tests/skills/iteration_clickup/test_inputs_contract.py: `check_read_section` (line 489), `check_driver_uses` (587), `check_tmp_clause` (609), `check_driver_plan_run_paths` (700), constant `RETURN_CONTRACT_REF` (455), `READ_SECTION_BREAKS` (522) (codegraph_search, then Grep).
- tests/skills/test_iteration_clickup_protocol.py: `check_steps_refs` (239), `check_lead_sentence` (265), `check_not_built` (285), `check_error_codes` (312), `check_codes_named_in_tests` (353), `check_headings` (168).
- Markdown files (SKILL.md, refs, command, design page, developer guide) are not indexed: Glob, Grep and Read.

## Dependents

- `check_steps_refs`: 7 callers, all in tests/skills/test_iteration_clickup_protocol.py (lines 597, 697, 804, 814, 820, 826, 834); shown 7 of 7 (codegraph_callers); all are tests in the same file, call sites not individually confirmed (def-line resolution).
- `check_read_section`, `check_driver_uses`, `check_tmp_clause`, `RETURN_CONTRACT_REF`, `READ_SECTION_BREAKS`: used only inside tests/skills/iteration_clickup/test_inputs_contract.py (Grep over tests/, lines 455-783). Nothing imports tests/skills/test_iteration_clickup_protocol.py.
- Deleted refs (errors, files, read, derive, rollover, handmade, import, approve, apply) are named in: SKILL.md, refs/intake.md, refs/preview.md, refs/derive.md, refs/handmade.md, refs/apply.md, docs/designs/sc-iteration-clickup.md, tests/skills/test_iteration_clickup_protocol.py (Grep `refs/(import|read|derive|rollover|handmade|approve|apply|errors|files)`). tests/skills/test_iteration_plan_protocol.py and the planning skill name their own refs/files.md, a different file.
- SKILL.md and the command are read by tests/skills/test_iteration_clickup_protocol.py, tests/commands/test_iteration_clickup_command.py (Will/Will Not equality) and tests/skills/test_worker_contract.py (never-a-worker lists).

## Pre-check

(Written by Wave 4.)
