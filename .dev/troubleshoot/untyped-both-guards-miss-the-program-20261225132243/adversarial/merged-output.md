<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant 2 (fix-2.md) -->
<!-- Merge date: 2026-12-25T13:58:00Z -->

# Chosen fix: one pattern-name variable in the launch guard, and a nothing-pending clause in the worktree guard

<!-- Source: Base (original) -->
## Problem statement

Two shell guards that run before every tool call in a governed Claude Code session recognise the Orca program only by the base name `orca`. The program is also installed as `orca-ide`, and calls under that name pass both guards.

- Launch guard `src/superclaude/hooks/scripts/launch-level-guard.sh:600`: the case label `orca)` is the only place that classifies an Orca word.
- Same file `:645`: the pattern for a send or ask on the raw command demands `orca` as the program word.
- Worktree guard `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:145`: `if (b == "orca" || b ~ /^\$/) { isorca[o] = 1; nargs[o] = 0; a1[o] = ""; a2[o] = ""; hasagent[o] = 0; hashelp[o] = 0 }`.

Owner's limit: the fix may not make any command allowed that either guard refuses today. `orca-ide orchestration send --body "orca orchestration send"` is refused today and must stay refused. A plain `orca-ide orchestration send` or `ask` is allowed today and should stay allowed.

<!-- Source: Base (original) -->
## Proposed change

Launch guard:
<!-- Source: Base (original, modified), clause on the taken name added from Variant 1, section "Evidence", third bullet, merged per Change #5 -->
- `:584`: append `LL_PN=orca-ide` to the line that sets `LL_SA=0` (`LL_PN` is unused in the script today; do not use `LL_SI`, which the script already uses as a word index (set at line 814, read at lines 329, 844 and 849)).
<!-- Source: Base (original) -->
- `:600`: label becomes `orca | orca-ide)`.
- `:628`: `'orchestration send' | 'orchestration ask') LL_SA=1; [ "$b" = orca ] && LL_PN=orca ;;`
- `:645`: the literal `orca` in the pattern becomes `${LL_PN}`. No new bracket, so the group read at `:650` is unchanged. `:643` is unchanged.

Worktree guard:
- `:145`: the condition becomes `b == "orca" || b ~ /^\$/ || (b == "orca-ide" && !isorca[o])`; body unchanged. The printed word (`:102`), the test at `:349` and the refusal text stay as they are.

Version line `:10`: 6 becomes 7, with the claim-time check (`src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1022`), both plugin copies, the tests that pin the version, and the documents that state it.

Why nothing refused becomes allowed:
<!-- Source: Base (original, modified), launch guard argument rewritten as three cases per Change #1 (Variant 3 advocate, debate point N-3) -->
- Launch guard: classes are only appended (one assignment at `:514`). The check on the raw command falls into one of three cases:
  1. A send or ask under `orca` was seen. `LL_PN` is `orca`, the pattern at line 645 is today's text, and the check adds `ESCAPE` in the same cases as today.
  2. A send or ask was seen only under `orca-ide`. Today's script does not run the check at all, so the new check can only add a refusal.
  3. No send or ask was seen. Line 643 is unchanged and the check does not run, as today.
<!-- Source: Base (original) -->
- Worktree guard: when a collection is already pending (`isorca[o]` is 1) the new clause is false and the script does what it does today. When none is pending, today's script cannot refuse on that command until a later `orca` or `$` word, whose reset is unchanged.

<!-- Source: Base (original) -->
## Evidence

- Captured exit codes of the real scripts (tier1-observation.md Runs 1 and 2).
- Run 3: both edits applied to scratch copies and compared with the unchanged scripts over 350 command and level combinations built from the tests' own lists in four name forms: 92 changed, all from allowed to refused, 0 from refused to allowed. The three quoted-message rows and Run 2 rows 1, 3, 5, 6 stay refused; the plain `orca-ide` send and the create with `--agent` stay allowed.
<!-- Source: Run 4 (probe4.out; tier1-observation.md, section "Run 4"), added per Change #4 (Variant 1 advocate weakness 2; Variant 2 advocate concession 2) -->
- Run 4 (same method as Run 3; output in probe4.out): the launch guard at the level word `full`, 115 compared, 28 changed, 0 from refused to allowed; the launch guard in a session with no launch record, 115 compared, 0 changed. In total 238 compared, 29 changed, 0 from refused to allowed. With Run 3, the launch guard comparison now covers the three level words the tests know (`worktree`, `full`, `full-submit`) and a session without a record.
<!-- Source: Base (original) -->
- Independent confirmations by reading: tier2-security-engineer-hypothesis.md, tier2-root-cause-analyst-hypothesis.md, tier2-quality-engineer-hypothesis.md.

<!-- Source: Base (original) -->
## Risks

