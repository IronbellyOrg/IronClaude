# Hypothesis: three literal name tests know only `orca`; a second flag (`LL_IDE`) plus a "not already flagged" test in the awk guard closes both gaps, and the test surface below proves no refusal is lost

**Agent**: quality-engineer
**Tier**: 2
**Timestamp**: 2026-12-25T13:35:02Z
**Cause class**: Security (guard bypassed by an unlisted program name)
**Claim class**: `static_defect`
**Evidence class**: `runtime_repro`
**Verdict direction**: `AFFIRM`
**Consistency with docs**: aligned
runs-in=unknown

Repo root: /home/coder/workspaces/worktrees/IronClaude/issue-1853. All paths below are relative to it.

## Claim

I agree with Tier 1. Producers P1, P2 and P3 compare the program word with the single literal `orca`, so `orca-ide` calls are never classified. P2 is also the only reason the quoted-message send is refused today. The fix is safe only if today's raw-command pattern stays byte-identical whenever a word `orca` set the message flag, and the awk guard never resets pending state for `orca-ide`.

## Evidence

- P1 `src/superclaude/hooks/scripts/launch-level-guard.sh:600` `orca)`; `:628` `LL_SA=1`.
- P2 same file `:645` `LL_RE_CALL="^ *([A-Za-z0-9_.@+/-]*/)?orca +orchestration +(send|ask)...`; `:678` adds `ESCAPE`.
- P3 `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh:145` `if (b == "orca" || b ~ /^\$/) { isorca[o] = 1; nargs[o] = 0; ...`.
- Parent-captured `tier1-observation.md` Run 1 (rc 0 for every `orca-ide` form; rc 2 for the three quoted-message rows) and Run 2 (rows 1, 3, 5, 6 rc 2).

**(1) Pins the fix trips**

- Version 6, must change together:
  - `src/superclaude/hooks/scripts/launch-level-guard.sh:10` and `plugins/superclaude/hooks/scripts/launch-level-guard.sh:10`
  - `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1022` (`GUARD_VERSION_LINE`, read at `:1169-1170`)
  - `tests/hooks/test_launch_level_guard.py:267`, `:4930`; the old-stamp loop `:4931` needs `"6"` added
  - `tests/skills/test_issue_orca_worktree.py:1491`, `:2314`, `:2320`, `:2326`, `:2332`, `:2338`, `:2496`
  - `tests/skills/test_issue_orca_worktree.py:2486-2491` copies the real guard and expects no complaint, so script and constant must move in one commit.
- Docs at 6, not in the issue's allowed files: `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:230`, `docs/developer-guide/branch-protection.md:133`, `docs/developer-guide/release-pipeline.md:56`. `docs/testing/v6.4.0/*` are dated records: leave them.
- Plugin copies must be byte-identical, four tests: `tests/hooks/test_launch_level_guard.py:4929`, `tests/hooks/test_launch_level_guard_l2_tokens.py:151`, `tests/cli/test_install_hooks.py:1204` (launch guard) and `:919` (worktree guard).
- `tests/ci_support/trials/S-04.txt:4373` lists `test_the_guard_and_its_mirror_carry_stamp_six_and_agree`; `:2` lists `test_script_is_executable_with_version_line`. Do not rename either. The default check does not collect (`tests/ci_support/test_trial_manifests.py:25`), but `trials --verify` (`scripts/ci_selection.py:1637-1654`) and the trial workflow would fail on a rename. New tests need no manifest entry (`test_trial_manifests.py:72-79` checks the prefix only).
- Refusal text is pinned at `tests/hooks/test_require_orca_worktree_agent.py:31-38` and `:133`, and `tests/hooks/test_require_orca_worktree_agent_governed.py:55`. Leave `require-orca-worktree-agent.sh:352` unchanged.
- No test under `tests/` quotes `LL_RE_CALL`, the `orca)` label or awk line 145 (grep: source hits only). No size or line-count bound on either guard was found.
- `test_nrm_one_sed_four_tr` (`tests/hooks/test_launch_level_guard.py:2170-2192`, ids at `S-04.txt:533-539`) counts processes; the fix adds none.
- Timing: `tests/hooks/test_launch_level_guard_worker.py:81-87` (under 5 s) and `:90-106` (under 3 s, `orca` words only).

