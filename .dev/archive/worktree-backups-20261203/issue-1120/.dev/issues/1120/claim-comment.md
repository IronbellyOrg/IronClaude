## Claimed by @ironbelly

- **ClickUp:** skipped (no_token)
- **Accuracy check:** current (see the accuracy-check comment on this issue)

### Summary

Fix three closeout script defects found in issue 674: the file-set retry ignores the merge kind, a rebase merge where one commit adds a file and a later commit deletes it reads as different, and the reopen guard misses a same-second reopen. Each gets a failing regression test first.

- **Effort estimate:** 10 hours
- **Complexity:** medium
- **Type:** bug
- **First next step:** `/sc:troubleshoot ... --fix --context @.dev/issues/1120/issue-summary.md --scope src/superclaude/skills/sc-closeout-protocol/scripts`

### Files

- Summary: `.dev/issues/1120/issue-summary.md`
- Next steps: `.dev/issues/1120/next-steps.md`
- Analysis: `.dev/issues/1120/analysis/`

These links are paths in the repository; they open on GitHub only after someone commits and pushes the files.

<!-- sc:issue:claim -->
