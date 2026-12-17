/model claude-gw-tier1b (use claude-gw-tier2 when tier1b is not in your /model list)

# Next steps for #900

Plan boundary: after step 1
Stage: plan
Level: full --submit

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:workflow @.dev/issues/900/issue-summary.md --depth deep --handoff none`
   - Input: `@.dev/issues/900/issue-summary.md`, `@.dev/issues/900/accuracy-check.md`, `@.dev/issues/900/analysis/analyze-issue_watch.md`
   - Build on what issue 753 (PR #1167) already delivered: role holders are read each cycle; the remaining local file is only the static extras list.
   - The plan must not be used while it carries an open blocking review finding. The three owner decisions the summary names (trusted branch, stale time, ruleset form) are printed as `DECISION NEEDED:` lines with a recommendation, and the agent waits for the answer before step 2.
2. `/sc:implement <plan path printed by step 1>`
3. Scope check, then `/sc:pr-submit --monitor 3 --head <this branch> --base integration`. Never merge.

- Effort estimate: 30 hours
