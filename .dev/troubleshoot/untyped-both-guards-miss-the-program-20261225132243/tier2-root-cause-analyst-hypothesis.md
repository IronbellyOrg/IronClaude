# Hypothesis: both guards match only the literal `orca`; one pattern-name variable (launch guard) and one guarded clause (worktree guard) add `orca-ide` without allowing anything refused today

**Agent**: root-cause-analyst
**Tier**: 2
**Timestamp**: 2026-12-25T13:35:02Z
**Cause class**: Security (guard bypassed by an unlisted program name)
**Claim class**: `static_defect`
**Evidence class**: `runtime_repro`
**Verdict direction**: `AFFIRM`
**Consistency with docs**: aligned
runs-in=launch-level-guard.sh:600,:645 and require-orca-worktree-agent.sh:145 @ local bash subprocess on this workspace host

## Claim

Three literal name tests (producer rows P1, P2, P3) know only `orca`, so `orca-ide` calls are never classified. The launch guard's raw-command pattern (P2) also demands `orca` as first word, which is the only reason the quoted-message command is refused today. In the worktree guard, line 145 also wipes collected words, so reusing that reset for `orca-ide` would turn two captured refusals into allows.

## Evidence

- Launch guard `:600` `orca)`; `:628` `LL_SA=1`; `:645` pattern holds literal `orca`; `:643` runs the check only when `LL_SA=1`; `:678` appends `ESCAPE`.
- Worktree guard `:145` sets `isorca[o] = 1` and resets `nargs, a1, a2, hasagent, hashelp`. `:234` (empty `()`) sets `need[o]` again without calling `fin`, so `:145` can run while `isorca[o]` is already 1.
- tier1-observation.md Run 1: `orca-ide agent launch` rc=0 against `orca agent launch` rc=2; the quoted-message `orca-ide` send rc=2.
- Run 2: `orca worktree create() orca-ide status` rc=2; same text with a second `orca` rc=0.

## Proposed Fix

Launch guard shapes compared:
- (A) two flags, name chosen by flag: provable, plain `orca-ide` send stays allowed, small. Chosen, in a one-variable form.
- (B) second independent check: provable, but newly refuses `orca ... --body "use orca-ide orchestration send"` (rc=0 today) and duplicates or re-indents about 35 lines.
- (C) label only: every `orca-ide` send or ask fails today's pattern, so plain sends become refused.
- (D) alternation: allows the quoted-message command, and `(-ide)?` adds a capture group before group 3.

Launch guard edits (new name `LL_PN`; grep shows it unused, `LL_SI` is taken at `:277-849`):
- `:10` version 6 becomes 7.
- `:584` append ` LL_PN=orca-ide`.
- `:600` `orca | orca-ide)`.
- `:628` `'orchestration send' | 'orchestration ask') LL_SA=1; [ "$b" = orca ] && LL_PN=orca ;;`
- `:645` literal `orca` becomes `${LL_PN}`. `:643` unchanged.

Why nothing refused becomes allowed: today's check runs exactly when a word `orca` reaches `:628`. In those cases `LL_PN=orca`, so `:645` expands to today's bytes and `ESCAPE` is added in the same cases. In every other case today adds nothing, and classes are only appended (`:514` is the one assignment). No new process, normalise block untouched, no new bracket, caps at `:649` and `:653` unchanged.

Worktree guard, one edit at `:145`: the condition becomes `b == "orca" || b ~ /^\$/ || (b == "orca-ide" && !isorca[o])`.

Proof it preserves refusals:
- The tokenizer never reads `isorca` or the collected words except at `:100-102` and `:117`, so old and new scripts walk the input identically.
- Today a non-orca command word arriving with `isorca[o]` at 1 skips `:145`, keeps the state, and later words go on being tracked at `:117`. The new clause is false there, so it does the same.
- When `isorca[o]` is 0 the other five values are dead in today's script: they are read only under `isorca` (`:100`, `:117`) and `:145` resets all of them whenever it sets `isorca`. Resetting them is invisible to today's behaviour. The reset is still needed, because `fin` leaves stale values.
- So new `isorca` is never lower than old, and wherever old is 1 the collected state is equal. Every `print "orca"` of today still happens.

