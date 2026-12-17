/model claude-gw-tier1b (use claude-gw-tier2 when tier1b is not in your /model list)

# Next steps for #1188

Plan boundary: after step 1

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:workflow @.dev/issues/1188/issue-summary.md --depth standard --handoff none`
   - Input: `@.dev/issues/1188/issue-summary.md` (also read `@.dev/issues/1188/accuracy-check.md` and `@.dev/issues/1188/analysis/analyze-agents.md`: the mention list in the issue is out of date)
2. `/sc:implement <plan path printed by step 1>`

- Effort estimate: 8 hours
- Default row not used: feature, medium (brainstorm then design adds nothing here; the issue already names the six files, the fix steps and the pass checks, so the routing guide's simple-plan row fits).
