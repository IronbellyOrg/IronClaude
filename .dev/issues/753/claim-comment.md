## Claimed by @ironbelly

- **ClickUp:** skipped (no_token)
- **Accuracy check:** current (see the accuracy-check comment on this issue)

### Summary

The issue asks that every maintainer and admin of the repository can always approve issues for the issue watcher. Today the approvers file is written once from `permission=maintain` collaborators, drops the launch account, and the approval check never looks at the actor's current permission. The fix must also drop demoted people within one cycle and treat a failed GitHub read as no approval. Nothing is built yet.

- **Effort estimate:** 20 hours
- **Complexity:** complex
- **Type:** bug
- **First next step:** `/sc:brainstorm "issue-watch: always accept maintainers and admins as approvers @.dev/issues/753/issue-summary.md" --depth deep --research deep --codebase --blind`

### Files

- Summary: `.dev/issues/753/issue-summary.md`
- Next steps: `.dev/issues/753/next-steps.md`
- Analysis: `.dev/issues/753/analysis/`

These links are paths in the repository; they open on GitHub only after someone commits and pushes the files.

<!-- sc:issue:claim -->
