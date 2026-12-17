/model claude-gw-tier1b (use claude-gw-tier2 when claude-gw-tier1b is not in your /model list)

# Next steps for #1030

Plan boundary: after step 1

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:troubleshoot "Closeout script steps do not refuse a pull request that has not merged, so a hand-run on an open pull request prints a result as if it merged" --fix --context .dev/issues/1030/issue-summary.md --scope src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`
   - Input: `@.dev/issues/1030/issue-summary.md`
   - After the report it offers to build the `/sc:workflow` package; accept, and it prints the `/sc:implement` command.
2. `/sc:implement <plan path printed by step 1>`

- Effort estimate: 12 hours
