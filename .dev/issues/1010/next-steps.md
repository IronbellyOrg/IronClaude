/model claude-gw-tier2

# Next steps for #1010

Plan boundary: after step 1
Stage: research
Level: full submit

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does.

1. `/sc:research "Verify in this repository whether any tasklist review panel experiment design is classed proven in the RP-3 inventory (read it with git show origin/ironbelly/issue-1000:.dev/research/review-panel-unify/rp-3-tasklist-experiment-inventory.md, or from origin/integration if pull request 1064 has merged): recount the classes, check each row's evidence path, and state whether the none-proven rule of issue 1010 applies" --depth quick`
   - Input: `@.dev/issues/1010/issue-summary.md` and `@.dev/issues/1010/accuracy-check.md`
   - This research is internal: read the repository, not the web.
2. Write the record to the one allowed file `.dev/research/review-panel-unify/rp-13-proven-designs-retest.md`: the recount, the inventory link and pull request 1064, the three excluded background rows, and the statement "none proven: no fold-in and no G-Q2 re-test ran". If your recount finds any proven design, stop: write that into the pull request body and do not start a fold-in or any live model run. Touch no other product file. Run the G-A gate of the issue's Done when list and record its output.
3. Post nothing on any issue; the coordinator posts the finding on 1010 and 992 and closes 1010 only on the owner's typed go. Never anything on 550, 877, 733, 734 or 890. Run no live model evaluation. Delete no worktree or branch.

- Effort estimate: 2 hours
- Owner note (2026-12-02): the owner lifted the rule that a step waits for the one before it to close; this claim started when pull request 1074 for issue 1009 was open.