**(2) Test plan**

- Fail first, then pass (launch guard, worktree level):
  - name-swapped `ESCAPE_BASH` (`tests/hooks/test_launch_level_guard.py:3267`)
  - swapped address list (`tests/hooks/test_launch_level_guard_worker.py:109-188`) and other-verbs list (`:283-307`)
  - `/usr/local/bin/orca-ide agent launch`
  - `orca ... --body "ask orca-ide now"` becomes refused
  - one timing row `"git push origin x; " + "orca-ide status " * 5000`
- Fail first (worktree guard): swapped `BLOCKED` (`tests/hooks/test_require_orca_worktree_agent.py:57-99`) plus bare and path forms, stderr equal to the unchanged `BLOCK_MESSAGE`.
- Fail first (version): the pins above, plus a new `wrong-version-line-six` case.
- Owner's limit, rc 2 before and after, written out literally (the name helper would rewrite the quoted text):
  - `orca-ide orchestration send --body "orca orchestration send"`
  - `orca-ide orchestration send --body 'orca orchestration ask'`
  - `orca-ide orchestration ask --question "orca orchestration ask"`
  - Run 2 rows 1, 3, 5, 6, including `orca worktree create() orca-ide status`
- Allowed before and after: swapped send/ask list (`test_launch_level_guard_worker.py:61-75`), read-only list (`:315-329`), swapped `ALLOWED` (`test_require_orca_worktree_agent.py:101-125`), `cat notes/orca-ide.md`, `orca-idex status`, both `--body "use orca-ide orchestration send"` rows.
- Old-versus-new design: commit the name-swapped re-run, not a frozen copy.
  - A frozen copy adds a second security script of about 1000 lines to a change limited to 450 lines, and it goes stale.
  - Fully swapped rows need no old script. No `orca` word remains, so today's verdict can only come from classes the `orca` row also has; asserting "refused wherever the `orca` row is refused" cannot hide a lost refusal.
  - Unchanged `orca` rows are already checked by the existing tests.
  - Only mixed-name rows (an `orca-ide` command word with a quoted `orca`, or the reverse) need the old script. Do that once as a parent-run evidence capture: old script from `git show 81a417daa:<path>` into a temp folder, both scripts over every list above in four forms (as is, all swapped, first word only, all but first); zero rows may go from 2 to 0. Commit the mixed rows as literals.

**(3) Criteria coverage**

- REQ-1853001: all fail-first tests, the limit pins and the evidence run.
- REQ-1853005: version tests and the four mirror tests.
- REQ-1853007: the fail-first set plus the three quoted rows.
- REQ-1853008: the four-file run plus the evidence run.
- REQ-1853009: mirror tests and `wrong-version-line-six`.
- No test covers: REQ-1853002, 003, 004, 006 and 010 (owner quote, diagnosis record, process), and the pull-request reinstall notice and "stage no `.claude/`" parts of 005 and 009.

**(4) Reusable from the draft patch**

