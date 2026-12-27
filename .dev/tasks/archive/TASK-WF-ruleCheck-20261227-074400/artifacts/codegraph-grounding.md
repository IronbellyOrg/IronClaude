## Run state

index_state: stale. access: floor (the files under work are in `.dev/`; Grep and Read only). checked_at: 2026-12-27T07:44:00Z. worktree_root and projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1666. Token: graph:stale.

## Resolved symbols

- `expcost/record.py:184` `_totals_check(session_path, own, with_helpers)`; called at `record.py:230`.
- `expcost/record.py:175` `_by_requested`.
- `expcost/sessions.py:469` `helper_files`; `:84` `replies`; `:113` `merge_replies`; `:135` `running_totals`.
- `expcost/explore.py:101` `main`.

## Dependents

`_totals_check`: `record.rows`. `_by_requested`: `_totals_check`, `explore.compare`. The plan changes none of them; it only calls them.

## Pre-check

Files named for reading exist; the two new modules and tests do not exist yet. No task changes an existing symbol.
