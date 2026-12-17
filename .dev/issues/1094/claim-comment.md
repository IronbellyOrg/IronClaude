## Claimed by @ironbelly

- **ClickUp:** skipped (no_token)
- **Accuracy check:** out_of_date (see the accuracy-check comment on this issue)

### Summary

The issue asks that a coordinator reads only its own project: messages filtered by its own Run, and terminal, worktree and prompt-wait listings filtered by its own project folder, with other projects' sessions ignored except for the read-only peer question of WC-18. The need is real; two claims in the issue text were corrected by the accuracy check (the sweep command is not limited to the checkout it is given, and pull request 1087 is unrelated).

- **Effort estimate:** 8 hours
- **Complexity:** medium
- **Type:** bug
- **First next step:** `/sc:workflow "Plan the fix for issue 1094 ..." --strategy systematic --depth standard` (stage plan; it stops at the tasklist package)

### Files

- Summary: `.dev/issues/1094/issue-summary.md`
- Next steps: `.dev/issues/1094/next-steps.md`
- Analysis: `.dev/issues/1094/analysis/`

These links are paths in the repository; they open on GitHub only after someone commits and pushes the files.

<!-- sc:issue:claim -->
