<!-- Merged proposal. Base: Variant 3 (variant-3-original.md). Plan: refactor-plan.md, Changes #1 to #10. Incorporated: Variant 1 (Changes #1, #3), Variant 2 (Changes #2, #4), plus advocate concessions on the base (Changes #5 to #10). -->

# Fix proposal: refuse every closeout PR step unless the PR merged (gates placed to keep every pinned test order; entry `--pr` optional at parse)

<!-- Source: Base (original) -->
## Problem statement
`settle.sh` (src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh) tests no merge state in issue, audit, evidence, entry or task (load_pr :759-769 tests only for an object; evidence :956 never refuses; entry :1084-1137 has no PR argument; task :1158-1253 never reads PR state). An open or closed-unmerged PR therefore reaches the printers and the writes.

## Proposed change

<!-- Source: Variant 1, Section "Proposed change", Change #3 -->
### The closed token, the predicate and the fixed sentence
- New closed `why` token: `not_merged`.
- One merge predicate in every step: the PR answer's `mergedAt` field is non-empty, written in jq as `(.mergedAt // "") != ""`. An empty or missing `mergedAt` means the PR is not merged.
- Fixed sentence shown for the token: "The pull request has not merged, so nothing was checked and nothing was changed. Run closeout again after it merges."
- Rows to add in `refs/settle.md` (the closed sets that `check` reads at run time): one row each in the tables at :25, :28, :32 and :36, plus a new `| any | not_merged | ... |` row after :61.
- A refusal prints `escalated why=not_merged` through the step's own printer, exits 1, and writes nothing.

<!-- Source: Base (original), with Change #1 and Change #2 merged in -->
### Four placements chosen so that the pinned tests keep passing
1. issue and audit: gate inside `load_pr` (one jq test on the existing `PRJ`, the literal `issue_out escalated why=not_merged` visible to the source scan at tests/skills/test_closeout_protocol.py:4097-4109). Keep the `cmd_audit` body free of the substrings `gh `, `orca`, `git ` and of a second `PRJ=$(gh pr view ...` line (`:4129-4136`).
   - <!-- Source: Variant 1, Section "Proposed change", Change #1 --> Set `ISSUE_N=$OPT_ISSUE` before the refusal. `issue_out` appends `n=` only when `ISSUE_N` is non-empty (settle.sh:223); without the assignment the refusal line would omit the issue number.
   - <!-- Source: Variant 2, Section "Proposed change", Change #2 --> A failed or unreadable PR read keeps the lookup token `issue_lookup_failed` (issue and audit); it is not turned into `not_merged`.
2. evidence: gate on the `tpr` already read at settle.sh:956-958, after its `jq -e` object check and before the timeline read; `rm -rf "$EV_DIR"` as `ev_fail` does, print `EVIDENCE escalated why=not_merged`, exit 1. No new read and no reorder, so `calls[:5] == EXPECTED_EVIDENCE_CALLS` (`:2607`) is unchanged (the issue read at :953 still runs first and is read-only).
   - <!-- Source: Variant 2, Section "Proposed change", Change #2 --> A failed or unreadable `tpr` read keeps the existing `EVIDENCE fail why=gh_failed` printed through `ev_fail`.
3. task: gate after `resolve_repo` and after the `not_reached` branch (:1194-1197), before `make_work` and the orca checks. `:3013-3019` (task with no PR in the world expects `not_reached` and zero orca calls) keeps passing; `--dispatch` skips `not_reached` and reaches the gate.
   - <!-- Source: Variant 2, Section "Proposed change", Change #2 --> The gate reads the PR with one `gh pr view --json mergedAt` call; a failed read gives `task_lookup_failed`.
