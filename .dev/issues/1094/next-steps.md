/model claude-gw-tier1b (use claude-gw-tier2 when claude-gw-tier1b is not in your /model list)

# Next steps for #1094

Plan boundary: after step 1
Stage: plan
Level: full --submit

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (to the last step at level `full`, then commit, push and `/sc:pr-submit --monitor 3` with `--submit`).

1. `/sc:workflow "Plan the fix for issue 1094 (a coordinator must read only its own project: filter messages by its own Run and terminal, worktree and prompt-wait listings by its own project folder; other projects' sessions are ignored except for the read-only peer question of WC-18) from @.dev/issues/1094/issue-summary.md and the issue body. Read src/superclaude/core/WORKER-CONTRACT.md from origin/integration (the checkout may be older). The accuracy check corrected two claims: the sweep CLI is not limited to the checkout it is given, and PR 1087 is unrelated; follow the accuracy-check comment, not the issue text, where they differ. The plan covers the contract and routing-guide wording (outside machine-read tables), the plugin copy of the guide, tests that pin the wording and fail when the scope clause is removed, and a recorded note of what the Coder launch prompt must say (the Coder change itself is outside this repository and is not made here). Start with the brainstorm step of the issue's Fix approach, include any live runs as plan tasks (live runs that are part of a plan are approved by the owner), and stop at the tasklist package." --strategy systematic --depth standard`
   - Input: `@.dev/issues/1094/issue-summary.md`
   - Stop at the tasklist package it writes; never run `/sc:implement` or `/task` for this stage.

- Effort estimate: 8 hours
