## Claimed by @ironbelly

- **ClickUp:** skipped (no_token)
- **Accuracy check:** current (see the accuracy-check comment on this issue)

### Summary

When the issue watcher launches a claim session and Orca's reply is lost (outcome `unknown`), it should retry once through Orca's operation id so exactly one session exists. Today it only records `unknown` and prints a retry command in `status`. The retry form (Q2) needs an owner answer and the real Orca argv needs the live test first.

- **Effort estimate:** 20 hours
- **Complexity:** complex
- **Type:** feature
- **First next step:** `/sc:brainstorm "Issue watcher W11: one retry of an unknown launch outcome through Orca's operation id (FU-8, owner question Q2)" --output .dev/issues/819/brainstorm`

### Files

- Summary: `.dev/issues/819/issue-summary.md`
- Next steps: `.dev/issues/819/next-steps.md`
- Analysis: `.dev/issues/819/analysis/`

These links are paths in the repository; they open on GitHub only after someone commits and pushes the files.

<!-- sc:issue:claim -->
