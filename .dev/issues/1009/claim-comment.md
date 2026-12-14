## Claimed by @ironbelly

- **ClickUp:** skipped (no ClickUp credentials set)
- **Accuracy check:** out_of_date (see the accuracy-check comment on this issue)

### Summary

Step 12 of 14 of the Review Panel programme under #992: add one cross-caller test showing that spec-panel and reflect's `panel` engine resolve the same template, parse through the shared finding model and obey RP-5's grading statement, and update the caller document from RP-2 to the shipped paths with rollback notes. Under the owner's D2-b answer, workflow stays on reflect's defaults, so issue 520's AC4 is recorded as not covered rather than tested. The accuracy check found the issue out of date: the document it updates is merged (#1058), but the reflect `panel` engine (RP-10) and the shared finding model (RP-5) exist only as plans on open pull requests, so the test can be written but cannot fully run until they are built and merged. The Project Status is Implement and no tasklist exists, so the claim starts at the plan step.

- **Effort estimate:** 12 hours
- **Complexity:** complex
- **Type:** feature
- **First next step:** `/sc:workflow "Implement issue 1009 (RP-12 ...) ..." --depth standard --handoff none`

### Files

- Summary: `.dev/issues/1009/issue-summary.md`
- Next steps: `.dev/issues/1009/next-steps.md`
- Analysis: `.dev/issues/1009/analysis/`

These links are paths in the repository; they open on GitHub only after someone commits and pushes the files.

<!-- sc:issue:claim -->
