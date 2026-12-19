/model claude-gw-tier2

# Next steps for #807

Plan boundary: before step 1

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:implement "Add one checklist line to .github/PULL_REQUEST_TEMPLATE.md: 'Ledger: .dev/tasks/<pkg>/... (every task QA passed), or not applicable' (issue 807); update any test that pins the template text"`
   - Input: `@.dev/issues/807/issue-summary.md`
2. Inspect the actual verification and run the related test if it has not run.

- Effort estimate: 1 hours
- Default row not used: Feature, simple (/sc:recommend matched the guide's `small-change` row: one file, one edit, exact change known, so a /sc:workflow plan adds no value).
