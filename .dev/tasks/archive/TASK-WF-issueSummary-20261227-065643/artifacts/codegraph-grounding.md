## Run state

index_state: fresh (latest indexed 2026-12-27T06:50:45Z, 0 changes); worktree_root and projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1968; access: MCP codegraph_status.

## Resolved symbols

- sweep/scope.py `project_scope`, `ProjectScope.contains` (read in full)
- asks/relay.py `_project_key`, `own_project_keys`
- scripts/worktree_cleanup.py `main` (line 6397); `orca worktree rm` at line 5524
- cli/install_hooks.py `_FRESHNESS_SCRIPTS`; hooks/hooks.json

## Dependents

- hooks.json and `_FRESHNESS_SCRIPTS`: tests/cli/test_install_hooks.py, tests/unit/test_cli_install.py, tests/hooks/*_registration.py (Grep)

## Pre-check

Named files were read or found by Grep this run; new files: coordinator-project-guard.py (two copies) and its test.
