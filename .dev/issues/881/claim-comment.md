## Claimed by @ironbelly

- **ClickUp:** skipped (no_token)
- **Accuracy check:** current (see the accuracy-check comment on this issue)

### Summary

Make `/sc:worktrees` able to save and remove finished or abandoned worktrees that have no merged pull request, only when a person states the reason with `--as <label>` on `archive` and `retire`. It must also save ignored `.superclaude/` files with `.dev/`, stop counting the uv cache and `.superclaude/.gitignore` as local state, and ignore an unreadable process entry outside the worktree. All four gaps still exist on `origin/integration`.

- **Effort estimate:** 24 hours
- **Complexity:** complex
- **Type:** feature
- **First next step:** `/sc:workflow @.dev/issues/881/issue-summary.md`

### Files

- Summary: `.dev/issues/881/issue-summary.md`
- Next steps: `.dev/issues/881/next-steps.md`
- Analysis: `.dev/issues/881/analysis/`

These links are paths in the repository; they open on GitHub only after someone commits and pushes the files.

<!-- sc:issue:claim -->
