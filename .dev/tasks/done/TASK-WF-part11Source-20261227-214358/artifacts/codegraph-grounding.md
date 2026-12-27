# Codegraph grounding

## Run state

index_state: fresh
checked_at: 2026-12-27T21:44:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1775
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1775
access: mcp
note: the index was still syncing files after the branch switch; the reference search uses git grep.

## Resolved symbols

- src/superclaude/scripts/clean_command_names.py
- src/superclaude/scripts/README.md:7
- tests/unit/test_cli_install.py:156 (`_PACKAGE_RESOURCES["scripts"]`)

## Dependents

- No code imports or runs the file. `Makefile:130-131` copies only session-init.sh from that folder.
- The retire step (scripts/gen_retired_install_data.py) covers commands, skills and agents only.

## Pre-check

Files named by the task exist at 1fb9fea4f7. No dependent of the deleted file was found that the task does not name.
