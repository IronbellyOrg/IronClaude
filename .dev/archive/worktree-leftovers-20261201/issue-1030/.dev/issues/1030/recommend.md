# /sc:recommend output for #1030

- Recorded: 2026-12-01T22:05:00Z
- Goal sent: Pick the next-step chain for GitHub issue https://github.com/IronbellyOrg/IronClaude/issues/1030. Type: bug. Complexity: medium. Summary: .dev/issues/1030/issue-summary.md. Suggested route: the default "Bug, medium" row.

The block below is the skill's output, copied verbatim.

````text
Goal: pick the next-step chain for issue 1030, a medium bug in the closeout script (steps do not refuse a pull request that has not merged).

Level: not on the six-level scale for a bug; routing row `bug` of the guide (section "bug"), compatible with the suggested default row.

Changes files: planned fix touches settle.sh, two refs, SKILL.md and tests/skills/test_closeout_protocol.py (more than one source file), so the written-plan route applies, not a native edit.

Run these in order:

1. /sc:troubleshoot "Closeout script steps do not refuse a pull request that has not merged, so a hand-run on an open pull request prints a result as if it merged" --fix --context .dev/issues/1030/issue-summary.md --scope src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh
2. read the REPORT.md it prints and keep its status and blockers
3b. ordinary planned fix: build the /sc:workflow package from the report, then /sc:implement <printed plan path>

Sources verified:
- /home/coder/.claude/HOW-WE-WORK.md (routing table, row `bug`)
- the closeout skill files named in the summary (not re-read here)
- auggie semantic rank: skipped (matched row)
````
