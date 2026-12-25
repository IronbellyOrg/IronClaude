# Hypothesis: three literal name tests know only `orca`, and a second flag for `orca-ide` closes both gaps without allowing anything refused today

**Agent**: root-cause-analyst
**Tier**: 1
**Timestamp**: 2026-12-25T13:30:16Z
**Cause class**: Security (a guard is bypassed by a program name it does not list)
**Claim class**: `static_defect`
**Evidence class**: `runtime_repro`
**Verdict direction**: `AFFIRM`
**Consistency with docs**: aligned
runs-in=src/superclaude/hooks/scripts/launch-level-guard.sh:600 and :645, src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:145 @ local bash subprocess on this workspace host

## Claim

Both guards decide "this is an Orca call" by comparing the word's base name with the single literal `orca` (producer rows P1, P3), so a call under `orca-ide` is never classified and exits 0. The launch guard's check of a send or ask on the raw command also requires the command to start with `orca` (P2). That is the only reason `orca-ide orchestration send --body "orca orchestration send"` is refused today: the quoted `orca` sets the message flag and the pattern then fails on the first word. Adding the name to P1 and P2 together would make that pattern succeed and flip this refusal to an allow.

## Evidence

- P1, `/home/coder/workspaces/worktrees/IronClaude/issue-1853/src/superclaude/hooks/scripts/launch-level-guard.sh:600`: `orca)` is the only label that classifies an Orca word; `:628` sets the flag: `'orchestration send' | 'orchestration ask') LL_SA=1 ;;`.
- P2, same file `:645`: `LL_RE_CALL="^ *([A-Za-z0-9_.@+/-]*/)?orca +orchestration +(send|ask)(( +${LL_RE_TOK})*) *\$"`; `:647` starts with `LL_SBAD=1`; `:678` is `[ "$LL_SBAD" = 1 ] && LL_CLASSES+='ESCAPE '`.
- P3, `/home/coder/workspaces/worktrees/IronClaude/issue-1853/src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:145`: `if (b == "orca" || b ~ /^\$/) { isorca[o] = 1; ...`.
- Captured output, tier1-observation.md (run 1, `PYTHONPATH=. timeout 120 uv run python <output-dir>/probe.py`, HEAD 81a417daa): `rc=0 ALLOW | orca-ide agent launch` against `rc=2 REFUSE | orca agent launch` (P1); `rc=2 REFUSE | orca-ide orchestration send --body "orca orchestration send"` against `rc=0 ALLOW` for the `orca` form (P2); `rc=0 ALLOW | orca-ide worktree create --name x` against `rc=2 REFUSE` for the `orca` form (P3).

## Proposed Fix

Teach P1 and P3 the second name, and give the launch guard a second flag so the raw check keeps today's pattern whenever a word `orca` set the message flag.

- `launch-level-guard.sh:584`: add `LL_SI=0` beside `LL_SA=0`.
- `:600`: label becomes `orca | orca-ide)`. This also covers a path ending in the name, because `:592` already takes the base name.
- `:628`: `[ "$b" = orca ] && LL_SA=1 || LL_SI=1`.
- `:643`: condition becomes `[ "$LL_SA" = 1 ] || [ "$LL_SI" = 1 ]`. Inside, set `LL_PN=orca`, then `[ "$LL_SA" = 1 ] || LL_PN=orca-ide`.
- `:645`: the literal `orca` becomes `${LL_PN}`. No bracket is added, so `BASH_REMATCH[3]` at `:650` still holds the arguments.
- `require-orca-worktree-agent.sh:145`: add `|| b == "orca-ide"`. The printed word at `:102`, the test at `:349` and the refusal text at `:351-357` stay as they are.
- `launch-level-guard.sh:10`: version 6 becomes 7.

Why no refused command becomes allowed:

1. Classes are only ever appended. `LL_CLASSES=' '` appears once, at `:514`, and every later write is `+=`. The only later read before the decision is the `PUSH` test at `:864`, which this change does not touch.
2. For a word `orca`, the branch `:600-634` runs exactly as today, so it adds the same classes and sets `LL_SA` in the same cases.
3. When `LL_SA=1` (every case in which the raw check runs today), `LL_PN` is `orca`, the pattern is byte-for-byte today's, and `ESCAPE` is added in exactly the same cases. The P2 command falls here: the quoted `orca` sets `LL_SA`, the pattern still demands `orca` first, and it stays refused.
4. When `LL_SA=0`, today's block adds nothing, so the new `orca-ide` pattern can only add `ESCAPE`.
5. The decision table at `:947-972` only refuses on a class being present; `:967` refuses `ESCAPE` at all four levels. A larger class set can never turn a refusal into an allow.
6. Worktree guard: `isorca` only feeds `track` (`:117`) and `fin` (`:100-102`), whose sole effect is `print "orca"; exit`. More command words flagged means only more blocks.

Requirement (c): a plain `orca-ide orchestration send|ask` sets only `LL_SI`, is checked with the `orca-ide` pattern and the unchanged address rules at `:651-676`, and passes. The observed rows `orca-ide ... --subject alive` and `orca-ide ... --body "use orca-ide orchestration send"` stay rc 0.

Requirement (d): no new process (one sed and four tr unchanged), the normalise block `:540-555` untouched, the caps at `:649` and `:653` unchanged.

