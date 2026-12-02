/model claude-gw-tier1b (use claude-gw-tier2 when claude-gw-tier1b is not in your /model list)

# Next steps for #761

Plan boundary: after step 3

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:brainstorm "Coverage document for the 18 potential gaps in the issue watcher and coordinator (issue 761)" --depth deep --research deep --codebase --blind`
   - Input: `@.dev/issues/761/issue-summary.md`
2. `/sc:design <brainstorm dir>/merged-requirements.md --type architecture --format spec`
3. `/sc:workflow <design doc from step 2> --depth deep --handoff none`
4. `/sc:implement <plan path printed by step 3>`

- Effort estimate: 24 hours
- The story file `.dev/iterations/iteration-3/stories/761.md` sets Plan approval: yes, so the agent stops after step 3 and again after its findings, and waits for the owner's go before step 4 or any change.
