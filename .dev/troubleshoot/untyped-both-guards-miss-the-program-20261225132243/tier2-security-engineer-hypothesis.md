# Hypothesis: the Tier 1 edit to the worktree guard wipes a pending refusal; the name must be added without a reset while a create is still being collected

**Agent**: security-engineer
**Tier**: 2
**Timestamp**: 2026-12-25T13:35:02Z
**Cause class**: Security (a guard is bypassed by a program name it does not list)
**Claim class**: `static_defect`
**Evidence class**: `source_static`
**Verdict direction**: `AFFIRM`
**Consistency with docs**: aligned
runs-in=src/superclaude/hooks/scripts/launch-level-guard.sh:600 and :645, src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:145 @ local bash subprocess on this workspace host

## Claim

Both guards miss `orca-ide` because three literal tests know only `orca` (producer rows P1, P2, P3). The Tier 1 launch-guard fix is refusal-preserving, but its worktree-guard edit (`|| b == "orca-ide"` at line 145) is not. That branch also clears the collected arguments, and an empty `()` asks for a new command word without deciding the pending command. So `orca worktree create --name x () orca-ide status` is refused today and allowed after Tier 1.

## Evidence

All lines are in `/home/coder/workspaces/worktrees/IronClaude/issue-1853/src/superclaude/hooks/scripts/`.

- `require-orca-worktree-agent.sh:234`: on `(` followed by `)`, `need[o] = !noc[o]; wrap[o] = ""; parg[o] = 0; return`. There is no `fin(o)`, so `isorca`, `a1`, `a2` survive.
- `:143-145`: the next word sets `need[o] = 0; cmd[o] = b`. Only `orca` or a `$` word runs the reset `nargs[o] = 0; a1[o] = ""; a2[o] = ""; hasagent[o] = 0; hashelp[o] = 0`.
- Trace today:
  1. `orca` sets the flag.
  2. `worktree` and `create` fill a1 and a2 (`:97`).
  3. `()` sets need to 1.
  4. `orca-ide` is not `orca`, so nothing is reset.
  5. `status` is tracked as the fourth argument (`:117`).
  6. At the end, `fin` (`:102`) prints `orca`: refused.
- Trace after Tier 1: step 4 resets, a1 becomes `status`, and `fin` prints nothing: allowed. Using `--agent` or `--help` as the trailing word does the same.
- `:240` (a case pattern `)`) also sets need without `fin`, but words are ignored while `cs == 3` (`:116`) and `;;` runs `sep`, so I found no flip there.
- `launch-level-guard.sh:514`: `LL_CLASSES=' '` once, then only `+=`. `:643` runs the raw check only when `LL_SA=1`. Keeping today's pattern whenever a word `orca` set that flag leaves every current `ESCAPE` in place. I found no flip in this guard.
- `:552`: the kept set `'A-Za-z0-9._/=:@+~$;-'` ends in a literal `-`, so `orca-ide` stays one word. `:592` `b=${w##*/}` and awk `base()` (`:86`) both give `orca-ide` for a path form.
- `launch-level-guard.sh:814` and `:329`: `LL_SI` is already the git subcommand index, so the new flag needs another name. A grep for `LL_OI` and `LL_PN` in that file found neither.

## Proposed Fix

Recognise `orca-ide` at the three producers. In the worktree guard, start a new collection for it only when none is pending.

- `require-orca-worktree-agent.sh:145`: condition becomes `if (b == "orca" || b ~ /^\$/ || (b == "orca-ide" && !isorca[o])) {` with the body unchanged.
- `launch-level-guard.sh:584`: add `LL_OI=0`.
- `:600`: label becomes `orca | orca-ide)`.
- `:628`: `if [ "$b" = orca ]; then LL_SA=1; else LL_OI=1; fi`.
- `:643`: `if [ "$LL_SA" = 1 ] || [ "$LL_OI" = 1 ]; then`. Inside: `LL_PN=orca; [ "$LL_SA" = 1 ] || LL_PN=orca-ide`.
- `:645`: the literal `orca` becomes `${LL_PN}`, with no new bracket.
- Version stamp, plugin copies, tests and docs: as listed in the Tier 1 card.

Proof for line 145. `isorca[o]` is read only at `:117` (track, which never affects parsing) and `:100` (fin).