Files that would change:
- `/home/coder/workspaces/worktrees/IronClaude/issue-1853/src/superclaude/hooks/scripts/launch-level-guard.sh` and `require-orca-worktree-agent.sh` in the same folder
- `/home/coder/workspaces/worktrees/IronClaude/issue-1853/plugins/superclaude/hooks/scripts/launch-level-guard.sh` and `require-orca-worktree-agent.sh` (byte-identical copies)
- `/home/coder/workspaces/worktrees/IronClaude/issue-1853/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1022` (`GUARD_VERSION_LINE` to 7)
- `/home/coder/workspaces/worktrees/IronClaude/issue-1853/tests/hooks/test_launch_level_guard.py` (`:267`, `:4930`), `/home/coder/workspaces/worktrees/IronClaude/issue-1853/tests/hooks/test_require_orca_worktree_agent.py`, `/home/coder/workspaces/worktrees/IronClaude/issue-1853/tests/skills/test_issue_orca_worktree.py` (`:2496`)
- Version text in `/home/coder/workspaces/worktrees/IronClaude/issue-1853/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:230`, `/home/coder/workspaces/worktrees/IronClaude/issue-1853/docs/developer-guide/branch-protection.md:133`, `/home/coder/workspaces/worktrees/IronClaude/issue-1853/docs/developer-guide/release-pipeline.md:56`

Tests that would prove it:
- Fail first, launch guard, expect rc 2: `orca-ide agent launch`, `/usr/local/bin/orca-ide agent launch`, `orca-ide terminal send --text hi`, `orca-ide orchestration worker-start --spec x`, `orca-ide orchestration send --from term_1 --type heartbeat --subject alive --to dispatch:x`.
- Fail first, worktree guard: `orca-ide worktree create --name x` and the path form give rc 2 with stderr equal to `BLOCK_MESSAGE`.
- Fail first, version: the stamp tests and the claim-time check expect 7.
- Pass before and after, pinning the owner's limit: the three quoted-message rows (`--body "orca orchestration send"`, `--body 'orca orchestration ask'`, `ask --question "orca orchestration ask"`) stay rc 2.
- Pass before and after, pinning allows: the plain `orca-ide` send, both `--body "use orca-ide orchestration send"` rows, `orca-ide status`, and `orca-ide worktree create ... --agent claude --prompt t`.
- Unchanged: the sed and tr count test at `tests/hooks/test_launch_level_guard.py:2192`, and the 3 second timing test re-run with many `orca-ide` words.
- Old script against new script over the existing refuse lists: no row may go from 2 to 0.

## Confidence

Self-reported confidence: 0.88

- Evidence grounding: 1.0. Three cited lines, each paired with a captured exit code.
- Runtime check: 1.0 for the cause (paired probe rows, run 1). The fix itself is not run.
- Symptom coverage: 1.0. Both gaps and the quoted-message flip are explained by P1, P2 and P3.
- Reproducibility fit: 1.0. The decision depends only on the command text.
- Fix directness: 0.5. The edits are at the three producer lines, but the fix is a proposal and touches more than 3 files because of the version stamp.
- Domain coherence: 1.0. Shell word matching only.

## Risks

- A message under `orca` whose quoted text holds a non-allowed `orca-ide` call (for example `orca-ide terminal send`) becomes refused, exactly as the same text with `orca` is today. This only adds refusals, but worker instructions that mention `orca-ide` in message bodies may need a wording check.
- The two names differ in one case by design: a body holding `orca orchestration send` is allowed under `orca` and stays refused under `orca-ide`.
- Any installed guard still at version 6 blocks governed launches until `superclaude install --force` is run (`orca_worktree.py:1170-1171`).

## If I'm wrong, it's probably because...

Some class or variable written in the `orca` branch is read by a later check in lines 680-940 in a way I did not trace beyond the grep for `LL_CLASSES`, `LL_W1`, `LL_SA` and `LL_SBAD`.

## Falsification standard

The hypothesis is wrong if the patched script gives rc 0 on any command for which the script at HEAD 81a417daa gives rc 2, or if `orca-ide agent launch` or `orca-ide worktree create --name x` still gives rc 0 after the patch.

## Evidence classification

- **Claim class**: `static_defect`. The cause is three literals readable in the source.
- **Evidence class**: `runtime_repro`. Parent-captured probe output of the real scripts.
- **Runtime check performed?**: yes for the cause (by the parent, tier1-observation.md); no for the fix, because this worker runs nothing.
- **If REFUTE verdict, coverage statement**: Not applicable, the verdict is AFFIRM.

## Alternatives considered

- Add `orca-ide` at `:600` and write `orca(-ide)?` at `:645`. Rejected: it allows the P2 command and shifts the group read at `:650`.
- Add the name at `:600` only. Rejected: every plain `orca-ide` send would fail today's pattern and be newly refused, which breaks requirement (c).
- A wider match such as `orca*`, covering `orca-dev` and `orca.cmd`. Rejected: outside this issue, and it would refuse unrelated program names.

## Grounding gaps

- I ran nothing; the monotonic argument is from reading the code, backed by a grep that found one assignment and two reads of `LL_CLASSES`.
- Lines 680-940 of the launch guard were not read in full.
- Not verified: the prior analysis's statements that `tests/ci_support/trials/S-04.txt` pins the test name `test_the_guard_and_its_mirror_carry_stamp_six_and_agree`, and that worker templates forbid `orca` in messages.
- Diagnosability verdict: sufficient (diagnosability-context.md).

Skipped: other program names (`orca-dev`, `orca.cmd`) and any change to the refusal wording. Risk to know: the fix deliberately leaves `orca-ide` stricter than `orca` for one quoted-message case, per the owner's limit.
