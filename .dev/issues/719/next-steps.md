/model claude-gw-tier1b (use claude-gw-tier2 when tier1b is not in your /model list)

# Next steps for #719

Plan boundary: before step 1
Stage: debug
Level: full --submit

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:troubleshoot "The archived local report server exposes private coordinator state files instead of serving only the generated report page" --type security --depth deep --fix --context .dev/issues/719/issue-summary.md --scope <the report server path named in the summary>`
   - Input: `@.dev/issues/719/issue-summary.md` and `@.dev/issues/719/analysis/analyze-agent-work-report.md`
   - Scope limit: the report skill is archived and its restore issue #720 was closed as not planned. Do not restore the archived skill. If no active code serves the state folder, record that finding in the report and `result.md` and stop without a code change.

- Effort estimate: 12 hours