- If it is 1 when `orca-ide` arrives, the new clause is false and the run is identical to today.
- If it is 0, today that command cannot refuse until a later `orca` or `$` word resets it. That reset is unchanged and gives the same state in both versions. Until then the new version can only print earlier, which is also a refusal.
- Depths are separate array slots.

Tests:
- Must stay refused in both versions (worktree guard): `orca worktree create --name x () orca-ide status`, the same ending in `() orca-ide --agent`, and `() orca-ide --help`.
- Must stay refused (launch guard): `orca-ide orchestration send --body "orca orchestration send"` and the two sibling rows in tier1-observation.md.
- Fail first: `orca-ide worktree create --name x` and its path form give rc 2; `orca-ide agent launch` gives rc 2.
- Stay allowed: `orca-ide worktree create --name x --agent claude --prompt t`, and a plain `orca-ide orchestration send --from term_1 --type heartbeat --subject alive`.
- Old script against new script over every existing refuse list plus the rows above: no row may go from 2 to 0.

## Confidence

Self-reported confidence: 0.65 (self-capped: the flip is a claim about what the scripts do when run, read from source only).

- Evidence grounding: 1.0. Every step cites a line I read.
- Runtime check: 0.5. Nothing was run; the flip command is not in the captured rows.
- Symptom coverage: 1.0. Covers both gaps and the owner's limit.
- Reproducibility fit: 1.0. Depends only on the command text.
- Fix directness: 0.5. One-clause edit at the producer line, not run.
- Domain coherence: 1.0. Shell word matching only.

## Risks

- New refusals in the launch guard for any word or path ending in `orca-ide`: `which orca-ide`, `ls /opt/orca-ide`, or a message body ending `orca-ide --json`. The name `orca` behaves this way today.
- `orca-ide worktree create () orca-ide status` is refused under my edit and allowed under the `orca` spelling. This is stricter only.
- Installed guards at the old version block governed launches until reinstalled (from the Tier 1 card, not re-read).

## If I'm wrong, it's probably because...

`mawk` or `gawk` evaluates the look-ahead at `:140` or the match at `:234` differently from my reading, so the `()` path does not keep the pending state.

## Falsification standard

Wrong if the HEAD script gives rc 0 on `orca worktree create --name x () orca-ide status`, or if the script with my line-145 edit gives rc 0 on any command the HEAD script refuses.

## Evidence classification

- **Claim class**: `static_defect` for the three literals; the flip trace is behaviour derived from source.
- **Evidence class**: `source_static`. Lines read, nothing executed by me.
- **Runtime check performed?**: no. This worker runs nothing; the parent's captured rows cover the cause but not the flip command.
- **If REFUTE verdict, coverage statement**: Not applicable, the verdict is AFFIRM.

## Alternatives considered

- Tier 1's plain `|| b == "orca-ide"`: rejected, it flips the command above.
- Adding `fin(o)` at `:234`: rejected, it changes behaviour for `orca` too and is outside this issue.

Remaining `orca-ide` bypasses, all with the same hole under `orca` today (out of scope):
- Upper case `ORCA-IDE`.
- A suffix such as `orca-ide.sh`.
- A variable in the launch guard (the worktree guard catches a `$` word).
- A word built from pieces, such as `orca-$(echo ide)`.
- A glob such as `orca-id?`.
- `bash -c`, `eval` or `xargs` in the worktree guard (listed ceilings at `:40-42`).
- A copy or link under another name.

Path, `env`, `command`, `exec` and split-quote forms (`orca-"ide"`, `orca\-ide`) are caught by both guards after the fix.

## Grounding gaps

- I ran nothing. The flip trace and the proof are from reading; the parent should run the three must-stay-refused rows on HEAD first.
- Bash rejects `words () word` as a syntax error, so the flip command likely never runs Orca. It still breaks the owner's stated limit as written.
- Launch guard lines 1-499 (apart from the grep hits) and `doc-context.md` and `producers.md` were not read; I used the producers table in the brief.
- No existing test covers `()` followed by a second Orca word (a grep of `tests/hooks/test_require_orca_worktree_agent.py` found none).

Skipped: other program names, and adding `fin` at the `()` path. Risk to know: the flip command is unproven until the parent runs it.

<!-- Parent note (not part of the returned card): the parent ran the flip premise on HEAD before this card arrived; see tier1-observation.md "Run 2": `orca worktree create --name x() orca-ide status` rc=2 today. -->
