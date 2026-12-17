## Claimed by @ironbelly

- **ClickUp:** skipped (no_token)
- **Accuracy check:** out_of_date (see the accuracy-check comment on this issue)

### Summary

Add one small read-only `issue-pipeline` list command that the coordinator runs at each wake to find unadopted level-None watcher claims and new `result.md` or `stage.md` files, as chosen in the 2026-12-02 owner answer (option c). Update the wake instructions and remove the false claim that the sweep reads these files; the governed-level handoff (PR #968) and scheduled wake #757 stay as they are.

- **Effort estimate:** 12 hours
- **Complexity:** medium
- **Type:** feature
- **First next step:** `/sc:design @.dev/issues/770/issue-summary.md --type component --format spec`

### Files

- Summary: `.dev/issues/770/issue-summary.md`
- Next steps: `.dev/issues/770/next-steps.md`
- Analysis: `.dev/issues/770/analysis/`

These links are paths in the repository; they open on GitHub only after someone commits and pushes the files.

<!-- sc:issue:claim -->
