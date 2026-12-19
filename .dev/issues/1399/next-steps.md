/model claude-gw-tier1b (use claude-gw-tier2 when tier1b is not in your /model list)

# Next steps for #1399

Plan boundary: after step 1
Stage: debug
Level: full

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:troubleshoot "Issue #1399: after a workspace restart the coordinator session is not resumed and coordinator sessions multiply (coordinator-ensure launches a fresh session; the ironclaude-ask-net automation starts a new session every 5 minutes). Owner acceptance: restart this workspace and have the same coordinator session resumed, owning all worktrees, everything consolidated under its Orca run." --type deployment --depth deep --fix`
   - Input: `@.dev/issues/1399/issue-summary.md`
   - Also read: `@.dev/issues/1399/accuracy-check.md`, `@.dev/issues/1399/analysis/analyze-coordinator-ensure.md` and the evidence folder `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/troubleshoot/deployment-multiple-coordinator-sessions-after-restart-20261215140943/`
   - The owner typed `--depth deep --fix` (2026-12-15); `--fix` builds the plan through `/sc:workflow`.

- Effort estimate: 5.08 hours
