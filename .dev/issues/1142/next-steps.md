/model claude-gw-tier1b   (use claude-gw-tier2 when claude-gw-tier1b is not in your /model list)

# Next steps for #1142

Plan boundary: after step 3
Stage: spec
Level: full --submit

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

Stage spec, spec-route `brainstorm`: the issue is Complex (more than one subsystem), so it goes through `/sc:brainstorm` and then `/sc:design`. This stage never runs `/sc:implement` or `/task`, so there is no implementation step.

1. `/sc:brainstorm "Relay harness prints the [ASK-RELAY] line itself so the relay suite tests delivery @.dev/issues/1142/issue-summary.md" --depth deep --research deep --codebase --blind`
   - Input: `@.dev/issues/1142/issue-summary.md`
2. `/sc:design <brainstorm dir printed by step 1>/merged-requirements.md --type component --format spec`
   - Input: the merged requirements from step 1
3. Write `.dev/issues/1142/result.md` with three lines: `outcome`, `artifacts`, `pull_request` (the design document path is the artifact). Only the coordinator writes to the issue, a label or a Project.

- Effort estimate: 20 hours
