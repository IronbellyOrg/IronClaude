# /sc:recommend output for #517

- Recorded: 2026-11-24T23:36:00+00:00
- Goal sent: Pick the next-step chain for GitHub issue https://github.com/IronbellyOrg/IronClaude/issues/517. Type: bug. Complexity: medium. Summary: .dev/issues/517/issue-summary.md. Suggested route: default row "Bug, medium" (`/sc:troubleshoot ... --fix`, then `/sc:implement <plan path>`). Stage note: stage debug, level none, so step 1 is `/sc:troubleshoot` without `--fix` and there is no `/sc:implement` step.

The block below is the skill's output, copied verbatim.

````text
Goal: Diagnose why the ccsession proxy fails every request when a tier's first model rejects the default medium effort, instead of falling through to the next model (issue 517, debug stage, no fix).

Level: 3.4 (bug row) - guide section 3.4, row `bug`

Changes files: writes the troubleshoot report folder under .dev/troubleshoot/ only; no source or Git changes.

Run these in order:

1. /sc:troubleshoot "ccsession proxy fails every request when a tier's first model rejects the default medium effort and never falls through to the next model" --type bug --scope src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py --context .dev/issues/517/issue-summary.md
2. Read .dev/troubleshoot/<name>-<timestamp>/REPORT.md and keep its status and blockers.
(Steps 3a and 3b of the row are not selected: the debug stage is diagnosis-only, and --fix is only added at --pipeline full.)

Notes:
- Diagnosis-only stops after step 2; no speculative fix for an unconfirmed, failed or blocked result.
- `--fix` is left out because the claim level is none.

Sources verified:
- /home/coder/.claude/HOW-WE-WORK.md and src/superclaude/core/HOW-WE-WORK.md (routing table, row `bug`)
- /home/coder/.claude/commands/sc/troubleshoot.md (Read: --type, --scope, --context, --fix, --depth verified in the options table)
- auggie semantic rank: skipped (matched row)
````
