/model claude-gw-tier2

# Next steps for #829

Plan boundary: after step 1
Stage: debug
Level: worktree

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:troubleshoot "disposable launch-level observation test issue, nothing is broken and no code change is wanted" --depth quick --context @.dev/issues/829/issue-summary.md --scope docs/designs/sc-issue-launch-level-hook.md`
   - Input: `@.dev/issues/829/issue-summary.md`

- Effort estimate: 0.5 hours
- Default row not used: feature, simple (/sc:design then /sc:workflow). This is a disposable observation issue with no implementation step; the coordinator drives the observation after step 1.
