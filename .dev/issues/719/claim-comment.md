## Claimed by @ironbelly

- **ClickUp:** skipped (no_token)
- **Accuracy check:** out_of_date (see the accuracy-check comment on this issue)

### Summary

The report skill's local page server served the whole state folder instead of only the generated page. The issue asks for page-only serving, exact Host checks, no directory listing, tests, identity checks before reusing a listener, no remote font requests, a documented server lifetime and a recorded URL-token decision. The skill is now archived and its restore issue #720 was closed as not planned, so the debug step first confirms whether any active code is affected and does not restore the archived skill.

- **Effort estimate:** 12 hours
- **Complexity:** complex
- **Type:** bug
- **First next step:** `/sc:troubleshoot "<symptom>" --type security --depth deep --fix --context .dev/issues/719/issue-summary.md --scope <report server path>`

### Files

- Summary: `.dev/issues/719/issue-summary.md`
- Next steps: `.dev/issues/719/next-steps.md`
- Analysis: `.dev/issues/719/analysis/`

These links are paths in the repository; they open on GitHub only after someone commits and pushes the files.

<!-- sc:issue:claim -->
