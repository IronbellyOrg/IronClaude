# /sc:recommend output for #1081

- Recorded: 2026-12-11T02:47:36Z
- Goal sent: Pick the next-step chain for GitHub issue https://github.com/IronbellyOrg/IronClaude/issues/1081. Type: bug. Complexity: medium. Summary: .dev/issues/1081/issue-summary.md. Suggested route (default row "Bug, medium" of the /sc:issue chains): /model claude-gw-tier1b; 1. /sc:troubleshoot "readtime-cover.sh in the gap coverage task package of issue 761 points at the old to-do package path and an uncommitted draft, and the review items of PR 1079 were left open" --fix --context .dev/issues/1081/issue-summary.md --scope .dev/releases/backlog/issue-watcher-zero-setup/gap-coverage-761.md; 2. /sc:implement <plan path printed by step 1>. The issue body's Fix approach is an agent's proposal, not an approved plan.

The block below is the skill's output, copied verbatim.

````text
Goal: pick the chain of next steps for issue 1081, the open review items left after PR 1079. There are three:
- the stale package path in `readtime-cover.sh` (fix it or mark the script archived);
- a re-read of gaps 13, 14, 16 and 17 and the three uncorrected changes;
- registering the issue and PR numbers and the post-pin paths, or listing them with a reason.

Level: 3, guide section 1 and 3.3, routing row `simple-plan`. The default "Bug, medium" row starts with `/sc:troubleshoot`, which finds the cause of a failure. Here the cause is already known (a moved package folder) and most of the work is review and document edits across a few files, so an ordinary checked plan fits better.

Changes files:
- Step 1: writes a plan package under `.dev/tasks/to-do/`.
- Step 3: edits the script and docs it names: `readtime-cover.sh` (and `credit-lint.sh`, which has the same stale paths) and `.dev/releases/backlog/issue-watcher-zero-setup/gap-coverage-761.md`.
- Never: commits, pushes or GitHub writes.

Run these in order:

1. `/sc:workflow .dev/issues/1081/issue-summary.md --depth standard --handoff none`
2. Read the plan it prints at `.dev/tasks/to-do/<id>/<id>.md` and its review result.
3. `/sc:implement <the plan path printed by step 1>`

Notes:
- REQ-1081002 needs a person to re-read the four gap sections and the three corrections. The plan should prepare that review (what changed, where, against which source) and leave the confirmation to you, not mark it done itself.
- The document's frozen lines (verdicts, states, owners, slots) must not change in the same pull request as a wording fix. The plan keeps them apart.
- The slot status in the issue is out of date: all 18 slots are answered (PR #1106).
- The issue body's Fix approach is an agent's proposal, not an approved plan.

Default row not used: "Bug, medium" (`/sc:troubleshoot --fix`), because the cause is known and the work is planned review and edits, not diagnosis.

Sources verified:
- `src/superclaude/core/HOW-WE-WORK.md` (routing table, row `simple-plan`)
- `~/.claude/commands/sc/workflow.md` (Read; `--depth standard` and `--handoff none` are declared)
- `~/.claude/commands/sc/implement.md` (takes the plan path)
- auggie semantic rank: skipped (matched row)
````
