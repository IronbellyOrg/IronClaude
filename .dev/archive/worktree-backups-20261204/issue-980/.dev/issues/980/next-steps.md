/model claude-gw-tier1b (use claude-gw-tier2 when claude-gw-tier1b is not in your /model list)

# Next steps for #980

Plan boundary: after step 1
Stage: plan
Level: full --submit

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (to the last step at level `full`, then commit, push and `/sc:pr-submit --monitor 3` with `--submit`).

1. `/sc:workflow "Plan the fix for issue 980 (asks from worker terminals must reach the coordinator or the owner) from @.dev/issues/980/issue-summary.md and the issue body. The four owner decisions of 2026-12-02 in the issue are FIXED inputs: both channels (push where a Dispatch is bound, polling as the safety net, one id per ask), the marker line DECISION NEEDED: at the end of any decision message (worker contract, launch prompt and a test that pins it), asks from sessions started by /sc:issue --claim bound to the Run with a stated delivery time, and a safety net that does not depend on one session's memory. Start the plan with the brainstorm step of the issue's Fix approach (how to build the four decisions only), include the real paid end-to-end suite of the Test plan as plan tasks (live runs that are part of a plan are approved by the owner), and stop at the tasklist package." --strategy systematic --depth standard`
   - Input: `@.dev/issues/980/issue-summary.md`
   - Stop at the tasklist package it writes; never run `/sc:implement` or `/task` for this stage.

- Effort estimate: 40 hours
