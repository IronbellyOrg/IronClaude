## Claimed by @ironbelly

- **ClickUp:** skipped (no_token)
- **Accuracy check:** current (see the accuracy-check comment on this issue)

### Summary

The issue watcher runs first-run setup only when it generates a missing config. If that first check fails (for example `worktree_invalid` because the Coordinator worktree did not exist yet), the config stays `enabled: false` and later sweeps skip it as `not_enabled`, so the trigger label, state and lock need manual commands. The fix is to retry unfinished setup on a later sweep through the existing first-run path, without re-enabling projects someone disabled on purpose and without writes in a dispatcher dry run.

- **Effort estimate:** 8 hours
- **Complexity:** medium
- **Type:** bug
- **First next step:** `/sc:troubleshoot "The issue watcher never retries a failed first run: dispatch.py calls first_run only when it generates a missing config, so a config left enabled: false after worktree_invalid stays disabled and the label, state and lock stay manual" --type bug --context .dev/issues/751/issue-summary.md --scope src/superclaude/cli/issue_watch/`

### Files

- Summary: `.dev/issues/751/issue-summary.md`
- Next steps: `.dev/issues/751/next-steps.md`
- Analysis: `.dev/issues/751/analysis/`

These links are paths in the repository; they open on GitHub only after someone commits and pushes the files.

<!-- sc:issue:claim -->
