# Fix 3 (from the Tier 2 quality-engineer): gates placed to keep every pinned test order; entry `--pr` optional at parse

## Problem statement
`settle.sh` (src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh) tests no merge state in issue, audit, evidence, entry or task (load_pr :759-769 tests only for an object; evidence :956 never refuses; entry :1084-1137 has no PR argument; task :1158-1253 never reads PR state).

## Proposed change
Same token `not_merged` and the same single merge predicate, with four placements chosen so that the existing tests that pin call order, token sets and exit codes keep passing:
1. issue and audit: gate inside `load_pr` (one jq test on the existing PRJ, the literal `issue_out escalated why=not_merged` visible to the source scan at tests/skills/test_closeout_protocol.py:4097-4109); keep the `cmd_audit` body free of the substrings `gh `, `orca`, `git ` and of a second `PRJ=$(gh pr view ...` line (`:4129-4136`).
2. evidence: gate on the `tpr` already read at settle.sh:956-958, after its `jq -e` object check and before the timeline read; `rm -rf "$EV_DIR"` as `ev_fail` does, print `EVIDENCE escalated why=not_merged`, exit 1. No new read and no reorder, so `calls[:5] == EXPECTED_EVIDENCE_CALLS` (`:2607`) is unchanged (the issue read at :953 still runs first and is read-only).
3. task: gate after `resolve_repo` and after the `not_reached` branch (:1194-1197), before `make_work` and the orca checks. `:3013-3019` (task with no PR in the world expects `not_reached` and zero orca calls) keeps passing; `--dispatch` skips `not_reached` and reaches the gate.
4. entry: accept `--pr N` as an optional flag at parse time; require it with `setfail usage` only after the `--match differs` check (:1103), so `:2905` and `:3134` (`entry ... --match differs` with no `--pr`, expecting `merge_differs`, exit 1) keep passing; the gate runs before the `--issue-open` early return (:1107-1110). `:2901` (entry `--issue-open` with no `--pr`, expecting exit 0) must be updated.
Token and sentence in the same files as the other proposals; plugin twin copied from src.

## Evidence
- tests/skills/test_closeout_protocol.py:2548, :2607, :2905, :3013-3019, :3134, :4106-4109, :4129-4136 (read by the quality-engineer and two calibrators).
- Fake gh: `add_pr(state="OPEN"|"CLOSED")` stores `mergedAt` null (:665-684).

## Risks
- Entry callers and tests that omit `--pr` need updating or a PR in their fixture world (about ten entry calls and twenty task calls).
- A merged PR whose answer has an empty `mergedAt` is refused.

## Test plan
Matrix of the five steps (plus task `--dispatch` and entry `--issue-open`) times OPEN and CLOSED, unreadable-PR cases keeping each lookup token, `--match differs` on an open PR still `merge_differs` with zero gh calls, `entry` without `--pr` exiting 2, merged happy path unchanged, `check` accepting `not_merged`, plugin parity.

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
