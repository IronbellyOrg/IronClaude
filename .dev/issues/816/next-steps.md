/model claude-gw-tier1b   (use claude-gw-tier2 when claude-gw-tier1b is not in your /model list)

# Next steps for #816

Plan boundary: after step 2
Stage: spec
Level: none

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: you do, after `--pipeline none`. Step 1 comes from the `spec-route: brainstorm` line of the summary (complex issue, undecided alert sink, items gated on live tests).

1. `/sc:brainstorm "Issue watcher W8 alert after three bad cycles, plus W9 to W15 and the W6 shadow-run check @.dev/issues/816/issue-summary.md" --blind`
   - Input: `@.dev/issues/816/issue-summary.md`
2. `/sc:design <brainstorm dir printed by step 1>/merged-requirements.md --type component --format spec`
   - Last step of the spec stage. Last action of the launched agent (if any): write `.dev/issues/816/result.md` with the lines `outcome`, `artifacts`, `pull_request`.

- Effort estimate: 40 hours
