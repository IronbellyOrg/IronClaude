/model claude-gw-tier1b

# Next steps for #1001

Plan boundary: after step 1
Stage: spec
Level: full submit

Run these in order, after the `/model` line (use `claude-gw-tier2` when `claude-gw-tier1b` is not in your /model list). `/sc:issue` itself does not run them: the agent it launches does.

1. `/sc:design @.dev/issues/1001/issue-summary.md --type architecture --format spec`
   - Input: `@.dev/issues/1001/issue-summary.md` and `@.dev/issues/1001/accuracy-check.md`
   - The issue states its requirements and acceptance criteria (Gate P), and its four owner cards are answered, so go straight to design; do not run a brainstorm. The design output is the structure of the decision record.
2. Write the decision record to the one allowed file `.dev/research/review-panel-unify/rp-4-unification-plan.md` exactly as the issue's goals G1 to G6 and "Done when" list ask: one decision per contract of the PR 940 port list, the OQ-7 owner and date, the engine cutover order, the gate split, the branch rule (card D11-a), the fates of the 13 shadow-runs commits (from RP-1's record), the durable place for the RP-3 inventory, the stoprule report fixture RP-5 uses, the Convergence section for the owner's D1 condition, and every owner card answer quoted with its date and words (read the cards on issue 992). RP-3's inventory is only on the branch `origin/ironbelly/issue-1000` (pull request 1064, open): read it with `git show origin/ironbelly/issue-1000:.dev/research/review-panel-unify/rp-3-tasklist-experiment-inventory.md`. If any card answer you need is missing, stop and write that into the pull request body; do not write a default in its place. Touch no other product file. Run Gate P and the G-A gate of the issue and record the output.
3. Post nothing on any issue; the coordinator posts comments on 1001 and 992. Nothing on 550, 877, 733, 734 or 890. Delete no worktree or branch and do not drop any of the 13 shadow-runs commits; the plan only records their fates.

- Effort estimate: 18 hours
- Owner note (2026-12-02): the owner lifted the rule that a step waits for the one before it to close; this claim started when pull request 1064 for issue 1000 was open.
