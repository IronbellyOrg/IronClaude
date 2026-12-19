# /sc:recommend output for #942

- Recorded: 2026-11-30T13:08:00Z
- Goal sent: Pick the next-step chain for GitHub issue https://github.com/IronbellyOrg/IronClaude/issues/942. Type: bug. Complexity: medium. Summary: .dev/issues/942/issue-summary.md. Suggested route: the default row "Bug, medium" (/sc:troubleshoot ... --fix, then /sc:implement).

The block below is the skill's output, copied verbatim.

````text
Goal: Find why coordinators treat the grey autocomplete suggestion in a worker input box as unsent user text, and fix it without sending over a real draft.

Level: not on the six-level scale (a supporting task) - guide section 3.4, row `bug`

Changes files: step 1 writes a troubleshoot report under .dev/troubleshoot/; the fix steps edit source and tests.

Run these in order:

1. /sc:troubleshoot "Coordinators treat the grey autocomplete suggestion in a worker input box as unsent user text and do not prompt the worker" --fix --context .dev/issues/942/issue-summary.md --scope src/superclaude/core/WORKER-CONTRACT.md
2. 3b (ordinary planned fix): the --fix offer builds the /sc:workflow package from the report; then /sc:implement <plan path printed by step 1>, only when execution is requested

Notes:
- The default row of the /sc:issue chains matches the guide row `bug`, step 3b; no different route was chosen.
- Flags --fix, --context and --scope verified in ~/.claude/commands/sc/troubleshoot.md (option table).

Sources verified:
- ~/.claude/HOW-WE-WORK.md (routing table, row `bug`)
- ~/.claude/commands/sc/troubleshoot.md (Read, option table)
- ~/.claude/commands/sc/implement.md and ~/.claude/commands/sc/workflow.md (present)
- auggie semantic rank: skipped (matched row)
````
