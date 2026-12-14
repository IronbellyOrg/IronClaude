# Codegraph grounding

## Run state

index_state: fresh
access: mcp
checked_at: 2026-12-11T01:46:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/Coordinator
projectPath: /home/coder/workspaces/worktrees/IronClaude/Coordinator
tokens: graph:empty (the graph indexes python, javascript, typescript, yaml and liquid only; the target file is bash, so every lookup below is Grep and Read)

## Resolved symbols

- orca_tab_session: src/superclaude/skills/ccsession-tag/ccsession lines 744 to 775 (Grep for the definition, Read of the range)
- session_saved: src/superclaude/skills/ccsession-tag/ccsession lines 411 to 414
- lock_list: src/superclaude/skills/ccsession-tag/ccsession lines 544 to 566
- orca_tab_file: src/superclaude/skills/ccsession-tag/ccsession line 736
- orca_tab_reopen: src/superclaude/skills/ccsession-tag/ccsession lines 777 to 803 (reads the same tab files; not changed)
- test anchor: tests/unit/test_ccsession_tag.py line 2739, test_orca_tab_record_follows_the_launch_folder_and_worktree

## Dependents

- orca_tab_session is called once, by the --orca-tab-session dispatch at ccsession line 939; the hooks src/superclaude/skills/ccsession-tag/hooks/session-name.sh (line 233 to 236) and session-start.sh (through session-name.sh) invoke that flag.
- session_saved is called at ccsession lines 580, 767, 794 and 2501; this plan leaves session_saved unchanged and removes only its call at line 767.
- No test names orca_tab_session or --orca-tab-session directly.

## Pre-check

Checked 2026-12-11 on the floor (Grep and Read): both named files exist; the symbols orca_tab_session (744), orca_tab_reopen (777), session_saved (411), lock_list (544) and PROJECTS_DIR (168) resolve at the lines the plan cites; the test anchor is at tests/unit/test_ccsession_tag.py line 2739; Makefile has the sync-dev (109) and verify-sync (166) targets. Dependents of the touched function: one caller (line 939). No dependent of the touched symbols is left without a task.
