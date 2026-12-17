/model claude-gw-tier2

# Next steps for #1011

Plan boundary: after step 1
Stage: plan
Level: full submit

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does.

1. `/sc:workflow "Implement issue 1011 (RP-14, closeout record of issue 549's transition items) as scoped in @.dev/issues/1011/issue-summary.md, the accuracy check and the issue's Done when list: write one closeout record at .dev/research/review-panel-unify/rp-14-closeout-record.md that records AC4's final research-commit check, AC5, AC6 and AC8 under cards D9-a and D11-a, lists worktrees and branches from read-only commands, and says plainly which items wait for pull requests that are not merged yet." --depth standard --handoff none`
   - Input: `@.dev/issues/1011/issue-summary.md` and `@.dev/issues/1011/accuracy-check.md`
2. `/sc:implement <plan path printed by step 1>`
   - Input: the actual printed plan `.dev/tasks/to-do/<id>/<id>.md`
   - Use only read-only commands for the evidence: `orca worktree list`, `git branch -a`, `gh pr view`, `gh issue view`. **Delete no worktree and no branch.** The coordinator archived and removed the worktrees issue-549-rpanel, issue-997, issue-695 and issue-998 on 2026-12-02 on the owner's typed instruction; record that as completed cleanup, with the archive path /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/archive/worktree-leftovers-20261202/.
   - Where an item depends on a chain pull request that is not merged (1075, 1074, 1073, 1072, 1071, 1070, 1068, 1067, 1064 as of 10:30 UTC), write "waiting for pull request <n>" in the record instead of guessing; the coordinator reruns this step after the merges.
3. Post nothing on any issue; the coordinator posts, including anything on 549 and 992. Nothing on 550, 877, 733, 734 or 890.

- Effort estimate: 6 hours
- Owner note (2026-12-02): the owner lifted the rule that a step waits for the one before it to close; this claim started when pull request 1075 for issue 1010 was open. The Project Status is Implement, but there is no tasklist, so the chain starts at plan.
