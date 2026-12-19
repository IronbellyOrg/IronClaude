## Claimed by @ironbelly

- **ClickUp:** skipped (no_token)
- **Accuracy check:** out_of_date (see the accuracy-check comment on this issue)

### Summary

The issue reports that a completed swarm result contract can leave its manifest, state and two event-log references empty although the files exist. The repair appears to have merged in PR #1265 (`src/superclaude/cli/swarm/reduce.py:644-660`); what remains is confirming it against the acceptance criterion and adding a regression test if one is missing.

- **Effort estimate:** 2 hours
- **Complexity:** simple
- **Type:** bug
- **First next step:** `/sc:troubleshoot "<symptom; confirm PR #1265 against the acceptance criterion>" --type bug --fix --context .dev/issues/1162/issue-summary.md --scope src/superclaude/cli/swarm`

### Files

- Summary: `.dev/issues/1162/issue-summary.md`
- Next steps: `.dev/issues/1162/next-steps.md`
- Analysis: `.dev/issues/1162/analysis/`

These links are paths in the repository; they open on GitHub only after someone commits and pushes the files.

<!-- sc:issue:claim -->
