## Claimed by @ironbelly

- **ClickUp:** skipped (no_token)
- **Accuracy check:** out_of_date (see the accuracy-check comment on this issue)

### Summary

The issue watcher should stop ending an Implement claim at Pipeline level none with `implement_level_none` when a tasklist exists, and instead start a level none worker that runs `/sc:implement --unattended` to the end with no commit and no push; with no tasklist the claim ends as before. The wait on issue 733 is over (the unattended mode merged in PR #1365), but PR #1371 now makes an unattended run refuse to finish without plan-review proof or the owner's waiver, so the owner must choose how a level none build supplies that proof before the design is settled (options in `.dev/issues/1077/issue-summary.md`).

- **Effort estimate:** 6.74 hours
- **Complexity:** complex
- **Type:** feature
- **First next step:** `/sc:brainstorm "<the topic in next-steps.md> @.dev/issues/1077/issue-summary.md" --depth deep --research deep --codebase --blind --output .dev/brainstorms/issue-1077-level-none-implement/`

### Files

- Summary: `.dev/issues/1077/issue-summary.md`
- Next steps: `.dev/issues/1077/next-steps.md`
- Analysis: `.dev/issues/1077/analysis/`

These links are paths in the repository; they open on GitHub only after someone commits and pushes the files.

<!-- sc:issue:claim -->
