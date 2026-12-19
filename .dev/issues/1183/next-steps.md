/model claude-gw-tier1b   (use claude-gw-tier2 when claude-gw-tier1b is not in your /model list)

# Next steps for #1183

Plan boundary: after step 2
Stage: spec
Level: full --submit

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

The stage is `spec`, and the summary's `spec-route:` line is `brainstorm` (complex, two subsystems, owner decisions in items 2, 5 and 6), so the stage runs `/sc:brainstorm` and then `/sc:design`. This stage never runs `/sc:implement` or `/task`. The last step of the launched agent is writing `.dev/issues/1183/result.md` (three lines: `outcome`, `artifacts`, `pull_request`).

1. `/sc:brainstorm "Follow-ups from the issue 721 wrap-up: seven open items on the evidence-based claim estimate (spec-route derivation, table header, headline rounding, working-hours figures, refused rebuild, review notes) @.dev/issues/1183/issue-summary.md" --depth deep --research deep --codebase --blind`
   - Input: `@.dev/issues/1183/issue-summary.md`
2. `/sc:design <brainstorm dir printed by step 1>/merged-requirements.md --type component --format spec`
   - Input: the merged requirements file printed by step 1

- Effort estimate: 14 hours
