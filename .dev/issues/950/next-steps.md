/model claude-gw-tier1b   (use claude-gw-tier2 when tier1b is not in your /model list)

# Next steps for #950

Plan boundary: after step 1
Stage: spec
Level: none

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: you do, after `--pipeline none`.

1. `/sc:brainstorm "A worker-scoped Stop hook that blocks ending a turn without worker_done or ask: how to identify a worker safely, the exceptions, loop and spam control, and rollout (issue 950) @.dev/issues/950/issue-summary.md" --depth deep --research deep --codebase --blind --handoff design`
   - Input: `@.dev/issues/950/issue-summary.md`; the open question is a trustworthy worker identity and delivery-state source for a hook.
   - Stops at the brainstorm output (`merged-requirements.md`); the design handoff only prints a suggestion. `/sc:design` is not run here.
2. Last step: write `.dev/issues/950/result.md` with three lines: `outcome`, `artifacts`, `pull_request`.

- Effort estimate: 24 hours
