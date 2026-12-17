## Claimed by @ironbelly

- **ClickUp:** skipped (no_token)
- **Accuracy check:** out_of_date (see the accuracy-check comment on this issue)

### Summary

Add one table of allowed Orca commands to the coordinator skill and extend the existing skill-text tests so every Orca command anywhere in the skill folder must be listed and must not hit a short deny list (worker stop, terminal send to a worker, run-create without the owner's line, task-create or worker-start from a worker), while legitimate coordinator-side worker-start still passes. Owner option C: no per-step lists and no `refuse(argv)` function. The prerequisites #782 and #785 have merged, so the work can start.

- **Effort estimate:** 6 hours
- **Complexity:** medium
- **Type:** feature
- **First next step:** `/sc:workflow @.dev/issues/787/issue-summary.md --depth standard --handoff none` (stage plan, level full --submit)

### Files

- Summary: `.dev/issues/787/issue-summary.md`
- Next steps: `.dev/issues/787/next-steps.md`
- Analysis: `.dev/issues/787/analysis/`

These links are paths in the repository; they open on GitHub only after someone commits and pushes the files.

<!-- sc:issue:claim -->
