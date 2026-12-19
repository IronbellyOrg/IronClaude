## Claimed by @ironbelly

- **ClickUp:** skipped (no ClickUp credentials set)
- **Accuracy check:** out_of_date (see the accuracy-check comment on this issue)

### Summary

The issue asks that every closeout script step refuse a pull request that has not merged, so a hand-run on an open pull request cannot print a result as if it merged. The normal skill flow already checks the merge first, so this closes the direct-call route. The accuracy check found the bug and its code anchors still current; only the pre-merge reproduction wording is out of date.

- **Effort estimate:** 12 hours
- **Complexity:** medium
- **Type:** bug
- **First next step:** `/sc:troubleshoot "Closeout script steps do not refuse a pull request that has not merged, so a hand-run on an open pull request prints a result as if it merged" --fix --context .dev/issues/1030/issue-summary.md --scope src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`

### Files

- Summary: `.dev/issues/1030/issue-summary.md`
- Next steps: `.dev/issues/1030/next-steps.md`
- Analysis: `.dev/issues/1030/analysis/`

These links are paths in the repository; they open on GitHub only after someone commits and pushes the files.

<!-- sc:issue:claim -->
