/model claude-gw-tier1b (use claude-gw-tier2 when claude-gw-tier1b is not in your /model list)

# Next steps for #1103

Plan boundary: after step 3

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (to the last step at level `full`, then commit, push and `/sc:pr-submit --monitor 3` with `--submit`). The order is the owner's, given in chat on 2026-12-02: a quick brainstorm, then design, then workflow, then implement.

1. `/sc:brainstorm "Project filter on the sweep command (issue 1103): how should the sweep collection read only the project's own worktrees and sessions? Compare, without choosing in advance: filter before reading versus after; which identifier is reliable (the worktree folder of --root, the repo id, or the Run); what stays host-wide, if anything, behind an explicit flag; how the contract sentence of WC-19 that says the sweep command has no project filter changes." --depth quick --output .dev/issues/1103/brainstorm`
   - Input: `@.dev/issues/1103/issue-summary.md`
2. `/sc:design @.dev/issues/1103/brainstorm --type component --format spec`
   - Use the brainstorm output of step 1 and the issue body; the design names the exact change to `src/superclaude/cli/sweep/`, the report, the tests and the WC-19 wording.
3. `/sc:workflow "Plan the implementation of issue 1103 from the design of step 2 and @.dev/issues/1103/issue-summary.md" --strategy systematic --depth standard`
   - Include the two-project fixture test as plan tasks (live runs that are part of a plan are approved by the owner). Stop at the tasklist package before the next step, which is the plan boundary.
4. `/sc:implement <the tasklist package path printed by step 3>`
   - At level `full` this step runs without waiting; at the end the launch prompt's commit, push and `/sc:pr-submit --monitor 3` steps follow (level `full --submit`). The agent never merges.

- Effort estimate: 16 hours
