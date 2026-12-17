## Claimed by @ironbelly

- **ClickUp:** skipped (no_token)
- **Accuracy check:** out_of_date (see the accuracy-check comment on this issue)

### Summary

The watcher's approvers list is a local file anyone running as the same user can edit. This issue moves the list into the IronClaude repo under CODEOWNERS and a ruleset, has the watcher read it each cycle through `approvers_source` with the commit recorded, and refuses approvals when the read fails or the list is bad. Issue 753 (PR #1167) already made maintainers and admins approvers by a role read, so the remaining local file is only the static extras list; this work builds on that.

- **Effort estimate:** 30 hours
- **Complexity:** complex
- **Type:** feature
- **First next step:** `/sc:workflow @.dev/issues/900/issue-summary.md --depth deep --handoff none`

### Files

- Summary: `.dev/issues/900/issue-summary.md`
- Next steps: `.dev/issues/900/next-steps.md`
- Analysis: `.dev/issues/900/analysis/`

These links are paths in the repository; they open on GitHub only after someone commits and pushes the files.

<!-- sc:issue:claim -->
