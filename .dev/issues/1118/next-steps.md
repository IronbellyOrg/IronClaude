/model claude-gw-tier1b

# Next steps for #1118

Plan boundary: after step 1
Stage: plan
Level: full --submit

Run these in order, after the `/model` line. Use `claude-gw-tier2` when `claude-gw-tier1b` is not in your `/model` list. `/sc:issue` itself does not run these commands. The plan stage stops at the tasklist package; do not run `/sc:implement` or `/task` for this stage.

1. `/sc:workflow @.dev/issues/1118/issue-summary.md --depth standard --handoff none`
   - Input: `@.dev/issues/1118/issue-summary.md`
   - Reconcile the original acceptance criteria with the completed fixes and recorded rerun in PR #1145. Do not repeat them.
   - The remaining harness-printing work is owned by issue #1142, with its component design already merged in PR #1205. Reuse that design and existing work once; do not create a parallel implementation under #1118 or repeat the settled design decision.
   - The 8-hour estimate is for that shared remaining work, not additional implementation authorized under #1118. Historical recorded failures are not passes; no fresh paid rerun is needed just to create this plan.
   - The request is `full --submit`, but an existing launch retains its stored level and submit permission; re-claiming does not upgrade that launch. Submission, if a new launch is actually made with that permission, follows the launch prompt and never merges anything.

- Effort estimate: 8 hours (shared remaining harness work under #1142)
