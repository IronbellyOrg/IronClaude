## Claimed by @ironbelly

- **ClickUp:** skipped (no_token)
- **Accuracy check:** out_of_date (see the accuracy-check comment on this issue)

### Summary

The issue asks to stop coordinators from treating Claude Code's grey autocomplete suggestion in a worker's input box as text a person typed, so that they prompt workers again. The fix must still never send over a real draft, interrupt a busy session or answer a person prompt, and must keep holding back when the state is unclear. The reported problem is not shown to be fixed; the issue's line references into the worker contract are stale.

- **Effort estimate:** 8 hours
- **Complexity:** medium
- **Type:** bug
- **First next step:** `/sc:troubleshoot "Coordinators treat the grey autocomplete suggestion in a worker input box as unsent user text and do not prompt the worker" --fix --context .dev/issues/942/issue-summary.md --scope src/superclaude/core/WORKER-CONTRACT.md`

### Files

- Summary: `.dev/issues/942/issue-summary.md`
- Next steps: `.dev/issues/942/next-steps.md`
- Analysis: `.dev/issues/942/analysis/`

These links are paths in the repository; they open on GitHub only after someone commits and pushes the files.

<!-- sc:issue:claim -->
