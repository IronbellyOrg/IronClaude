## Claimed by @ironbelly

- **ClickUp:** skipped (no_token)
- **Accuracy check:** current (see the accuracy-check comment on this issue)

### Summary

One fault test of the worker-start path that PR 968 built: drive the handoff and adoption helpers through a lost `worker-start` reply (adoption row marked uncertain) and a second wake, and show that no second start happens and that recovery finds the Dispatch through the adoption row and the by-dispatch pointer. No new code unless the test finds a gap, and no second per-issue store.

- **Effort estimate:** 3 hours
- **Complexity:** simple
- **Type:** feature
- **First next step:** `/sc:workflow .dev/issues/788/issue-summary.md --depth quick --handoff none`

### Files

- Summary: `.dev/issues/788/issue-summary.md`
- Next steps: `.dev/issues/788/next-steps.md`
- Analysis: `.dev/issues/788/analysis/`

These links are paths in the repository; they open on GitHub only after someone commits and pushes the files.

<!-- sc:issue:claim -->
