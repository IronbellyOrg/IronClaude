## Claimed by @ironbelly

- **ClickUp:** skipped (no_token)
- **Accuracy check:** out_of_date (see the accuracy-check comment on this issue)

### Summary

Make `issue-watch status` read the audit log and exit non-zero after three cycles in a row that end with exit 3, 4, 5, 6 or 7, and let a good cycle clear it. The issue also carries W9 to W15 (mostly waiting on a trigger or a live test) and the merged-in W6 shadow-run acceptance check (#814). None of it is built yet; the alert sink for W8 is still not chosen.

- **Effort estimate:** 40 hours
- **Complexity:** complex
- **Type:** feature
- **First next step:** `/sc:brainstorm "Issue watcher W8 alert after three bad cycles, plus W9 to W15 and the W6 shadow-run check @.dev/issues/816/issue-summary.md" --blind`

### Files

- Summary: `.dev/issues/816/issue-summary.md`
- Next steps: `.dev/issues/816/next-steps.md`
- Analysis: `.dev/issues/816/analysis/`

These links are paths in the repository; they open on GitHub only after someone commits and pushes the files.

<!-- sc:issue:claim -->
