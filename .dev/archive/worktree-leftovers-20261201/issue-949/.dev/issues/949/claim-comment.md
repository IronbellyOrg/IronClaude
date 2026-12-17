## Claimed by @ironbelly

- **ClickUp:** skipped (no_token)
- **Accuracy check:** out_of_date (see the accuracy-check comment on this issue)

### Summary

For a watcher-triggered claim at level worktree or full, the owner wants the primary project coordinator, not a second launched agent, to own the active work in the new issue worktree. The claim agent would create the worktree and a restricted initial agent for setup and pre-flight only, tell the coordinator, and the initial agent would write a handoff document and close; the coordinator then creates its own agent and both earlier agents are cleaned up. The accuracy check found the premise partly off: the watcher launches the claim agent itself into the Coordinator worktree (it does not alert the coordinator) and passes the Project Pipeline level, not always `none`.

- **Effort estimate:** 24 hours
- **Complexity:** complex
- **Type:** bug
- **First next step:** `/sc:brainstorm "Refactors needed so one primary coordinator per project owns all active work in every issue worktree, with the claim worker and its initial agent handing off and closing (issue 949) @.dev/issues/949/issue-summary.md" --depth deep --research deep --codebase --blind --handoff design`

### Files

- Summary: `.dev/issues/949/issue-summary.md`
- Next steps: `.dev/issues/949/next-steps.md`
- Analysis: `.dev/issues/949/analysis/`

These links are paths in the repository; they open on GitHub only after someone commits and pushes the files.

<!-- sc:issue:claim -->
