# Codegraph grounding

## Run state

index_state: fresh (7188 files, 0 changes since index); access: mcp; checked_at: 2026-12-27T05:13Z; worktree_root and projectPath: the checkout root; no graph token. Note: the status listed files still pending sync outside the installer files.

## Resolved symbols

- `backup_if_differs`, `same_content`, `_backup_target`: src/superclaude/cli/install_keep.py (read whole, 63 lines)
- `install_core_files` (install_core.py:36), `install_commands` (install_commands.py:16), `install_agents` (install_agents.py:17), `install_templates` (install_templates.py:32), `_copy_tree` (install_user_setup.py:92): copy blocks read

## Dependents

- `_copy_tree`: `install_rules` (install_user_setup.py:189), `install_output_styles` (:233)
- `install_rules`, `install_output_styles`: `install_user_setup` (:713, :714)
- The four `install_*` functions keep their signatures, so their callers are unaffected.
- Tests of the step: tests/cli/test_install_keep.py, tests/cli/test_update_command.py, tests/cli/test_settings_write_safety.py, tests/cli/test_install_user_setup.py

## Pre-check

Each task's files exist and its symbols resolve (lines read in this run). Tasks named: 3; listed dependents real: yes; unnamed dependents of touched symbols: none found.
