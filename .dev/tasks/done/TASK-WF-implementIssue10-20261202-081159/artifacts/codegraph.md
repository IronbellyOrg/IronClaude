# Codegraph run state (one readiness check for this /sc:implement run)

- index_state: stale
- access: none (the codegraph MCP lookup tools are not listed in this session; the CLI `status` says the last index run never finished, 278,864 references awaiting resolution)
- checked_at: 2026-12-02T13:10:07Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1003
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1003
- tokens: graph:stale, graph:unlisted
- consequence: every step uses the Grep, Glob and Read floor. No `codegraph init`, `index` or `sync` was run.
