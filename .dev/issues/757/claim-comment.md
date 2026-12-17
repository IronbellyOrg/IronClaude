## Claimed by @ironbelly

- **ClickUp:** skipped (no_token)
- **Accuracy check:** out_of_date (see the accuracy-check comment on this issue)

### Summary

Move the coordinator's periodic read-only checks out of the standing session into a scheduled task that uses no model, and wake the coordinator only when something changed or a decision is outstanding for the first time. The worker contract (WC-16 and "Liveness supervision") must describe the new split. The request is still unbuilt; the line numbers, the sweep-writer count and the related-issue states in the text are out of date.

- **Effort estimate:** 40 hours
- **Complexity:** complex
- **Type:** feature
- **First next step:** `/sc:brainstorm "Run the coordinator sweep outside the session and wake it only on change @.dev/issues/757/issue-summary.md" --depth deep --research deep --codebase --blind`

### Files

- Summary: `.dev/issues/757/issue-summary.md`
- Next steps: `.dev/issues/757/next-steps.md`
- Analysis: `.dev/issues/757/analysis/`

These links are paths in the repository; they open on GitHub only after someone commits and pushes the files.

<!-- sc:issue:claim -->
