/model claude-gw-tier1b   (use claude-gw-tier2 when tier1b is not in your /model list)

# Next steps for #751

Plan boundary: after step 1
Stage: debug
Level: none

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: you do, after `--pipeline none`.

1. `/sc:troubleshoot "The issue watcher never retries a failed first run: dispatch.py calls first_run only when it generates a missing config, so a config left enabled: false after worktree_invalid stays disabled and the label, state and lock stay manual" --type bug --context .dev/issues/751/issue-summary.md --scope src/superclaude/cli/issue_watch/`
   - Input: `@.dev/issues/751/issue-summary.md`
   - Stops at the diagnosis report (`.dev/troubleshoot/<slug>-<timestamp>/REPORT.md`); `--fix` is added only at `--pipeline full`.
2. Last step: write `.dev/issues/751/result.md` with three lines: `outcome`, `artifacts`, `pull_request`.

- Effort estimate: 8 hours
- Default row not used: Bug, medium (the debug stage stops at the report, so no `--fix` and no `/sc:implement` step).
