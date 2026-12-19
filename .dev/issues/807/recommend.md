# /sc:recommend output for #807

- Recorded: 2026-12-03T22:10:00Z
- Goal sent: Pick the next-step chain for GitHub issue https://github.com/IronbellyOrg/IronClaude/issues/807. Type: feature. Complexity: simple. Summary: .dev/issues/807/issue-summary.md. Suggested route (default row "Feature, simple"): /model claude-gw-tier2; 1. /sc:workflow .dev/issues/807/issue-summary.md --depth quick --handoff none; 2. /sc:implement <plan path printed by step 1>

The block below is the skill's output, copied verbatim.

````text
Goal: add one ledger checklist line to .github/PULL_REQUEST_TEMPLATE.md (issue 807).

Level: 2 — guide section 1, 3.3, row `small-change`

Changes files: yes (.github/PULL_REQUEST_TEMPLATE.md, plus any test that pins the template text)

Run these in order:

1. /sc:implement "Add one checklist line to .github/PULL_REQUEST_TEMPLATE.md: 'Ledger: .dev/tasks/<pkg>/... (every task QA passed), or not applicable' (issue 807, see .dev/issues/807/issue-summary.md); update any test that pins the template text"
2. inspect actual verification and run the related test if it has not run

Notes:
- One file, one edit, exact change known: the small-change row fits; a written plan through /sc:workflow adds no value here.

Sources verified:
- src/superclaude/core/HOW-WE-WORK.md (routing table, row `small-change`)
- ~/.claude/commands/sc/implement.md (inline prompt input is a documented input form)
- auggie semantic rank: skipped (matched row)
````
