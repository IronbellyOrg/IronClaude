/model claude-gw-tier2

# Next steps for #1120

Plan boundary: before step 1
Stage: debug
Level: full --submit

Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (to the last step at level `full`, with `--submit` also commit, push and the pull request through `/sc:pr-submit --monitor 3`), or you do after `--pipeline none`.

1. `/sc:troubleshoot "closeout: the file-set retry in branch-landed.sh ignores the merge kind and a rebase add-then-delete reads as different, and the reopen guard in settle.sh misses a same-second reopen" --fix --context @.dev/issues/1120/issue-summary.md --scope src/superclaude/skills/sc-closeout-protocol/scripts`
   - Input: `@.dev/issues/1120/issue-summary.md`
2. `/sc:implement <plan path printed by step 1>`
3. `/sc:pr-submit --monitor 3` (the level `full` with `--submit` runs it after implementation; it never merges)

- Effort estimate: 10 hours
