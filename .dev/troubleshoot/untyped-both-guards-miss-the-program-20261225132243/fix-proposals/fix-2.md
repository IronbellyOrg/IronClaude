# Fix 2: one pattern-name variable in the launch guard, and a "nothing pending" clause in the worktree guard

## Problem statement

Two shell guards that run before every tool call in a governed Claude Code session recognise the Orca program only by the base name `orca`. The program is also installed as `orca-ide`, and calls under that name pass both guards.

- Launch guard `src/superclaude/hooks/scripts/launch-level-guard.sh:600`: the case label `orca)` is the only place that classifies an Orca word.
- Same file `:645`: the pattern for a send or ask on the raw command demands `orca` as the program word.
- Worktree guard `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:145`: `if (b == "orca" || b ~ /^\$/) { isorca[o] = 1; nargs[o] = 0; a1[o] = ""; a2[o] = ""; hasagent[o] = 0; hashelp[o] = 0 }`.

Owner's limit: the fix may not make any command allowed that either guard refuses today. `orca-ide orchestration send --body "orca orchestration send"` is refused today and must stay refused. A plain `orca-ide orchestration send` or `ask` is allowed today and should stay allowed.

## Proposed change

Launch guard:
- `:584`: append `LL_PN=orca-ide` to the line that sets `LL_SA=0` (`LL_PN` is unused in the script today).
- `:600`: label becomes `orca | orca-ide)`.
- `:628`: `'orchestration send' | 'orchestration ask') LL_SA=1; [ "$b" = orca ] && LL_PN=orca ;;`
- `:645`: the literal `orca` in the pattern becomes `${LL_PN}`. No new bracket, so the group read at `:650` is unchanged. `:643` is unchanged.

Worktree guard:
- `:145`: the condition becomes `b == "orca" || b ~ /^\$/ || (b == "orca-ide" && !isorca[o])`; body unchanged. The printed word (`:102`), the test at `:349` and the refusal text stay as they are.

Version line `:10`: 6 becomes 7, with the claim-time check (`src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1022`), both plugin copies, the tests that pin the version, and the documents that state it.

Why nothing refused becomes allowed:
- Launch guard: classes are only appended (one assignment at `:514`). Today's raw check runs exactly when a word `orca` reaches `:628`; in those cases `LL_PN` is `orca`, the pattern is today's text, and `ESCAPE` is added in the same cases. In every other case today's script adds nothing, so the new check can only add a refusal.
- Worktree guard: when a collection is already pending (`isorca[o]` is 1) the new clause is false and the script does what it does today. When none is pending, today's script cannot refuse on that command until a later `orca` or `$` word, whose reset is unchanged.

## Evidence

- Captured exit codes of the real scripts (tier1-observation.md Runs 1 and 2).
- Run 3: both edits applied to scratch copies and compared with the unchanged scripts over 350 command and level combinations built from the tests' own lists in four name forms: 92 changed, all from allowed to refused, 0 from refused to allowed. The three quoted-message rows and Run 2 rows 1, 3, 5, 6 stay refused; the plain `orca-ide` send and the create with `--agent` stay allowed.
- Independent confirmations by reading: tier2-security-engineer-hypothesis.md, tier2-root-cause-analyst-hypothesis.md, tier2-quality-engineer-hypothesis.md.

## Risks

- Any command holding the word `orca-ide`, or a path ending in it, with a non-allowed verb becomes refused in a governed session (`which orca-ide`, a message body naming a forbidden `orca-ide` call). The word `orca` is treated this way today.
- `orca-ide` stays stricter than `orca` in two corner cases: a quoted body holding `orca orchestration send|ask`, and a second `orca-ide` after an empty `()`.
- Installed guards at version 6 block governed launches until `superclaude install --force` is run on each machine.
- Run 3's corpus is finite and covered two of the four session levels.

## Test plan

- Fail first, exit code 2: `orca-ide` forms of every refused call in both guards (bare, path, wrapped), the send with `--to`, the version pins at 7 and a stale-6 claim-check case.
- Pass before and after, refused: the three quoted-message rows; `orca worktree create() orca-ide status` and its `--agent` and `--help` endings.
- Pass before and after, allowed: plain `orca-ide` send and ask, both `--body "use orca-ide orchestration send"` rows, `orca-ide status`, create with `--agent`, lookalikes such as `orca-idex`.
- Name-swapped re-run of the existing refuse lists: refused wherever the `orca` row is refused.
- Unchanged: the one sed and four tr count test, the timing tests (one added row with many `orca-ide` words), the plugin-copy equality tests, the refusal text test.

## Documented constraints to honor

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

### Re-frame signals

- The documents side with the report: the technical reference records the `orca-ide` gap as a defect, not as intended behaviour, so a code change is the right remedy.
- No document states what a quoted message may hold; the refusal of the quoted-message send is an accident of the name test, but the owner's order makes it a rule to keep.
- A version change touches more places than the scripts: three documents state version 6 and one design note already lags at 5.
