## Claimed by @ironbelly

- **ClickUp:** skipped (no_token)
- **Accuracy check:** out_of_date (see the accuracy-check comment on this issue)

### Summary

Two restored pieces of the plan-approval package rest on weak checks: the launch-level guard blocks `release-worker` only by matching command text, and the approver rule accepts any current assignee. The owner must choose how release is protected and how approvers are decided; a test must pin each choice. Both problems are still present; only line numbers and the guard's match list changed.

- **Effort estimate:** 20 hours
- **Complexity:** complex
- **Type:** bug
- **First next step:** `/sc:brainstorm` (stage spec; then `/sc:design`)

### Files

- Summary: `.dev/issues/698/issue-summary.md`
- Next steps: `.dev/issues/698/next-steps.md`
- Analysis: `.dev/issues/698/analysis/`

These links are paths in the repository; they open on GitHub only after someone commits and pushes the files.

<!-- sc:issue:claim -->
