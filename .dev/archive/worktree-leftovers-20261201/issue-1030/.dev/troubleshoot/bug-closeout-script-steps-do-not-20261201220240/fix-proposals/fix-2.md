# Fix 2 (from the Tier 2 refactoring-expert): the jq test inline in `load_pr`, evidence read moved up, entry `--pr` required

## Problem statement
`settle.sh` (src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh) tests no merge state in issue, audit, evidence, entry or task. `load_pr` (:759-769) fetches `mergedAt` and tests only for an object; evidence (:956) reads it and never refuses; entry (:1084-1137) has no PR argument; task (:1158-1253) never reads PR state.

## Proposed change
No single shared function (four different printers: `issue_out`, `task_out`, inline printf for EVIDENCE and ENTRY). One jq predicate `(.mergedAt // "") != ""` per step, after the `--match differs` check and before any output or write:
- issue and audit: in `load_pr` after the object test (:765): `jq -e '(.mergedAt // "") != ""' ... <<<"$PRJ" || { ISSUE_N=$OPT_ISSUE; issue_out escalated why=not_merged none; }`. One PRJ read, no second gh call.
- evidence: move the `tpr` read and its two `ev_fail` checks (:956-958) above `mktemp` (:947), after `resolve_repo` (:944); then the jq test printing `EVIDENCE escalated why=not_merged` and exit 1. `ev_fail` removes `EV_DIR` only when non-empty, so the move is safe.
- task: one small `gh pr view --json mergedAt` read after the usage check (:1190) and before the `not_reached` branch (:1194); failed read gives `task_lookup_failed`.
- entry: `--pr <PR>` required (`setfail usage "entry needs --pr"`), `resolve_repo`, the same read after the `differs` check (:1103) and before `--issue-open` (:1107); failed read gives `entry_command_failed`.
Token `not_merged` and sentence in refs/settle.md (:25, :28, :32, :36, new row after :61), refs/result.md:27, templates/result.md:12, SKILL.md :63-67 and :89, docs/designs/sc-closeout.md (:187, :235, :285, :412, :180, :359), `AUDIT_WHY_TOKENS`. Plugin twin: copy the whole skill dir from src (5 files already differ; nothing in the Makefile writes `plugins/`).

## Evidence
- tests/skills/test_closeout_protocol.py:4097-4109 reads only `cmd_audit`, `load_pr`, `find_issue`, `read_issue` for `issue_out` tokens; a guard in `load_pr` is seen.
- Makefile sync-dev writes only `.claude/`; build-plugin writes dist/plugins/superclaude.

## Risks
- Moving evidence's PR read above `mktemp` changes the order of gh calls pinned at tests/skills/test_closeout_protocol.py:2548 and :2607.
- Required `--pr` on entry breaks `:2905` and `:3134` (expect `merge_differs` without `--pr`) and `:2901`.
- A gate before `:1194` flips the `:3013-3019` task test from `not_reached` to a lookup token.
- Existing fixtures lacking a non-empty `mergedAt` now stop at `not_merged`.

## Test plan
Same matrix as the other proposals; evidence and plugin parity included.

## Documented constraints to honor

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
