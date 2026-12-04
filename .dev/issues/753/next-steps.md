/model claude-gw-tier1b   (use claude-gw-tier2 when claude-gw-tier1b is not in your /model list)

# Next steps for #753

Plan boundary: after step 2
Stage: spec
Level: none

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

The issue summary's `spec-route` line is `brainstorm` (complex, security-sensitive authorization change with three open owner decisions), so the spec stage is a brainstorm followed by a design. Read from `origin/integration`: the Coordinator checkout is 466 commits behind it.

1. `/sc:brainstorm "issue-watch: always accept maintainers and admins as approvers @.dev/issues/753/issue-summary.md" --depth deep --research deep --codebase --blind`
   - Input: `@.dev/issues/753/issue-summary.md`
2. `/sc:design <brainstorm dir printed by step 1>/merged-requirements.md --type component --format spec`
3. Last step: write `.dev/issues/753/result.md` with three lines: `outcome`, `artifacts`, `pull_request`.

- Effort estimate: 20 hours
