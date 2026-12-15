/model claude-gw-tier1b   (use claude-gw-tier2 when claude-gw-tier1b is not in your /model list)

# Next steps for #1388

Plan boundary: after step 1
Stage: plan
Level: none
Route floor: not applicable

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:workflow .dev/issues/1388/review.md --depth standard --handoff none`
   - Input: `@.dev/issues/1388/issue-summary.md` (the summary and its acceptance-criteria block; the review file is the requirement list)
   - Read the actual printed plan `.dev/tasks/to-do/<id>/<id>.md` and its advisory check result before step 2.
2. `/sc:implement <the plan path printed by step 1>`

- Effort estimate: 5.08 hours
- Default row not used: Bug, complex (`/sc:troubleshoot --depth deep --fix`). The review already names each defect with file and line and the accuracy check found every one still present, so a new diagnosis would repeat that work; the work touches more than one source file, so the guide's hard limit sends it through a written plan.
