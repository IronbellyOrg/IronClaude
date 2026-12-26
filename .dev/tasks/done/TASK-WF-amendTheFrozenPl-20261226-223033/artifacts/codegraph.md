# Codegraph run state (one readiness check for this run)

- index_state: fresh (0 added, 0 modified, 0 removed since the index)
- access: mcp
- checked_at: 2026-12-26T22:37:25Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1673
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1673

The only delivery file is a Markdown document (`.dev/eval-workspaces/exp-claim-preflight/plan.md`). No code symbol is changed, so no caller or dependent lookup applies. The one program that reads the document is `plan_texts` in `collect.py` of the same folder; Task 9 checks that its result is unchanged.
