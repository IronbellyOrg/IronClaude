## Claimed by @ironbelly

- **ClickUp:** skipped (no_token)
- **Accuracy check:** out_of_date (see the accuracy-check comment on this issue)

### Summary

The issue asks for WC-9 in the worker contract to wait 1, 2, 3 and 4 seconds (about 10 s) for a git `index.lock` to clear before a worker reports `blocked`, never to delete, move or edit the lock, and to report the real path and age if it stays. It also asks for a contract test pin and for the technical reference to repeat the new rule. The retry is still missing on integration; the out-of-date parts are source line numbers and PR context, not the requested behavior.

- **Effort estimate:** 2 hours
- **Complexity:** simple
- **Type:** feature
- **First next step:** `/sc:workflow .dev/issues/446/issue-summary.md --depth standard --handoff none`

### Files

- Summary: `.dev/issues/446/issue-summary.md`
- Next steps: `.dev/issues/446/next-steps.md`
- Analysis: `.dev/issues/446/analysis/`

These links are paths in the repository; they open on GitHub only after someone commits and pushes the files.

<!-- sc:issue:claim -->
