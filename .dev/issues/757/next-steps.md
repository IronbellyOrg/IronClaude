/model claude-gw-tier1b   (use claude-gw-tier2 when claude-gw-tier1b is not in your /model list)

# Next steps for #757

Plan boundary: after step 2
Stage: spec
Level: full

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:brainstorm "Run the coordinator sweep outside the session and wake it only on change @.dev/issues/757/issue-summary.md" --depth deep --research deep --codebase --blind`
   - Input: `@.dev/issues/757/issue-summary.md`
   - Why brainstorm first: the summary's `spec-route` is `brainstorm` (complex issue). An earlier brainstorm exists in `.dev/issues/757/worker-brainstorm/` but predates the ask net, closed #755, the three-writer sweep package and the edited worker contract (see `accuracy-check.md`), so redo it briefly using that folder as background, not as truth.
2. `/sc:design <brainstorm dir printed by step 1>/merged-requirements.md --type architecture --format spec`
   - Input: `@.dev/issues/757/issue-summary.md`
   - Stops at the design spec. No `/sc:implement` and no `/task` in this stage.

- Effort estimate: 40 hours
