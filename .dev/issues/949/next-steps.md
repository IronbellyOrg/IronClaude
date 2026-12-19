/model claude-gw-tier1b   (use claude-gw-tier2 when tier1b is not in your /model list)

# Next steps for #949

Plan boundary: after step 1
Stage: spec
Level: none

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: you do, after `--pipeline none`.

1. `/sc:brainstorm "Refactors needed so one primary coordinator per project owns all active work in every issue worktree, with the claim worker and its initial agent handing off and closing (issue 949) @.dev/issues/949/issue-summary.md" --depth deep --research deep --codebase --blind --handoff design`
   - Input: `@.dev/issues/949/issue-summary.md` and the accuracy check `@.dev/issues/949/accuracy-check.md` (its first two rows correct the issue: the watcher launches the claim agent itself into the Coordinator worktree and does not alert the coordinator; the Project Pipeline field is passed through, not always `none`)
   - Stops at the brainstorm output (`merged-requirements.md`); the design handoff only prints a suggestion. `/sc:design` is not run here.
2. Last step: write `.dev/issues/949/result.md` with three lines: `outcome`, `artifacts`, `pull_request`.

- Effort estimate: 24 hours