- Any command holding the word `orca-ide`, or a path ending in it, with a non-allowed verb becomes refused in a governed session (`which orca-ide`, a message body naming a forbidden `orca-ide` call). The word `orca` is treated this way today.
- `orca-ide` stays stricter than `orca` in two corner cases: a quoted body holding `orca orchestration send|ask`, and a second `orca-ide` after an empty `()`.
- Installed guards at version 6 block governed launches until `superclaude install --force` is run on each machine.
<!-- Source: Base (original, modified), bullet replaced per Change #4 -->
- The corpus of Runs 3 and 4 is finite: it is the tests' own lists in four name forms plus hand-written rows. It is a measurement, not a proof.
<!-- Source: Variant 1 and Variant 2 advocates (debate points N-1 and N-2) with Run 4 figures, added per Change #2 -->
- Four rows with an empty `()` between two calls stay allowed, and the fix does not change them (Run 4, exit code 0 before and after): `orca-ide worktree create() orca status`, `orca status() orca-ide worktree create --name x`, `orca status () orca-ide worktree create --name x`, and `orca-ide status() orca-ide worktree create --name x`. They are allowed today, so the owner's limit holds. bash rejects each shape as a syntax error (`bash -n`, bash 5.2.37), so bash cannot run them; other shells were not checked. Closing them is left for a follow-up, because the same hole exists today for two calls under `orca`.
<!-- Source: All three advocates (shared assumption A-001) with Run 4 figures, added per Change #3 -->
- Only the name `orca-ide` is added. Other spellings (upper case, a file extension, a renamed copy, a name built from a variable or passed through `bash -c`, `eval` or `xargs`) stay unseen by both guards, as they are today for `orca`. Run 4 shows `ORCA-IDE worktree create --name x` and `orca-idex worktree create --name x` allowed before and after.

<!-- Source: Base (original) -->
## Test plan

- Fail first, exit code 2: `orca-ide` forms of every refused call in both guards (bare, path, wrapped), the send with `--to`, the version pins at 7 and a stale-6 claim-check case.
- Pass before and after, refused: the three quoted-message rows; `orca worktree create() orca-ide status` and its `--agent` and `--help` endings.
- Pass before and after, allowed: plain `orca-ide` send and ask, both `--body "use orca-ide orchestration send"` rows, `orca-ide status`, create with `--agent`, lookalikes such as `orca-idex`.
- Name-swapped re-run of the existing refuse lists: refused wherever the `orca` row is refused.
- Unchanged: the one sed and four tr count test, the timing tests (one added row with many `orca-ide` words), the plugin-copy equality tests, the refusal text test.
<!-- Source: Variant 1 and Variant 2 advocates (debate points N-1 and N-2), added per Change #2 -->
- Not pinned: the four rows with an empty `()` that stay allowed (listed under Risks) are NOT pinned as allowed, because a test that asserts a known gap would block closing it later. The neighbouring row `orca worktree create() orca-ide status` is pinned as refused.

<!-- Source: Base (original) -->
## Documented constraints to honor

<!-- Source: Base (original) -->
### Restrictions / decisions that constrain the fix

- `src/superclaude/hooks/scripts/launch-level-guard.sh:648` (send/ask check) — "# shortcut: 8192 bytes and 64 arguments at most, so the check ends inside the hook's 5 s limit; raise only with a timing test."
- `src/superclaude/hooks/scripts/launch-level-guard.sh:535` (Bash/Monitor branch) — "# substitution runs over the text (fact T5); one sed and four tr." (pinned by `tests/hooks/test_launch_level_guard.py:2192`)
- `src/superclaude/hooks/scripts/launch-level-guard.sh:641` (send/ask check) — "# a segment), so the raw command must be one orca send|ask call of plain words and quoted"
- `src/superclaude/hooks/scripts/launch-level-guard.sh:540` (normalise block) — "# >>> normalise (NM1a to NM7; the tests run this block on its own)"
- `src/superclaude/hooks/scripts/launch-level-guard.sh:10` (version stamp) — "# launch-level-guard-version: 6" (pinned at `tests/hooks/test_launch_level_guard.py:4930`, `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1022`, `tests/skills/test_issue_orca_worktree.py:2496`)
- `tests/hooks/test_launch_level_guard.py:4929` (plugin copy) — "assert mirror.read_text() == HOOK.read_text()"
- `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:11` (worktree guard contract) — "#   allow -> exit 0; block -> one message on stderr + exit 2; never exit 1."
- `tests/hooks/test_require_orca_worktree_agent.py:133` (refusal text) — "assert result.stderr.decode() == BLOCK_MESSAGE"
- `tests/hooks/test_launch_level_guard_worker.py:105` (time limit) — "assert time.monotonic() - started < 3"
- Owner's order for this issue (relayed in the brief, 2026-12-25): the fix may not make any command allowed that either guard refuses today.

<!-- Source: Base (original) -->
### Re-frame signals

- The documents side with the report: the technical reference records the `orca-ide` gap as a defect, not as intended behaviour, so a code change is the right remedy.
- No document states what a quoted message may hold; the refusal of the quoted-message send is an accident of the name test, but the owner's order makes it a rule to keep.
- A version change touches more places than the scripts: three documents state version 6 and one design note already lags at 5.
