## Claimed by @ironbelly

- **ClickUp:** skipped (no token)
- **Accuracy check:** current (see the accuracy-check comment on this issue)

### Summary

The issue asks that `/sc:workflow` regenerate a failed tasklist only after the first review. After a regeneration, a second failed review gets a surgical repair and never another regeneration, whatever the blocker or Medium counts. It also adds one Medium-only surgical pass, with one final review, once the blockers are gone and the tasklist has been re-reviewed. The "Medium finding never triggers a fix pass" wording changes in the workflow plan-review files, and `/sc:implement` keeps its own severity rule. The owner confirmed every decision on 2026-12-12. The accuracy check, redone at tip `02e819582`, found the issue current: no file it cites changed since the earlier check. The gaps in the issue's file list (more copies of the Medium wording, the regeneration-cap wording, tests that pin the old text, the plugin mirrors) and the open overlapping issue #905 still stand.

- **Effort estimate:** 6.74 hours
- **Complexity:** complex
- **Type:** feature
- **First next step:** `/sc:brainstorm "Tasklist that fails its second review after a regeneration gets a surgical fix, not another regeneration @.dev/issues/1319/issue-summary.md" --depth deep --research deep --codebase --blind`

### Files

- Summary: `.dev/issues/1319/issue-summary.md`
- Next steps: `.dev/issues/1319/next-steps.md`
- Analysis: none (the accuracy check found the issue current, so no analysis ran)

These links are paths in the repository; they open on GitHub only after someone commits and pushes the files.

<!-- sc:issue:claim -->
