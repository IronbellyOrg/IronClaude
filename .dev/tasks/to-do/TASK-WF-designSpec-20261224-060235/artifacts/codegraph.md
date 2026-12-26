# codegraph run state

index_state: fresh
access: mcp
checked_at: 2026-12-24T06:08:47Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1720
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1720

run: resume (row P, operator review of T1)
index_state: fresh
access: mcp
checked_at: 2026-12-24T19:08:41Z

run: T2 (after the update to integration d529264c8)
index_state: stale
access: mcp
graph:stale (status lists files still being indexed; Grep and Read floor used)
checked_at: 2026-12-25T01:37:00Z

run: T3 to T8 (after the update to integration 46dd933c7)
index_state: fresh
access: mcp
checked_at: 2026-12-25T01:54:18Z

run: T9 (after the update to integration 62c0bbaaf)
index_state: not checked (Grep and Read floor used)
access: none
graph:stale (not checked right after the branch update; floor used)
checked_at: 2026-12-25T04:53:21Z
