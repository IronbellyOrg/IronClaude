/model claude-gw-tier2

# Next steps for #695

Plan boundary: after step 1
Stage: debug
Level: full

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:troubleshoot "The local gate test depends on the real clock and fails unrelated pull requests before 07:00 local time" --fix --context @.dev/issues/695/issue-summary.md --scope tests/skills/test_agent_work_report.py`
   - Input: `@.dev/issues/695/issue-summary.md`
   - Note: the summary and accuracy check say PR #700 deleted this test and the report skill, so the scope path is absent from the current tree (it survives at archive tag `archive/pr-684-agent-work-report`). Check first whether anything is left to fix; if not, write that finding into `result.md` instead of recreating the deleted test (restoration belongs to issue #720).

- Effort estimate: 3 hours
