## Claimed by @ironbelly

- **ClickUp:** skipped (no_token)
- **Accuracy check:** out_of_date (see the accuracy-check comment on this issue)

### Summary

The Sweep Engine worker still runs each module with the scanned checkout as its working directory and defends against a hostile checkout by cleaning inherited variables one at a time. This issue replaces that with a structural fix: start the worker from a trusted working directory outside the checkout, give each module the checkout root explicitly, prove with a test that a relative executable or startup option placed in the checkout is never used, and update FR-012 and the developer guide. The coordinator reads the owner's instruction of 2026-12-12 (claim this issue first at full pipeline with submit) as choosing D1-a (trusted working directory plus explicit root); this is the coordinator's reading, not a quoted owner answer to D1.

- **Effort estimate:** 6.74 hours
- **Complexity:** complex
- **Type:** feature
- **First next step:** `/sc:brainstorm "Run Sweep Engine modules from a trusted working directory with an explicit root argument @.dev/issues/1330/issue-summary.md" --depth deep --research deep --codebase --blind`

### Files

- Summary: `.dev/issues/1330/issue-summary.md`
- Next steps: `.dev/issues/1330/next-steps.md`
- Analysis: `.dev/issues/1330/analysis/`

These links are paths in the repository; they open on GitHub only after someone commits and pushes the files.

<!-- sc:issue:claim -->
