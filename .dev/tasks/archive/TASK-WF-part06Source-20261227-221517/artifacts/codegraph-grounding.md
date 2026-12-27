# Grounding

## Run state

index_state: fresh
checked_at: 2026-12-27T22:15:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1775
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1775
access: mcp
graph:no-match (the changed code is shell, which the index does not cover; Grep and Read used)

## Resolved symbols

- `src/superclaude/hooks/scripts/freshness-pre-edit.sh:13,104-112,117-125,139-141`
- `src/superclaude/hooks/scripts/freshness-user-prompt.sh:87-105,221-261`
- `src/superclaude/cli/install_hooks.py:41-53` (`_FRESHNESS_SCRIPTS`)
- `tests/cli/test_install_hooks.py:93`, `tests/unit/test_cli_install.py:126`

## Dependents

- `_FRESHNESS_SCRIPTS`: the installer copy loop and the registration check of `make verify-sync`.
- `changes.jsonl`: written only by `freshness-file-changed.sh`; read by the two hooks above.
- `external_change_seen`: no reader besides documents and one eval suite comment.
