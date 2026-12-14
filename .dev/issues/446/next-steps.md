/model claude-gw-tier2

# Next steps for #446

Plan boundary: after step 1

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:workflow .dev/issues/446/issue-summary.md --depth standard --handoff none`
   - Input: `@.dev/issues/446/issue-summary.md`
   - Then read the printed plan `.dev/tasks/to-do/<id>/<id>.md` and its advisory check result.
2. `/sc:implement <plan path printed by step 1>`

- Effort estimate: 2 hours
- Default row not used: Feature, simple suggested `--depth quick`; `/sc:recommend` chose `--depth standard` because the change touches three files (contract, contract test, technical reference) and standard is the routing guide's default depth.
