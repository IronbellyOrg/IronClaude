/model claude-gw-tier1b

# Next steps for #1003

Plan boundary: after step 1
Stage: plan
Level: full submit

Run these in order, after the `/model` line (use `claude-gw-tier2` when `claude-gw-tier1b` is not in your /model list). `/sc:issue` itself does not run them: the agent it launches does.

1. `/sc:workflow "Implement issue 1003 (RP-6, spec-panel prose folds and the end-to-end loop test) as scoped in @.dev/issues/1003/issue-summary.md and the issue's Done when list. Pull request 1048 already folded the diffgate wording into the command files; do only what the accuracy check says remains: align the shared prompt file and add the one end-to-end loop test. Allowed files per the accuracy check, including the plugin mirror." --depth standard --handoff none`
   - Input: `@.dev/issues/1003/issue-summary.md` and `@.dev/issues/1003/accuracy-check.md`
   - Read RP-4's plan, if the issue needs a decision from it, with `git show origin/ironbelly/issue-1001:.dev/research/review-panel-unify/rp-4-unification-plan.md` (pull request 1067, open; read it from origin/integration if it has merged).
2. `/sc:implement <plan path printed by step 1>`
   - Input: the actual printed plan `.dev/tasks/to-do/<id>/<id>.md`
   - If the planned "no fourth review" proof needs a production edit outside the allowed paths, stop and write that into the pull request body; do not widen the scope and do not change the review engine.
3. Post nothing on any issue; the coordinator posts. Nothing on 550, 877, 733, 734 or 890. Delete no worktree or branch.

- Effort estimate: 8 hours
- Owner note (2026-12-02): the owner lifted the rule that a step waits for the one before it to close; this claim started when pull request 1068 for issue 1002 was open. The Project Status is Implement, but there is no tasklist, so the chain starts at plan.
