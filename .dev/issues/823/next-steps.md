/model claude-gw-tier1b (use claude-gw-tier2 when claude-gw-tier1b is not in your /model list)

# Next steps for #823

Plan boundary: after step 1
Stage: plan
Level: full --submit

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:workflow @.dev/issues/823/issue-summary.md --depth standard --handoff none`
   - Input: `@.dev/issues/823/issue-summary.md`, `@.dev/issues/823/accuracy-check.md` and `@.dev/issues/823/analysis/analyze-issue-watcher-setup.md`
   - Stage `plan` stops at the tasklist package. The rewrite itself waits on live-test steps U5, U9 and U11 (they need the Orca restart) and on three open owner decisions; the plan must list those as gates and must not invent their results.

- Effort estimate: 24 hours
