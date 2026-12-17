# Documentation Context Card

**Generated**: 2026-12-01T22:04:40Z
**Wave**: 1.5
**Scope**: src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh

## Release context

- **Release**: None found
- **Artifacts**: none
- **Summary**: `.dev/releases/` has no current/ or complete/ tree and nothing about closeout.
- **Confidence**: 0.9 (confidence in the miss)

## Architectural docs consulted

- `/home/coder/workspaces/worktrees/IronClaude/issue-1030/docs/designs/sc-closeout.md` — verdict: `current` — branch-landed.sh alone decides merged; the skill writes only after MERGED (D3); other verdicts STOP E-NOT-MERGED; with match=differs each settle step prints escalated why=merge_differs and writes nothing (D17). Merge check is stated at skill level only.
- `/home/coder/workspaces/worktrees/IronClaude/issue-1030/docs/designs/issue-closeout-coordinator-route.md` — verdict: `current` — closeout acts only on MERGED; the coordinator and /sc:closeout each check merge (two reads); nothing about settle.sh refusing on a hand-run.
- `/home/coder/workspaces/worktrees/IronClaude/issue-1030/docs/user-guide/commands.md` — verdict: `unknown` — unread candidate.

> CAUTION: docs/user-guide/commands.md is unknown per the Section 2 currency check; treat its claims as advisory, not authoritative.

## Restrictions / decisions that constrain the fix

- `src/superclaude/skills/sc-closeout-protocol/SKILL.md:62` (wave 1 truth check) — "Only `MERGED` goes on. ... nothing is written"
- `src/superclaude/skills/sc-closeout-protocol/SKILL.md:63` (--match precedence) — "With `differs` each step prints `escalated why=merge_differs` and writes nothing, so the rule lives in the script."
- `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:36` (write set) — "# Writes  : gh issue comment and gh issue close for the issue, and the Orca task update."
- `src/superclaude/skills/sc-closeout-protocol/refs/settle.md:3` (closed why tokens) — "`scripts/settle.sh check` reads the escalation table below at run time, so keep the table format exact."
- `docs/designs/sc-closeout.md:59` (decision D3) — "The skill writes only after a verdict of `MERGED`."
- `tests/skills/test_closeout_protocol.py:3736` (source scan) — NEVER_IN_A_SCRIPT forbids worker-*, gh pr merge, git push/commit/add, gh issue reopen/edit, gh api -X in settle.sh and branch-landed.sh
- `tests/commands/test_closeout_command.py:135` (plugin parity) — the plugin mirror of the whole closeout skill must be a byte copy of src

## Re-frame signals

- The documented contract is that nothing is written unless the PR is MERGED, and that the "rule lives in the script" for match=differs; the symptom is a deviation from D3 at the script level, not documented behaviour. A code change is consistent with the docs.
- Fix must keep new reason tokens inside the closed sets that `check` reads from refs/settle.md, and must be mirrored byte-for-byte into plugins/superclaude/skills/sc-closeout-protocol/ (this checkout already differs, per the analysis).
