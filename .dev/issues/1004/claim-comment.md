## Claimed by @ironbelly

- **ClickUp:** skipped (no ClickUp credentials set)
- **Accuracy check:** out_of_date (see the accuracy-check comment on this issue)

### Summary

Step 7 of 14 of the Review Panel programme under #992: put stoprule into the repository. The accuracy check found that merged pull request #1035 already ported the stoprule command, skill, script, `finding-grader` agent, refs, plugin mirror, fixtures and tests, and that the 11-contract port list is handed on by RP-4's plan (pull request #1067) to RP-5, RP-6 and RP-9. What remains is verification: run the stoprule tests and the G-A gate on current integration, justify the one `src/superclaude` hit (`spec-panel-stoprule.md:228`), and post the output.

- **Effort estimate:** 2 hours
- **Complexity:** simple
- **Type:** feature
- **First next step:** `/sc:workflow "Implement issue 1004 (RP-7 ...) ..." --depth quick --handoff none`

### Files

- Summary: `.dev/issues/1004/issue-summary.md`
- Next steps: `.dev/issues/1004/next-steps.md`
- Analysis: `.dev/issues/1004/analysis/`

These links are paths in the repository; they open on GitHub only after someone commits and pushes the files.

<!-- sc:issue:claim -->
