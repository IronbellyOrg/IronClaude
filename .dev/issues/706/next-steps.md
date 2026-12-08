/model claude-gw-tier1b   (use claude-gw-tier2 when tier1b is not in your /model list)

# Next steps for #706

Plan boundary: after step 2
Stage: spec
Level: full --submit

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:brainstorm "Observer follow-up for #706: items 1, 5 and 7 (sweep data source, session navigation, recommendation text) wait on owner decisions; settle the options before the spec"`
   - Input: `@.dev/issues/706/issue-summary.md`
   - Why brainstorm first: the summary says `spec-route: brainstorm` (complex, and items 1, 5 and 7 wait on owner decisions).
2. `/sc:design` on the brainstorm output (use the path step 1 prints) to write the spec for the observer follow-up.
   - Input: `@.dev/issues/706/issue-summary.md`
3. Write `.dev/issues/706/result.md` with three lines: `outcome`, `artifacts`, `pull_request`. Only the coordinator writes to the issue, a label or a Project.

The stage command never runs `/sc:implement` or `/task`.

- Effort estimate: 40 hours
