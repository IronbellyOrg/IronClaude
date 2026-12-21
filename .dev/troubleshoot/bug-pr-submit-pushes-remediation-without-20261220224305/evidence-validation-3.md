# Evidence Validation Report (third validation, persisted by the parent on receipt at 2026-12-20T23:39Z)

**Report under validation**: /home/coder/workspaces/worktrees/IronClaude/issue-1153/.dev/troubleshoot/bug-pr-submit-pushes-remediation-without-20261220224305/REPORT.md.draft
**Timestamp**: 2026-12-20T23:34:45Z
**Validator**: evidence-validator agent (restricted profile)
**Total citations**: 34 (30 file:line or behaviour-row citations, 4 commands)
**Verified**: 30
**Dropped**: 0
**Passed through (command, no reexec)**: 4
**Suggested report status**: success

Every cited range was read from the live files; none of the A-rules fires. Two judgement calls (A1 and A5) are explained under Notes.

## Verified citations

All 30 match: `SKILL.md:338`, `:339`, `:329`; `refs/merge-guard.md:155-158`; `refs/conflict-mechanical.md:156-164`, `:197`; `fsm.py:665-689`; `merge_guard.py:515-516`, `:578-579`, `:488-495` (callers at :507, :616, :683; `_open_gate` reached from `_read_gate` at :585 and from post-ready at :737); `tests/pr_submit/test_merge_guard_scenarios.py:290-298`; `conflicts.py:151-178`; `test_merge_guard_protocol.py:682-687`, `:849-857`; `tests/skills/test_worker_contract.py:3472-3475`, `:3536-3543`; `behaviour-definitions.md` rows 1, 3, 4 (and row 2 as the draft says); `test_static_grep.py:136-147` (`fsm.py` is in `CORE_PURE_FILES`, line 47); `test_conflict_sync_protocol.py:165-170`; `test_conflicts_core.py:1304-1314`; `refs/state-machine.md:220`; `release.sh:372`, `:460`, `:492`; `promote.sh:411-415`; `resolve.py:107`; `.dev/iterations/iteration-4/stories/1153.md:23`; `docs/developer-guide/pr-submit-merge-guard.md:5`. Also held: `SKILL.md:384` is `## Error Handling`; `pr-submit-merge-guard.md:19` is `## When the guard acts`; `pr_not_open` appears nowhere under `docs/`.

## Dropped citations

None.

## Passed-through citations (command, allow_command_reexec=false)

1. Evidence 8 (`3 passed in 0.65s`): matches `tier1-observation.md`; a model of the protocol text, not a live run.
2. Evidence 9 (`1 passed in 0.13s`, git 2.47.3, decoy line, exit 0 with `--exit-code`): matches `repro/ls-remote-measure.txt`.
3. Evidence 13 (`gh pr view` on 1556 and 1559 plus the branch reads, 23:21:06Z): the JSON matches `repro/live-merged-pr-observation.txt` byte for byte; the draft claims only the empty output because the exit status was not captured then.
4. Evidence 14 (bare words `MERGED\n` and `OPEN\n`, ls-remote exit 0 with no output and exit 2 with `--exit-code`, 23:30:53Z and 23:30:58Z): matches `repro/live-state-word-observation.txt`; the 1563 read used the longer `--json` list, as the draft says.

## Structural assertions

| id | fired | flag | consequence applied | evidence (file:line or "input absent") |
|---|---|---|---|---|
| A1 | no (borderline) | none | none | Highest calibrated confidence 0.83; the headline is a missing check read from source, not an emitted token; `pr_not_open` and `mode_off` are code facts read at `merge_guard.py:488-495,515-516,578-579`. Grounding Gaps no longer lists the bare state word as unobserved. If `mode_off` were counted as the headline token, the observation clause would fire (partial); the validator does not count it. |
| A2 | skipped | none | none | input absent: `diff_path` (null) |
| A3 | no | none | none | Date 2026-12-20T23:34:40Z is 18 s after the newest artifact (23:34:22Z) and not T00:00:00Z; Duration 3095 s matches 22:43:05Z to 23:34:40Z; the run times of Evidence 13 and 14 do not post-date their capture files. |
| A4 | no | none | none | closure verdict `blocked` is in the allowed set. |
| A5 | no | none | none | Clause 1: `candidate-fixes.md:15` says "one selected proposal (F3), not a consensus of the cards"; F1 and F2 are marked superseded and the Wave 4 skip is justified by an observation (`:13`). Clause 2: the calibration of the chosen card (`tier2-quality-engineer-revised-calibration.md`) gives mixed evidence: the absence is `source_static`; the head-fields claim, the bare state word and the tail match each have a captured run (Evidence 13, 14, 9); the revised card's Evidence class line is `runtime_repro` for those claims. See Notes 1. |
| A6 | no | none | none | total-rows=0; no Reference-context values. |
| A7 | no | none | none | `producers.md` has no producer rows; RUN-SITE is concrete. |
| A8 | no | none | none | OBSERVE-VIA is same-shell; no CI arm. |
| A9 | no | none | none | no literal Reference-context value and no captured reference arm. |
| A10 | no | none | none | capability-verdict n/a; usable-capture-routes 1. |

## Notes

1. **A5 is a judgement call, and the parent should look at it.** Three older calibration files still say static evidence (`tier1-calibration.md:11` states `source_static`; the root-cause-analyst and system-architect calibrations carry the same class); they were not changed after the live reads. The validator read clause 2 as covering the calibration of the card the report adopts, since the draft marks the other cards superseded and its confidence (0.83), fix and tests come only from the revised card. If a reviewer reads clause 2 as covering every file in `calibration_paths`, A5 fires through those three files and the status becomes partial; only re-grading those cards could clear it, which would rewrite history for cards the report no longer relies on.
2. **A stale number in the draft** (the Diagnosis paragraph said 0.75 where the header and Grounding Gaps say 0.83). It changes no A-rule and no citation. (Corrected by the parent after this validation, a numeric alignment only.)
3. Minor wording in the Diagnosis: guard decisions "return `mode_off` first when the guard is off" holds for engage, checkpoint and final release; `post_ready_decision` (`merge_guard.py:720-737`) takes no `mode`, and Evidence 6 states that correctly.
4. No drops. Repo-rule check found nothing: every live `gh` command carries `--repo IronbellyOrg/IronClaude`, all observations are read-only, nothing touches SuperClaude-Org; the plan stages only `src/` and tests, never `.claude/`; the proposed SKILL.md text names no `src/superclaude/...` path.
5. Inputs: all supplied except `diff_path` (null, so A2 skipped); the draft's own mtime was not in `artifact_mtimes`, so A3 compared against the newest artifact.
6. Not checked: the Pipeline Hardening Closure counts ("14 ledger rows", "12 command sites") and the cards behind them; `doc-context.md` and the user-guide pages named in Documentation Context; the two `repro/*.py` files; GitHub's docs for row 1.
