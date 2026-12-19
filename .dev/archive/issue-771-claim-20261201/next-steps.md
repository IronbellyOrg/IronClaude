/model claude-gw-tier1b   (use claude-gw-tier2 when claude-gw-tier1b is not in your /model list)

# Next steps for #771

Plan boundary: after step 1
Stage: spec
Level: full --submit

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:design` (spec stage; the summary's `spec-route:` line is `design`: medium scope with stated acceptance criteria). Resolve the open choices (who runs closeout after a merge, who receives a `not_done` result, how person-only cleanup is presented, how a merged pull request is told from one closed unmerged) and write the spec under `docs/designs/`.
   - Input: `@.dev/issues/771/issue-summary.md`
   - Also read: `@.dev/issues/771/accuracy-check.md` and `@.dev/issues/771/analysis/analyze-WORKER-CONTRACT.md` (the issue's line numbers are stale; plan against `origin/integration`).
   - Do not run `/sc:implement` or `/task`. Last step of the agent: write `.dev/issues/771/result.md` (`outcome`, `artifacts`, `pull_request`).

- Effort estimate: 12 hours
