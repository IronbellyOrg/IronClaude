/model claude-gw-tier1b

# Next steps for #1007

Plan boundary: after step 1
Stage: plan
Level: full submit

Run these in order, after the `/model` line (use `claude-gw-tier2` when `claude-gw-tier1b` is not in your /model list). `/sc:issue` itself does not run them: the agent it launches does.

1. `/sc:workflow "Implement issue 1007 (RP-10, reflect panel engine, opt-in) as scoped in @.dev/issues/1007/issue-summary.md, the accuracy check and the issue's Done when list: make --t2-engine panel work as an opt-in Tier 2 engine, keep legacy the default, keep contract 1.9.0 and the verdict tests unchanged, and write the G-Q1 decision rule and procedure as part of the plan." --depth standard --handoff none`
   - Input: `@.dev/issues/1007/issue-summary.md` and `@.dev/issues/1007/accuracy-check.md`
   - Read RP-4's plan, which binds this issue, with `git show origin/ironbelly/issue-1001:.dev/research/review-panel-unify/rp-4-unification-plan.md` (pull request 1067, open; read it from origin/integration if merged). Pull requests 1068, 1070 and 1072 carry the plans of RP-5, RP-6 and RP-9 on their own branches.
2. `/sc:implement <plan path printed by step 1>`
   - Input: the actual printed plan `.dev/tasks/to-do/<id>/<id>.md`
   - **Coordinator limit, in force for this agent:** build the opt-in `panel` engine and its tests. Do NOT start any live model evaluation run (G-Q1 or G-Q2) and do NOT flip the default engine. The default stays `legacy`. Write G-Q1 into the pull request body as "not run, no flip, carried forward", with the decision rule written; the coordinator asks the owner before any live run or flip. Cards D3-b, D7-a and D8-a allow the run, so it is a cost decision, not a ban.
3. Post nothing on any issue; the coordinator posts. Nothing on 550, 877, 733, 734, 890 or the lab (#487). Delete no worktree or branch.

- Effort estimate: 24 hours (about 16 for the opt-in engine and tests; the G-Q1 runs are not part of this claim)
- Owner note (2026-12-02): the owner lifted the rule that a step waits for the one before it to close; this claim started when pull request 1072 for issue 1006 was open.