- As is: `ORCA_NAMES`, `_orca_as`, `test_the_name_helper_rewrites_only_the_separate_word`, `_second_name_rows`, `_second_name_payload`, `test_second_name_escape_rows_stay_refused`, `test_second_name_none_rows_stay_allowed`, the task9, route and line-continuation tests, `_ide`, the hoisted lists (`ALLOWED_SEND_ASK`, `REFUSED_ADDRESS`, `REFUSED_DONE_BODIES`, `OTHER_BLOCKED`, `READ_ONLY_ALLOWED`) with their five second-name tests, `test_both_names_get_the_same_exit_code_and_refusal_text`, `test_both_names_are_refused_with_the_same_decision`, `test_second_name_allowed_forms_and_lookalikes`, `test_a_body_that_holds_either_name_as_a_word_gets_the_same_verdict`, the two-guard worktree test, `_second_name`, `BLOCKED_IDE`, `ALLOWED_IDE`, and every version edit.
- Change: `test_a_send_whose_quoted_text_holds_the_first_names_send_words` must assert the `orca` form allowed and the `orca-ide` form refused.
- Drop: the `BLOCK_MESSAGE` rewrite.
- To save lines: do not move the read-only block.

## Proposed Fix

One fix, Tier 1's shape with two corrections: the flag is `LL_IDE` (no hit in the scripts folder; `LL_SI` is taken at `:814`), and the awk guard flags `orca-ide` without resetting.

- `launch-level-guard.sh`:
  - `:584` add `LL_IDE=0`
  - `:600` label `orca | orca-ide)`
  - `:628` set `LL_SA=1` for `orca`, else `LL_IDE=1`
  - `:643` run the check when either flag is set
  - `:645` the name is `orca` when `LL_SA=1`, else `orca-ide`
  - `:10` version 7
- `require-orca-worktree-agent.sh:145`: add a branch `else if (b == "orca-ide" && !isorca[o])` that sets the flag and state; the existing reset stays for `orca` only.
- Both plugin copies, `orca_worktree.py:1022`, and the tests above.

## Confidence

Self-reported confidence: 0.85

- Evidence grounding: 1.0. Every pin was read at the cited line.
- Runtime check: 1.0 for the cause (parent Runs 1 and 2); the fix was not run.
- Symptom coverage: 1.0.
- Reproducibility fit: 1.0. The decision depends on command text only.
- Fix directness: 0.5. Many files because of the version stamp.
- Domain coherence: 1.0.

## Risks

- `which orca-ide`, `ls /opt/orca-ide` and message bodies naming `orca-ide` with a non-allowed verb become refused. These are new refusals only.
- Installed version 6 guards block governed launches until `superclaude install --force`.
- The draft is 436 changed lines; with the script edits the 450-line limit is at risk.

## If I'm wrong, it's probably because...

A mixed-name command reaches a path where the `orca-ide` branch changes a variable that a later check reads.

## Falsification standard

The evidence run shows any row with old rc 2 and new rc 0, or any of the three quoted rows or Run 2 rows 1, 3, 5, 6 returns rc 0 after the patch.

## Evidence classification

- **Claim class**: `static_defect`. Three literals in the source.
- **Evidence class**: `runtime_repro`. Parent-captured probe output.
- **Runtime check performed?**: no, by this worker; it runs nothing.
- **If REFUTE verdict, coverage statement**: Not applicable, the verdict is AFFIRM.

## Alternatives considered

- Frozen copy of the old scripts as a committed fixture. Rejected: size and staleness.
- Plain `|| b == "orca-ide"` at awk `:145`. Rejected: it resets pending state and allows Run 2 rows 1 and 3.

## Grounding gaps

- Mixed-name verdicts beyond Run 1 and Run 2 are unobserved; the evidence run is pending.
- Long doc lines were not read: `SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:1113`, `:1486`, and `docs/designs/sc-issue-launch-level-hook.md:36`, `:261`, `:524`. They may state a version or quote guard lines.
- Whether `tests/ci_support/timings.json` must list new tests was not checked.
- The size-bound search covered `tests/hooks`, `tests/cli`, `tests/identity` and `tests/skills` only.
- Launch guard lines 680-940 were not read.

Skipped: other program names and any change to refusal wording. Risk to know: the proof for mixed-name commands rests on one evidence run that has not been made yet.

<!-- Parent note (not part of the returned card): the evidence run was made by the parent as probe3.py (Run 3 in tier1-observation.md): 350 comparisons, 0 rows from refused to allowed. -->
