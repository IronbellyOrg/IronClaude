/model claude-gw-tier1b   (use claude-gw-tier2 when claude-gw-tier1b is not in your /model list)

# Next steps for #819

Plan boundary: after step 2
Stage: spec
Level: full --submit

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

Spec route (from issue-summary.md): brainstorm. The issue is complex and its "done when" line depends on an owner decision (Q2) and a live lost-reply test that are not yet made, so brainstorm first, then design.

1. `/sc:brainstorm "Issue watcher W11: one retry of an unknown launch outcome through Orca's operation id (FU-8, owner question Q2)" --output .dev/issues/819/brainstorm`
   - Input: `@.dev/issues/819/issue-summary.md`
2. `/sc:design` for the retry design, using the brainstorm output from step 1 (`.dev/issues/819/brainstorm/`), written under `.dev/issues/819/design/`
   - Input: `@.dev/issues/819/issue-summary.md`
3. Write `.dev/issues/819/result.md` (three lines: `outcome`, `artifacts`, `pull_request`). The stage command never runs `/sc:implement` or `/task`.

- Effort estimate: 20 hours
