## Claimed by @ironbelly

- **ClickUp:** skipped (no_token)
- **Accuracy check:** out_of_date (see the accuracy-check comment on this issue)

### Summary

`/sc:closeout` settles three items after a merge: the issue, the work report entry and the worker's Orca task. The entry step calls `superclaude orchestrator report-entry`, which will never be built (#795 and #720 are closed as not planned), so every closeout run marks the entry `escalated` and ends `partial`. Per the owner's 2026-12-02 decision the entry step is dropped: closeout settles the issue and the task only. That removes the `entry` subcommand, `--issue-open` and `--entry-key`, makes `settle.sh check` take two lines, drops the entry field from the result block, and updates the skill, command, design doc, user guides, routing guide and tests in both `src/superclaude/` and the `plugins/superclaude/` mirror. The issue's line numbers have moved and it misses several files that name the entry step; the accuracy check lists them. Open issue #1053 edits the same design-doc section.

- **Effort estimate:** 5.08 hours
- **Complexity:** complex
- **Type:** bug
- **First next step:** `/sc:workflow .dev/issues/1088/issue-summary.md --depth standard --handoff none`

### Files

- Summary: `.dev/issues/1088/issue-summary.md`
- Next steps: `.dev/issues/1088/next-steps.md`
- Analysis: `.dev/issues/1088/analysis/`

These links are paths in the repository; they open on GitHub only after someone commits and pushes the files.

<!-- sc:issue:claim -->
