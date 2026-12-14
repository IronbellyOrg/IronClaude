/model claude-gw-tier1b (use claude-gw-tier2 when tier1b is not in your /model list)

# Next steps for #771

Plan boundary: after step 2
Stage: spec
Level: full --submit

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:brainstorm "Coordinator release-or-retain duty for finished worker terminals after closeout (issue 771 remainder) @.dev/issues/771/issue-summary.md" --blind` (spec-route: brainstorm, because whether the release step needs the owner's yes is still open)
   - Input: `@.dev/issues/771/issue-summary.md` and `@.dev/issues/771/analysis/analyze-WORKER-CONTRACT.md`
   - Do not rebuild what PRs #978, #987, #1012, #1125 and #1149 delivered.
2. `/sc:design <brainstorm dir>/merged-requirements.md --type component --format spec --output .dev/issues/771/design.md`

- Effort estimate: 6 hours
