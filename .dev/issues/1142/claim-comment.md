## Claimed by @ironbelly

- **ClickUp:** skipped (no_token)
- **Accuracy check:** out_of_date (see the accuracy-check comment on this issue)

### Summary

The paid relay test fails five of seven cases because the model coordinator does not print the `[ASK-RELAY]` line. This issue asks that the harness or relay script print the line itself, so the suite proves delivery, and adds two ask-detection gaps (skills that wait for approval without the `DECISION NEEDED:` marker, and fake asks from paid-test sessions skipped by terminal title). The "wait for #1118" precondition is met (PR #1145 merged); none of the three requested changes exists yet.

- **Effort estimate:** 20 hours
- **Complexity:** complex
- **Type:** feature
- **First next step:** `/sc:brainstorm "Relay harness prints the [ASK-RELAY] line itself so the relay suite tests delivery @.dev/issues/1142/issue-summary.md" --depth deep --research deep --codebase --blind`

### Files

- Summary: `.dev/issues/1142/issue-summary.md`
- Next steps: `.dev/issues/1142/next-steps.md`
- Analysis: `.dev/issues/1142/analysis/`

These links are paths in the repository; they open on GitHub only after someone commits and pushes the files.

<!-- sc:issue:claim -->
