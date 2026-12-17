/model claude-gw-tier1b

# Next steps for #1002

Plan boundary: after step 1
Stage: plan
Level: full submit

Run these in order, after the `/model` line (use `claude-gw-tier2` when `claude-gw-tier1b` is not in your /model list). `/sc:issue` itself does not run them: the agent it launches does.

1. `/sc:workflow "Implement issue 1002 (RP-5, one shared finding model in code) as scoped in @.dev/issues/1002/issue-summary.md, the issue's Done when list and the RP-4 plan read with git show origin/ironbelly/issue-1001:.dev/research/review-panel-unify/rp-4-unification-plan.md (sections 3, 6.4, 6.5 and Convergence C1 to C3). Code change in src/superclaude/cli/review/ only; the reflect code and contract stay untouched." --depth standard --handoff none`
   - Input: `@.dev/issues/1002/issue-summary.md` and `@.dev/issues/1002/accuracy-check.md`
   - The plan's allowed files are the issue's list plus what RP-4 section 6.5 adds (including `tests/review/test_review_default_template.py` for card D5-A). Read RP-4's plan, and RP-3's inventory if needed, from the branches `origin/ironbelly/issue-1001` and `origin/ironbelly/issue-1000`; if pull request 1067 has merged by the time you read it, read it from origin/integration instead and use that version.
2. `/sc:implement <plan path printed by step 1>`
   - Input: the actual printed plan `.dev/tasks/to-do/<id>/<id>.md`
   - Stop rule from the issue: if the round-trip test cannot pass, do not reword issue 520's AC1b and do not decide a card: stop, write that into the pull request body, and card D1 goes back to the owner.
3. Post nothing on any issue; the coordinator posts. Nothing on 550, 877, 733, 734 or 890. Delete no worktree or branch.

- Effort estimate: 24 hours
- Owner note (2026-12-02): the owner lifted the rule that a step waits for the one before it to close; this claim started when pull request 1067 for issue 1001 was open.
