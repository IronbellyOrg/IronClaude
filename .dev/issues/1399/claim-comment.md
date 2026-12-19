## Claimed by @ironbelly

- **ClickUp:** skipped (no_token)
- **Accuracy check:** out_of_date (see the accuracy-check comment on this issue)

### Summary

After a workspace restart the standing coordinator must be resumed, not replaced: no new coordinator session when one exists, at most one automatically created session when none exists, and the coordinator owns every worktree under its Orca Run once the restart is consolidated. This umbrella carries the IronClaude side on one branch (the ask-net automation that opens a new session on every run, and coordinator ownership and consolidation of worktrees). Coder 516, 531 and 552 are its sub-issues; the Coder coordinator works 531 and 552 on one Coder branch.

- **Effort estimate:** 5.08 hours
- **Complexity:** complex
- **Type:** bug
- **First next step:** `/sc:troubleshoot "<issue #1399 summary>" --type deployment --depth deep --fix`

### Files

- Summary: `.dev/issues/1399/issue-summary.md`
- Next steps: `.dev/issues/1399/next-steps.md`
- Analysis: `.dev/issues/1399/analysis/`

These links are paths in the repository; they open on GitHub only after someone commits and pushes the files.

<!-- sc:issue:claim -->
