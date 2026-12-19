/model claude-gw-tier2

# Next steps for #1230

Plan boundary: after step 2
Stage: research
Level: none

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

Note: the issue body says "No work is needed; do not work on it." It is a disposable test issue for the full-chain live run of issue 770. If you run these steps, keep the research to a short note that confirms there is nothing to research.

1. `/sc:research "Issue 1230: disposable full-chain watcher live run for issue 770; confirm the issue asks for no work" --depth quick`
   - Input: `@.dev/issues/1230/issue-summary.md`
2. Write `.dev/issues/1230/result.md` with three lines: `outcome: <one line>`, `artifacts: <paths or none>`, `pull_request: none`.

- Effort estimate: 0 hours
