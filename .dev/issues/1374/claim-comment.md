## Claimed by @clayphi

- **ClickUp:** skipped (no_workspace)
- **Accuracy check:** current (see the accuracy-check comment on this issue)

### Summary

Make `/sc:release-prep` use the post-release documentation update before a person merges the release, so the user docs, technical docs and install and deploy scripts ship in the release itself. Post-release must stop needing an existing release tag. This first run only produces the issue, the claim, a brainstorm and a design; nothing is built and the current prep stays usable for the 6.4.0 run. One size fact to settle in the design: the post-release skill file is 350 lines today against a 127-line limit.

- **Effort estimate:** 6.74 hours
- **Complexity:** complex
- **Type:** feature
- **First next step:** `/sc:brainstorm "release-prep nests post-release, no tag needed @.dev/issues/1374/issue-summary.md" --depth standard --research none --output .dev/brainstorms/20261214-prep-nests-post-release`

### Files

- Summary: `.dev/issues/1374/issue-summary.md`
- Next steps: `.dev/issues/1374/next-steps.md`
- Analysis: `.dev/issues/1374/analysis/`

These links are paths in the repository; they open on GitHub only after someone commits and pushes the files.

Route floor: held; next-steps.md sha256 d501a600b0b58f21. Only the model-run check ran: no hook checks this file later.

<!-- sc:issue:claim -->