4. entry: accept `--pr N` as an optional flag at parse time; require it with `setfail usage` only after the `--match differs` check (:1103), so `:2905` and `:3134` (`entry ... --match differs` with no `--pr`, expecting `merge_differs`, exit 1) keep passing; the gate runs before the `--issue-open` early return (:1107-1110). `:2901` (entry `--issue-open` with no `--pr`, expecting exit 0) must be updated.
   - <!-- Source: Variant 2, Section "Proposed change", Change #2 --> The entry gate also calls `resolve_repo` and reads the PR with `gh pr view --json mergedAt`; a failed read gives `entry_command_failed`.

<!-- Source: Variant 2, Section "Proposed change", Change #4 -->
### Files that change besides `settle.sh`
- `refs/settle.md`: the rows listed above.
- `refs/result.md:27` and `templates/result.md:12`: add the new token.
- `SKILL.md` :63-67 and :89: the `--match` precedence text and the step list.
- `docs/designs/sc-closeout.md` :180, :187, :235, :285, :359 and :412: each place that lists the closed tokens or the gate order.
- `AUDIT_WHY_TOKENS` (`tests/skills/test_closeout_protocol.py:4026-4034`): add `not_merged`.
- Plugin twin: copy the whole closeout skill directory from src into `plugins/superclaude/skills/sc-closeout-protocol/`. No Makefile target writes `plugins/` (`sync-dev` writes only `.claude/`, `build-plugin` writes dist/plugins/superclaude), and five files already differ, so a per-file copy would leave drift.

<!-- Source: Base (original), Change #9 -->
The full test matrix is in the Test plan section below; it does not depend on any other document.

<!-- Source: Base (original) -->
## Evidence
- tests/skills/test_closeout_protocol.py:2548, :2607, :2905, :3013-3019, :3134, :4106-4109, :4129-4136 (read by the quality-engineer and two calibrators).
- Fake gh: `add_pr(state="OPEN"|"CLOSED")` stores `mergedAt` null (:665-684).
- `issue_out` appends `n=` only when `ISSUE_N` is non-empty (settle.sh:223).
- tests/skills/test_closeout_protocol.py:4097-4109 reads only `cmd_audit`, `load_pr`, `find_issue`, `read_issue` for `issue_out` tokens, so a guard inside `load_pr` is seen by the scan.

<!-- Source: Base (original), Change #5, Change #6 -->
## Risks
Each risk has a mitigation.

<!-- Source: Base (original), Change #6 -->
1. A merged PR whose answer has an empty `mergedAt` is refused.
   - Mitigation: during validation run one live read-only check, `gh pr view <a merged PR> --json mergedAt`, on the origin repo and confirm `mergedAt` is non-empty (assumption A-001; pending permission to run it).
<!-- Source: Base (original), Change #6 -->
2. Entry and task become dependent on gh, because each now reads the PR.
   - Mitigation: keep the `--match differs` path network-free (the differs check runs before any read), and document the contract change (assumption A-002).
<!-- Source: Base (original), Change #6 -->
3. Evidence still reads the issue (settle.sh:953) before it refuses.
   - Mitigation: that read is read-only, so nothing is written; accepted.
<!-- Source: Base (original), Change #5, Change #6 -->
4. Fixture churn: entry callers and tests that omit `--pr` need updating or a PR in their fixture world (at least ten entry calls and about twenty task calls; the exact count is to be done when implemented). Entry calls with no `--pr` that need an update include tests/skills/test_closeout_protocol.py `:2886`, `:2894`, `:2901`, `:3099`, `:3118`, `:3173`, `:3628` and `:3784`. `:2894` expects `surface_absent`, exit 1; after the change it becomes a usage failure, exit 2.
   - Mitigation: add a PR to each fixture world, or pass `--pr`; the `--match differs` tests at `:2905` and `:3134` need no change because the differs check runs first.

