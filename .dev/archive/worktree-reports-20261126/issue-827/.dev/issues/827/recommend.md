# /sc:recommend output for #827

- Recorded: 2026-11-25T04:30:00Z
- Goal sent: Pick the next-step chain for GitHub issue https://github.com/IronbellyOrg/IronClaude/issues/827. Type: feature. Complexity: simple. Summary: .dev/issues/827/issue-summary.md. Suggested route: the "Feature, simple" default row, with `--stage debug --pipeline worktree` making step 1 the stage command `/sc:troubleshoot` without `--fix`, and the plan boundary after step 1.

The block below is the skill's output, copied verbatim.

````text
Goal: Pick the next-step chain for disposable observation test issue 827 (no code change wanted).

Level: not on the six-level scale (a supporting task) - guide row `bug` (closest routing row; the issue is not a bug and no row matches a no-change observation issue, so the stage command from --stage debug stands)

Changes files: the troubleshoot run writes its report under .dev/troubleshoot/<name>-<timestamp>/; no source files change.

Run these in order:

1. /sc:troubleshoot "disposable launch-level observation test issue, nothing is broken and no code change is wanted" --depth quick --context @.dev/issues/827/issue-summary.md --scope docs/designs/sc-issue-launch-level-hook.md
2. Stop at the report. No /sc:implement step: the issue asks for no implementation.

Notes:
- `--depth`, `--context` and `--scope` are listed in the option table of ~/.claude/commands/sc/troubleshoot.md. `--fix` is left out, because `--depth quick` with `--fix` is a STOP and the stage at level worktree runs without it.

Sources verified:
- /home/coder/.claude/HOW-WE-WORK.md (routing table, row `bug`)
- /home/coder/.claude/commands/sc/troubleshoot.md (option table, Read)
- auggie semantic rank: skipped (matched row)
````
