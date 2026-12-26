# Fix 1: second flag in the launch guard, plain name test in the worktree guard (the Tier 1 proposal as written)

## Problem statement

Two shell guards that run before every tool call in a governed Claude Code session recognise the Orca program only by the base name `orca`. The program is also installed as `orca-ide`, and calls under that name pass both guards.

- Launch guard `src/superclaude/hooks/scripts/launch-level-guard.sh:600`: the case label `orca)` is the only place that classifies an Orca word.
- Same file `:645`: the pattern for a send or ask on the raw command demands `orca` as the program word.
- Worktree guard `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:145`: `if (b == "orca" || b ~ /^\$/) { isorca[o] = 1; nargs[o] = 0; a1[o] = ""; a2[o] = ""; hasagent[o] = 0; hashelp[o] = 0 }`.

Owner's limit: the fix may not make any command allowed that either guard refuses today. `orca-ide orchestration send --body "orca orchestration send"` is refused today and must stay refused. A plain `orca-ide orchestration send` or `ask` is allowed today and should stay allowed.

## Proposed change

- Launch guard `:584`: add a flag `LL_SI=0` beside `LL_SA=0`.
- `:600`: label becomes `orca | orca-ide)`.
- `:628`: `[ "$b" = orca ] && LL_SA=1 || LL_SI=1`.
- `:643`: run the raw check when either flag is set; inside, the program name in the pattern is `orca` when `LL_SA=1`, otherwise `orca-ide`.
- `:645`: the literal `orca` becomes a variable holding that name. No new bracket.
- Worktree guard `:145`: add `|| b == "orca-ide"` to the condition; body unchanged.
- Version line `:10`: 6 becomes 7, with the claim-time check, the plugin copies, tests and documents that state the version.

## Evidence

- Captured exit codes of the real scripts (tier1-observation.md Run 1): `orca-ide agent launch` allowed, `orca agent launch` refused; `orca-ide worktree create --name x` allowed, the `orca` form refused; the quoted-message send refused.
- Captured (Run 2): `orca worktree create() orca-ide status` is refused today, while the same text with a second `orca` is allowed. Line 145 resets the words collected so far.
- The name `LL_SI` is already used in the launch guard (`:814`, read at `:329`, `:844`, `:849`).

## Risks

- The worktree guard edit applies the line-145 reset to `orca-ide`, so `orca worktree create() orca-ide status` (and the forms ending in `--agent` or `--help`) would go from refused to allowed. That breaks the owner's limit.
- The flag name carries two meanings in one security script.
- Any command holding the word `orca-ide` with a non-allowed verb becomes refused in a governed session (new refusals only).

## Test plan

- Fail first: `orca-ide` forms of every refused call give exit code 2 in both guards.
- Stay refused: the three quoted-message rows.
- Stay allowed: plain `orca-ide` send and ask, `orca-ide status`, create with `--agent`.
- Old script against new over the existing lists: no row from refused to allowed.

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
