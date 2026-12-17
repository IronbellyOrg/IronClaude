/model claude-gw-tier2

(use claude-gw-tier2 when claude-gw-tier1b is not in your /model list)

# Next steps for #1339

Plan boundary: after step 1
Stage: plan
Level: full --submit

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.

1. `/sc:workflow .dev/issues/1339/issue-summary.md --depth standard --handoff none`
   - Input: `@.dev/issues/1339/issue-summary.md`. The tested wording and its evidence are in `.dev/issues/1339/evidence/adopt-text.md` and `.dev/issues/1339/evidence/README3.md`; the plan must ship that wording with the one sentence that cites a template line number reworded (the shipped text names no template line number), plus a wording test, and must apply the byte-equal rule to the quality-gate file and its plugin mirror and to the three template copies.
2. `/sc:implement <the plan path printed by step 1>`

- Effort estimate: 3 hours
