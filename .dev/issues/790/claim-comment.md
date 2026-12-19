## Claimed by @ironbelly

- **ClickUp:** skipped (no_token)
- **Accuracy check:** current (see the accuracy-check comment on this issue)

### Summary

Item C9 of coordinator issue #716. The coordinator's worker handoff prompt must come from one template with a fixed, test-pinned order of nine sections, including the `Fixes` or `Refs` rule, a no-secrets line, a regression-gate line and a hand-back round block. Closeout must also report `already_closed`, and the post-merge audit must flag a `Fixes` line on a PR whose issue still has items left. None of this is built yet.

- **Effort estimate:** 24 hours
- **Complexity:** complex
- **Type:** feature
- **First next step:** `/sc:brainstorm "Coordinator C9 handoff prompt template: fixed nine-section order, Fixes or Refs rule, no secrets, hand-back round block, regression gate (issue 790)"`

### Files

- Summary: `.dev/issues/790/issue-summary.md`
- Next steps: `.dev/issues/790/next-steps.md`
- Analysis: `.dev/issues/790/analysis/`

These links are paths in the repository; they open on GitHub only after someone commits and pushes the files.

<!-- sc:issue:claim -->
