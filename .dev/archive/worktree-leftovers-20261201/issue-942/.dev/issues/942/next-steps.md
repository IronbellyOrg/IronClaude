/model claude-gw-tier1b   (use claude-gw-tier2 when tier1b is not in your /model list)

# Next steps for #942

Plan boundary: after step 1

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:troubleshoot "Coordinators treat the grey autocomplete suggestion in a worker input box as unsent user text and do not prompt the worker" --fix --context .dev/issues/942/issue-summary.md --scope src/superclaude/core/WORKER-CONTRACT.md` (after the report it offers to build the `/sc:workflow` package; accept it, and it prints the `/sc:implement` command)
   - Input: `@.dev/issues/942/issue-summary.md`
2. `/sc:implement <plan path printed by step 1>`

- Effort estimate: 8 hours
