## Claimed by @ironbelly

- **ClickUp:** skipped (no_token)
- **Accuracy check:** current (see the accuracy-check comment on this issue)

### Summary

Follow-up to PR 1164 (issue 881, `/sc:worktrees archive --as` and `retire --as`). Four gaps let a secret reach the evidence repository without being scanned: a URL password on an unchanged context line of a tracked patch, a URL password in an unstaged binary change, a secret-named path that exists only in a dangling commit of a nested repository, and an index-only nested path that shares its blob with another file. Items 1 to 4 each need a fix and a test that fails without it; items 5 to 12 are each fixed or closed with a one-line reason.

- **Effort estimate:** 20 hours
- **Complexity:** complex
- **Type:** bug
- **First next step:** `/sc:brainstorm "Close four secret-leak gaps in /sc:worktrees archive (issue 881 follow-up): URL password on tracked-patch context lines, URL password in an unstaged binary change, secret-named path only in a dangling nested commit, index-only nested path sharing a blob @.dev/issues/1168/issue-summary.md" --depth deep --research deep --codebase --blind`

### Files

- Summary: `.dev/issues/1168/issue-summary.md`
- Next steps: `.dev/issues/1168/next-steps.md`
- Analysis: `.dev/issues/1168/analysis/`

These links are paths in the repository; they open on GitHub only after someone commits and pushes the files.

<!-- sc:issue:claim -->
