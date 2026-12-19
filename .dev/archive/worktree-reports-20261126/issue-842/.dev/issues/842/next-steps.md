/model claude-gw-tier2

# Next steps for #842

Plan boundary: after step 1

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:workflow .dev/issues/842/issue-summary.md --depth quick --handoff none`
   - Input: `@.dev/issues/842/issue-summary.md`
2. `/sc:implement <plan path printed by step 1>`
   - Input: the plan path printed by step 1. The change is the one scratch file `.dev/ll-obs/C.txt` holding the single line `observation C`. With `--submit`, commit it on the feature branch, push the branch and open one pull request through `/sc:pr-submit --monitor 3`. Never merge.

- Effort estimate: 1 hours
- Default row used: Feature, simple. `/sc:recommend` was not run for this disposable observation issue (the coordinator used the documented default row directly).
