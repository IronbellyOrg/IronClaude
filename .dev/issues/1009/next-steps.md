/model claude-gw-tier1b

# Next steps for #1009

Plan boundary: after step 1
Stage: plan
Level: full submit

Run these in order, after the `/model` line (use `claude-gw-tier2` when `claude-gw-tier1b` is not in your /model list). `/sc:issue` itself does not run them: the agent it launches does.

1. `/sc:workflow "Implement issue 1009 (RP-12, cross-caller integration check and final caller document) as scoped in @.dev/issues/1009/issue-summary.md, the accuracy check and the issue's Done when list: one test that spec-panel and reflect's panel engine resolve the same template and parse through the shared finding model, and the update of docs/reference/review-panel-callers.md to the shipped paths with rollback notes. No production feature code." --depth standard --handoff none`
   - Input: `@.dev/issues/1009/issue-summary.md` and `@.dev/issues/1009/accuracy-check.md`
   - This step needs the work of RP-5 (pull request 1068), RP-6 (1070), RP-9 (1072) and RP-10 (1073), which exist only as plans on their open branches (origin/ironbelly/issue-1002, -1003, -1006, -1007). Read them from there, or from origin/integration if they have merged.
2. `/sc:implement <plan path printed by step 1>`
   - Input: the actual printed plan `.dev/tasks/to-do/<id>/<id>.md`
   - **If the reflect panel engine and the shared finding model are not yet built and merged on origin/integration when you reach this step, the cross-caller test cannot run for real.** Do not fake them and do not build them. Write the plan, and in the pull request body list exactly which parts of the test wait for which issue (1002 or 1007); write the part you can (the document update, the test skeleton marked as waiting) and stop there. The coordinator reruns this step after those issues merge.
3. Post nothing on any issue; the coordinator posts, including the D2-b recording of issue 520 AC4 on issue 992. Nothing on 550, 877, 733, 734 or 890. Delete no worktree or branch.

- Effort estimate: 12 hours
- Owner note (2026-12-02): the owner lifted the rule that a step waits for the one before it to close; this claim started when pull request 1073 for issue 1007 was open. The Project Status is Implement, but there is no tasklist, so the chain starts at plan.
