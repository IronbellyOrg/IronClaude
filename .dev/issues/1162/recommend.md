# /sc:recommend output for #1162

- Recorded: 2026-12-16T07:40Z
- Goal sent: Pick the next-step chain for GitHub issue https://github.com/IronbellyOrg/IronClaude/issues/1162. Type: bug. Complexity: simple. Summary: .dev/issues/1162/issue-summary.md. Suggested route: default row "Bug, simple" (/sc:troubleshoot --fix, then /sc:implement). Note: the repair already merged in PR #1265.

The block below is the skill's output, copied verbatim.

````text
Goal: choose the next-step chain for issue #1162 (swarm result-contract links left empty; the repair already merged in PR #1265).
Level: not on the six-level scale (a supporting task) — guide section 3.4, row `bug`
Run these in order:
1. /sc:troubleshoot "<symptom; confirm PR #1265 against the acceptance criterion>" --type bug --fix --context .dev/issues/1162/issue-summary.md --scope src/superclaude/cli/swarm
2. read .dev/troubleshoot/<name>-<timestamp>/REPORT.md and preserve its status and blockers
3b. /sc:implement <plan path printed by step 1's fix offer> (only when the report confirms a change is needed)
Notes: --depth quick with --fix is invalid; no speculative fix for an unconfirmed, failed or blocked result; if the merged repair is complete and tested, stop after step 2.
Sources verified: /home/coder/.claude/HOW-WE-WORK.md (routing table, row `bug`); /home/coder/.claude/commands/sc/troubleshoot.md (Read); auggie semantic rank: skipped (matched row)
````
