# codegraph run state (/sc:implement, one check per run)

index_state: fresh
access: mcp
checked_at: 2026-12-26T00:57:41Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1671
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1671

Note: every delivery file lives under .dev/eval-workspaces/exp-find-then-disprove/. The three changed symbols of Task 1 (_text, read_records_raw, _HEADER in ftd/formats.py) are used only inside that folder; their users were read with Grep and Read. The two imported names (_PATTERNS, _KEY_OPEN in src/superclaude/cli/review/handoff/safety.py) are read, not changed.
