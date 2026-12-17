# /sc:recommend output for #751

- Recorded: 2026-11-23T22:25:00Z
- Goal sent: Pick the next-step chain for GitHub issue https://github.com/IronbellyOrg/IronClaude/issues/751. Type: bug. Complexity: medium. Summary: .dev/issues/751/issue-summary.md. Suggested route (default row "Bug, medium"): /model claude-gw-tier1b; 1. /sc:troubleshoot "<symptom>" --fix --context .dev/issues/751/issue-summary.md --scope src/superclaude/cli/issue_watch/; 2. /sc:implement <plan path printed by step 1>. Note: claimed with --stage debug and --pipeline none, so step 1 is /sc:troubleshoot without --fix.

The block below is the skill's output, copied verbatim.

````text
Goal: diagnose why the issue watcher never retries a failed first run (issue 751).

Level: not on the six-level scale (diagnosis-only stage) - routing guide, troubleshoot entry

Changes files: the diagnosis report only (.dev/troubleshoot/<slug>-<timestamp>/REPORT.md); no source changes without --fix.

Run in order:

1. /sc:troubleshoot "The issue watcher never retries a failed first run: dispatch.py calls first_run only when it generates a missing config, so a config left enabled: false after worktree_invalid stays disabled and the label, state and lock stay manual" --type bug --context .dev/issues/751/issue-summary.md --scope src/superclaude/cli/issue_watch/

Notes:
- --fix is verified in ~/.claude/commands/sc/troubleshoot.md but is left out: the stage is debug at --pipeline none, and --fix only applies at --pipeline full.
- The default row's step 2 (/sc:implement) is not used: the debug stage stops at the report.

Sources verified:
- /home/coder/.claude/HOW-WE-WORK.md (troubleshoot entries)
- /home/coder/.claude/commands/sc/troubleshoot.md (option table: --type, --scope, --context, --fix, --depth)
- auggie semantic rank: skipped (matched row)
````
