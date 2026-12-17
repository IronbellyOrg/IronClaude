/model claude-gw-tier1b

# Next steps for #1006

Plan boundary: after step 1
Stage: plan
Level: full submit

Run these in order, after the `/model` line (use `claude-gw-tier2` when `claude-gw-tier1b` is not in your /model list). `/sc:issue` itself does not run them: the agent it launches does.

1. `/sc:workflow "Implement issue 1006 (RP-9, shared telemetry record) as scoped in @.dev/issues/1006/issue-summary.md and the issue's Done when list: add the optional served-model, token-lane and reconciliation fields to review-telemetry/1 plus the format provenance of goal G3, keep every old record valid, and change only the allowed files." --depth standard --handoff none`
   - Input: `@.dev/issues/1006/issue-summary.md` and `@.dev/issues/1006/accuracy-check.md`
   - If the issue needs a decision from RP-4's plan, read it with `git show origin/ironbelly/issue-1001:.dev/research/review-panel-unify/rp-4-unification-plan.md` (pull request 1067, open; read it from origin/integration if it has merged).
2. `/sc:implement <plan path printed by step 1>`
   - Input: the actual printed plan `.dev/tasks/to-do/<id>/<id>.md`
   - Stop and write into the pull request body if the work needs a file outside the allowed list; do not widen the scope and do not touch the lab (#487).
3. Post nothing on any issue; the coordinator posts. Nothing on 550, 877, 733, 734 or 890. Delete no worktree or branch.

- Effort estimate: 12 hours
- Owner note (2026-12-02): the owner lifted the rule that a step waits for the one before it to close; this claim started when pull request 1071 for issue 1004 was open. The Project Status is Implement, but there is no tasklist, so the chain starts at plan.
