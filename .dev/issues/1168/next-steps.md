/model claude-gw-tier1b   (use claude-gw-tier2 when claude-gw-tier1b is not in your /model list)

# Next steps for #1168

Plan boundary: after step 2
Stage: spec
Level: full --submit

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

The Project Status is `spec`, so the work stops at a design spec: it never runs `/sc:implement` or `/task`. The issue summary's `spec-route:` line says `brainstorm` (complex issue), so the route is `/sc:brainstorm` and then `/sc:design`.

1. `/sc:brainstorm "Close four secret-leak gaps in /sc:worktrees archive (issue 881 follow-up): URL password on tracked-patch context lines, URL password in an unstaged binary change, secret-named path only in a dangling nested commit, index-only nested path sharing a blob @.dev/issues/1168/issue-summary.md" --depth deep --research deep --codebase --blind`
   - Input: `@.dev/issues/1168/issue-summary.md`
2. `/sc:design <brainstorm dir printed by step 1>/merged-requirements.md --type component --format spec`
   - Input: the `merged-requirements.md` that step 1 prints.

- Effort estimate: 20 hours
