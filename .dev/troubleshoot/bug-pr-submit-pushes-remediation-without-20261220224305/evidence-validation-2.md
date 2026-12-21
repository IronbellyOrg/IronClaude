# Evidence Validation Report (second validation, persisted by the parent on receipt at 2026-12-20T23:26Z)

**Report under validation**: /home/coder/workspaces/worktrees/IronClaude/issue-1153/.dev/troubleshoot/bug-pr-submit-pushes-remediation-without-20261220224305/REPORT.md.draft (repaired after the first validation, `evidence-validation.md`)
**Timestamp**: 2026-12-20T23:22:30Z
**Validator**: evidence-validator agent (restricted profile)
**Total citations**: 34 (31 file:line or behaviour-row citations, 3 commands)
**Verified**: 31
**Dropped**: 0
**Passed through (command, no reexec)**: 3
**Suggested report status**: partial

## Verified citations

All 31 file:line and behaviour-row citations were read from the live files and match: `SKILL.md:338`, `:339`, `:329`; `refs/merge-guard.md:155-158`; `refs/conflict-mechanical.md:156-164`, `:197`; `fsm.py:665-689`; `merge_guard.py:515-516`, `:578-579`, `:488-495`; `tests/pr_submit/test_merge_guard_scenarios.py:290-298`; `conflicts.py:151-178`; `test_merge_guard_protocol.py:682-687`, `:849-857`; `tests/skills/test_worker_contract.py:3472-3475`, `:3536-3543`; `behaviour-definitions.md` rows 1, 2, 3, 4; `test_static_grep.py:136-147`; `test_conflict_sync_protocol.py:165-170`; `test_conflicts_core.py:1304-1314`; `refs/state-machine.md:220`; `release.sh:372`, `:460`, `:492`; `promote.sh:411-415` (the corrected follow-up citation); `resolve.py:107`; `.dev/iterations/iteration-4/stories/1153.md:23`; `docs/developer-guide/pr-submit-merge-guard.md:5`.

Other checks that held: `pr_not_open` has 0 matches under `docs/`; `SKILL.md:384` is `## Error Handling`; `docs/developer-guide/pr-submit-merge-guard.md:19` is `## When the guard acts`; `evaluate_push_decision` (`fsm.py:220-251`) takes exactly the five inputs the draft names.

## Dropped citations

None. The one drop of the first validation (`promote.sh:413`) is corrected and verified.

## Passed-through citations (command, allow_command_reexec=false)

1. the `test_repro_unchecked_state.py` run (`3 passed in 0.65s`, matches `tier1-observation.md`).
2. the `test_repro_ls_remote_tail.py` run (`1 passed in 0.13s`, git 2.47.3, decoy line, matches `repro/ls-remote-measure.txt`; the run time rests on the parent's transcription, which the file states).
3. the `gh pr view 1556` and `1559` reads and the `ls-remote` of their branches (Evidence 13): the JSON matches `repro/live-merged-pr-observation.txt`; the file states the exit status of the `ls-remote` was not captured and the draft claims only the empty output.

## Structural assertions

| id | fired | flag | consequence applied | evidence (file:line or "input absent") |
|---|---|---|---|---|
| A1 | no (borderline) | none | none | Highest calibrated confidence is 0.75; the headline is a missing check, not an emitted token; the live read is of a real merged pull request, not a failing run. If `OPEN` (Summary) or `mode_off` (Diagnosis) counted as the headline token, the Grounding Gaps clause would fire on the unobserved bare word of `-q .state` (partial either way). |
| A2 | skipped | none | none | input absent: diff_path (null) |
| A3 | no | none | none | Date and Duration are not later than any artifact mtime plus 5 min. The Date and Duration predate the Evidence 13 edit; the rule does not cover that. |
| A4 | no | none | none | closure verdict `blocked` is in the allowed set. |
| A5 | yes | `consensus_on_unobserved` | partial | `candidate-fixes.md:15` still says `consensus` and Wave 4 was not run; the calibration files state a static evidence class (`tier1-calibration.md:11` `source_static`; `tier2-system-architect-calibration.md:14` `static_defect` + `source_static`; `tier2-root-cause-analyst-calibration.md:14` `source_static`; `tier2-quality-engineer-calibration.md:14,66`, the GitHub claim rests on a doc snippet). They date from 22:59Z to 23:12Z and were not re-graded after Evidence 13. Evidence 13 answers the first-validation trigger, but the rule's second clause is about what the calibration file states, and that did not change. Still unobserved: a push to a merged branch, git's refusal of such a push, the `--resume` claim. What would clear it is a re-grade of the cards against Evidence 13 or a Wave 4 debate. |
| A6 | no | none | none | no discriminator or Reference-context rows (total-rows=0). |
| A7 | no | none | none | `producers.md` has no producer rows; RUN-SITE is concrete. |
| A8 | no | none | none | OBSERVE-VIA is same-shell; no CI arm. |
| A9 | no | none | none | no literal Reference-context value and no captured reference arm. |
| A10 | no | none | none | capability-verdict n/a; usable-capture-routes 1. |

## Notes

1. No citation problem remains.
2. Status: partial rests on A5 alone (A1 borderline would also give partial). The draft's `**Status**: success` and its Grounding Gaps line that the status is the result of this validation need the parent to merge in partial.
3. Minor wording: the Diagnosis sentence says the guard code is reached "only through the guard's own decisions, which return `mode_off` first"; that holds for engage, checkpoint and final release. `post_ready_decision` (`merge_guard.py:720-737`) takes no `mode` input; Evidence 6 states this correctly.
4. Repo rules: no violation found. Evidence 13 acts only on the fork (`--repo IronbellyOrg/IronClaude`), read-only.
5. Inputs: all supplied except `diff_path` (null; A2 skipped); the draft's own mtime was not in `artifact_mtimes`.

Not checked: the three commands were not re-run (policy); GitHub's docs for row 1 and the `gh` manual were not re-fetched; `doc-context.md`, `contract-ledger.md`, `unmask-sweep.md`, `runtime-entrypoint-card.md` and the `repro/*.py` files were not read.
