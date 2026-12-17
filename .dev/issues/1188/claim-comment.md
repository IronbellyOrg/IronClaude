## Claimed by @ironbelly

- **ClickUp:** skipped (no_token)
- **Accuracy check:** out_of_date (see the accuracy-check comment on this issue)

### Summary

Remove the six agents that nothing calls (business-panel-experts, frontend-architect, learning-guide, rf-analyst, rf-assembler, rf-task-researcher), with their plugin copies and every mention in other agents, templates, tests and docs. The #572 phases this waited on have merged; the mention list has grown to about 40 files, and the removal must also be registered in `src/superclaude/cli/install_retired_data.py` as the earlier phases did.

- **Effort estimate:** 8 hours
- **Complexity:** medium
- **Type:** feature
- **First next step:** `/sc:workflow @.dev/issues/1188/issue-summary.md --depth standard --handoff none`

### Files

- Summary: `.dev/issues/1188/issue-summary.md`
- Next steps: `.dev/issues/1188/next-steps.md`
- Analysis: `.dev/issues/1188/analysis/`

These links are paths in the repository; they open on GitHub only after someone commits and pushes the files.

<!-- sc:issue:claim -->