<!-- Source: Base (original), Change #9 -->
## Test plan
Run each case below in the fake-gh fixture world (tests/skills/test_closeout_protocol.py) with an OPEN and then a CLOSED target PR:
- The five steps (issue, audit, evidence, entry, task), plus `task --dispatch` and `entry --issue-open`: each asserts `escalated why=not_merged`, exit 1, only the PR read among the gh calls, no orca call, no report-entry call, no marker note and no evidence directory left behind.
- Unreadable-PR cases keep each lookup token: `issue_lookup_failed` (issue, audit), `EVIDENCE fail why=gh_failed` (evidence), `entry_command_failed` (entry), `task_lookup_failed` (task).
- `--match differs` on an open PR still prints `merge_differs`, with zero gh calls.
- `entry` without `--pr` (and without `--match differs`) exits 2.
- `check` accepts `why=not_merged` (it is in the closed sets of `refs/settle.md` and in `AUDIT_WHY_TOKENS`).
- Merged-path tests are unchanged, including the pinned call order at `:2548` and `:2607`, and `:3013-3019`.
- Plugin parity: `tests/commands/test_closeout_command.py:135` passes (the plugin mirror is a byte copy of src).

<!-- Source: Base (original), Change #7 -->
## Out of scope
- `branch-landed.sh` is unchanged.
- No change to the watcher, the coordinator or the Orca implementations.
- `check` stays an offline validator with no PR argument.
- No gating on the PR `state` field; the single predicate is `mergedAt`. Adding `state == MERGED` is an optional later hardening, not part of this fix (two conditions would double the fixture surface).

<!-- Source: Base (original), Change #8 -->
## Terms
- `PRJ`: the JSON of the PR read in `load_pr`.
- `tpr`: the PR read in `cmd_evidence` at settle.sh:956.
- `ev_fail`: evidence's failure exit; it removes the evidence directory and prints `EVIDENCE fail why=...`.
- `not_reached`: task's early exit when neither `--dispatch` nor `--issue-done` is given.

<!-- Source: Base (original), Change #10 -->
## Assumptions
- A-001: the predicate `(.mergedAt // "") != ""` matches what real gh returns for a merged PR. One live read-only check is pending (see Risks, item 1).
- A-002: entry and task gain a gh read; `entry --issue-open` no longer succeeds on an unmerged PR.
- A-003: a required `entry --pr` is absorbable, because the `--match differs` check runs first and keeps its no-`--pr` behavior.

<!-- Source: Base (original) (the dashes between a citation and its quote are written as hyphens, to keep the no-dash rule) -->
## Documented constraints to honor

### Restrictions / decisions that constrain the fix

- `src/superclaude/skills/sc-closeout-protocol/SKILL.md:62` (wave 1 truth check) - "Only `MERGED` goes on. ... nothing is written"
- `src/superclaude/skills/sc-closeout-protocol/SKILL.md:63` (--match precedence) - "With `differs` each step prints `escalated why=merge_differs` and writes nothing, so the rule lives in the script."
- `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:36` (write set) - "# Writes  : gh issue comment and gh issue close for the issue, and the Orca task update."
- `src/superclaude/skills/sc-closeout-protocol/refs/settle.md:3` (closed why tokens) - "`scripts/settle.sh check` reads the escalation table below at run time, so keep the table format exact."
- `docs/designs/sc-closeout.md:59` (decision D3) - "The skill writes only after a verdict of `MERGED`."
- `tests/skills/test_closeout_protocol.py:3736` (source scan) - NEVER_IN_A_SCRIPT forbids worker-*, gh pr merge, git push/commit/add, gh issue reopen/edit, gh api -X in settle.sh and branch-landed.sh
- `tests/commands/test_closeout_command.py:135` (plugin parity) - the plugin mirror of the whole closeout skill must be a byte copy of src

### Re-frame signals

- The documented contract is that nothing is written unless the PR is MERGED, and that the "rule lives in the script" for match=differs; the symptom is a deviation from D3 at the script level, not documented behaviour. A code change is consistent with the docs.
- Fix must keep new reason tokens inside the closed sets that `check` reads from refs/settle.md, and must be mirrored byte-for-byte into plugins/superclaude/skills/sc-closeout-protocol/ (this checkout already differs, per the analysis).

