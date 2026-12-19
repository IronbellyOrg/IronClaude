/model claude-gw-tier1b
(use claude-gw-tier2 when claude-gw-tier1b is not in your /model list)

# Next steps for #718

Plan boundary: after step 2
Stage: spec
Level: full

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

The summary's `spec-route:` line is `brainstorm` (complex issue, four items gated on owner decisions), so the spec stage is brainstorm then design. The owner's comments on the issue say the work-report tool is parked, D1 and D2 are on hold, and D3 and D4 are not pursued: the brainstorm must start from that, and any question that needs an owner decision goes to the owner in chat, not into a file.

1. `/sc:brainstorm "TUI dashboard and report views for issue 718 (items D1 to D4) @.dev/issues/718/issue-summary.md" --blind`
   - Input: `@.dev/issues/718/issue-summary.md`
2. `/sc:design <brainstorm dir printed by step 1>/merged-requirements.md --type component --format spec`
3. Last step: write `.dev/issues/718/result.md` with three lines: `outcome: <one line>`, `artifacts: <paths>`, `pull_request: none`.

- Effort estimate: 24 hours