Version stamp, every file that must change (root `/home/coder/workspaces/worktrees/IronClaude/issue-1853`):
- `/home/coder/workspaces/worktrees/IronClaude/issue-1853/src/superclaude/hooks/scripts/launch-level-guard.sh:10`
- `/home/coder/workspaces/worktrees/IronClaude/issue-1853/plugins/superclaude/hooks/scripts/launch-level-guard.sh:10` (byte-equal, pinned at test `:4929`)
- `/home/coder/workspaces/worktrees/IronClaude/issue-1853/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1022`
- `/home/coder/workspaces/worktrees/IronClaude/issue-1853/tests/hooks/test_launch_level_guard.py:267`, `:4927` (name `stamp_six`), `:4930`, `:4931` (add "6" to the old list)
- `/home/coder/workspaces/worktrees/IronClaude/issue-1853/tests/skills/test_issue_orca_worktree.py:1491`, `:2314`, `:2320`, `:2326`, `:2332`, `:2338`, `:2496`, plus a new stale-6 case
- `/home/coder/workspaces/worktrees/IronClaude/issue-1853/tests/ci_support/trials/S-04.txt:4373`, only if the test is renamed
- Docs outside the issue's allowed files: `/home/coder/workspaces/worktrees/IronClaude/issue-1853/docs/developer-guide/branch-protection.md:133`, `/home/coder/workspaces/worktrees/IronClaude/issue-1853/docs/developer-guide/release-pipeline.md:56`, `/home/coder/workspaces/worktrees/IronClaude/issue-1853/docs/user-guide/freshness-hooks.md:62` (Tier 1 missed this one), `/home/coder/workspaces/worktrees/IronClaude/issue-1853/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:230`
- Not in skills or templates: grep found no other hit. Dated records under `docs/testing/` stay.

Also changing: `/home/coder/workspaces/worktrees/IronClaude/issue-1853/src/superclaude/hooks/scripts/require-orca-worktree-agent.sh`, its copy under `plugins/superclaude/hooks/scripts/`, and `/home/coder/workspaces/worktrees/IronClaude/issue-1853/tests/hooks/test_require_orca_worktree_agent.py`.

Tests:
- Fail first, rc 2: `orca-ide agent launch`, `/usr/local/bin/orca-ide agent launch`, `orca-ide terminal send --text hi`, `orca-ide orchestration worker-start --spec x`, the `orca-ide` send with `--to dispatch:x`, `orca-ide worktree create --name x` and its path form, the stamp tests at 7, the stale-6 claim check.
- Pass before and after: the three quoted-message rows stay rc 2; all six Run 2 rows keep their codes; the plain `orca-ide` send, both `--body "use orca-ide orchestration send"` rows, `orca-ide status` and the create with `--agent` stay rc 0.
- Old script against new over the existing refuse lists: no row goes from 2 to 0.
- Unchanged: the sed and tr count test (`:2192`) and the 3 second timing test.

## Confidence

Self-reported confidence: 0.88

- Evidence grounding: 1.0, every cited line read.
- Runtime check: 1.0 for the cause (Runs 1 and 2); the fix is not run.
- Symptom coverage: 1.0, both gaps plus both flip hazards.
- Reproducibility fit: 1.0, depends only on command text.
- Fix directness: 0.5, the stamp spreads the change over many files.
- Domain coherence: 1.0.

## Risks

- New refusals in governed sessions: any command with the word `orca-ide` or a path ending in it (`which orca-ide`, `grep orca-ide f`, a commit message naming it), as for `orca` today. This issue's own worker is affected once the new guard is installed.
- `orca-ide worktree create() orca status` stays allowed: the old `orca` reset is deliberately untouched.
- Installed version-6 guards block governed launches until `superclaude install --force`.

## If I'm wrong, it's probably because...

A path I did not trace sets `need[o]` with `isorca[o]` at 1 in a way that makes the two scripts' tokenizer state differ.

## Falsification standard

Wrong if the patched scripts give rc 0 on any command where HEAD 81a417daa gives rc 2 (including Run 2 rows 1, 3, 5, 6 and the three quoted-message rows), or if `orca-ide agent launch` or `orca-ide worktree create --name x` still gives rc 0.

## Evidence classification

- **Claim class**: `static_defect`, three literals in source.
- **Evidence class**: `runtime_repro`, parent-captured probes of the real scripts.
- **Runtime check performed?**: yes for the cause (parent); no for the fix, this worker runs nothing.
- **If REFUTE verdict, coverage statement**: Not applicable, verdict is AFFIRM.

## Alternatives considered

- Tier 1's two-flag form: same behaviour, one more edited line, and its flag name clashes.
- Plain `|| b == "orca-ide"` at `:145`: turns Run 2 rows 1 and 3 into allows.
- A separate unconditional `isorca[o] = 1` for `orca-ide`: stale `hasagent` from an earlier command would hide a bare create.

## Grounding gaps

- Nothing was run; both proofs are from reading.
- Launch guard lines 1-469 and 700-end were not read. "No `set -e`" and "`LL_W1` only at `:605-623`" rest on grep.
- Not verified: whether anything compares `S-04.txt` with live test names, and which test pins the worktree guard's plugin copy (none in its own test file).
- Codegraph was not used (index not fresh).

Skipped: other program names and refusal wording. Risk to know: the fix leaves `orca-ide` stricter than `orca` for quoted `orca orchestration send|ask` text, per the owner's limit.
