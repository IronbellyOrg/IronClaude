/model claude-gw-tier1b

# Next steps for #1057

Plan boundary: after step 2

Run these in order, after the `/model` line (use `claude-gw-tier2` when `claude-gw-tier1b` is not in your /model list). `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:design @.dev/issues/1057/issue-summary.md --type component --format spec`
   - Input: `@.dev/issues/1057/issue-summary.md` and `@.dev/issues/1057/accuracy-check.md`
   - Settle in the design: Ready reverses the rule "Ready triggers nothing" (docs/designs/issue-watcher-status-pipelines.md line 9 and its Ready row); the no-stage prompt form needs its own exact pattern, not a loosening of the stage pattern; completion and Status movement for a Ready claim (complete.py); what Pipeline None and Worktree do for Ready; and how a Ready claim interacts with Ready being a source Status of Implement. Record each choice and its reason in the design, and state it in the pull request body.
2. `/sc:workflow <the design document printed by step 1> --depth standard --handoff none`
3. `/sc:implement <plan path printed by step 2>`
   - Input: the actual printed plan `.dev/tasks/to-do/<id>/<id>.md`

- Effort estimate: 20 hours
- Default row not used: Feature, complex (brainstorm, design, workflow, implement). The issue states its requirements, so the plan starts at design.
