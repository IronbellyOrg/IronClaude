# Evidence Validation Report (round 2, after one repair; persisted by the parent from the evidence-validator return)

**Report under validation**: /home/coder/workspaces/worktrees/IronClaude/issue-1399/.dev/troubleshoot/deployment-issue-1399-coordinator-restart-20261215150125/REPORT.md.draft
**Timestamp**: 2026-12-15T15:53:10Z
**Total citations**: 44
**Verified**: 44
**Dropped**: 0
**Passed through (command, no reexec)**: 0
**Suggested report status**: partial

Reason for partial: no citation failed, and none of A6 or A7 now fires, so there is no structural FAIL. The draft is still partial for reasons outside this validation: the self-review returned FAIL with five blocking findings, the pending core evidence rows are still pending, and the calibrated confidence is at the 0.50 floor. A8 did not fire, so blocked does not apply.

`RUN` = `.dev/troubleshoot/deployment-issue-1399-coordinator-restart-20261215150125`. The validator re-read every cited location in this run (the first report was used for context only).

## Verified citations

Items 1 to 39 are the same locations as in `evidence-validation.md` and all verified again (the validator re-read each). Additional items verified in this round:

| # | Type | Location | Verdict |
|---|------|----------|---------|
| 12 | file:line | `src/superclaude/skills/ccsession-tag/ccsession:780` (Evidence 10) | verified; the repaired gloss matches :779 and :804-806 and the 10-minute throttle at :751 |
| 40 | counts | Diagnosis: "17 creations in 16:39:14 to 16:39:17" | verified by the validator's own grep of `daemon.log`: 17 IronClaude Coordinator `session-created` lines at :10619 through :10662, between 16:39:14.560 and 16:39:17.599 |
| 41 | log | Diagnosis: the replay at 00:32 | verified: `daemon.log:10597` is a `session-created` at 2026-12-14T00:32:41.343Z; the 01:53 pair is at :10602 and :10605 |
| 42 | file:line | Alternative Fixes: "0.8405 against 0.8238" and "5 against 2" (`RUN/adversarial/adversarial/base-selection.md:44,149,150`) | verified |
| 43 | file:line | Grounding Gaps: advocates accepted "the boot run is not under the lock" (`debate-transcript.md:124`, `round1-advocate-2.md:38`, `round1-advocate-3.md:42`) | verified |
| 44 | span | Next Steps: tasklist rows in `RUN/diagnosability-tasklist.md:17-58` | verified |

## Dropped citations

none

## Structural assertions

| id | fired | flag | consequence applied | evidence (file:line or "input absent") |
|---|---|---|---|---|
| A1 | no (borderline) | none | none | The repair holds: the cause class names "Missing capability" as the definite class and the race as "inferred, not observed". The missing-capability facts appear in captured failing-run spans (`observation-addendum-2.md` O16, O17). Residual: "a launch with a prompt never reopens a saved session" is source-deduced and P1-exact is pending; it is not an enum token. The draft already carries partial |
| A2 | skipped | none | none | `assertion_skipped: A2 (diff_path)` |
| A3 | no | none | none | The draft Date `2026-12-15T15:47:12Z` is earlier than the draft mtime 15:53:06Z and not T00:00:00Z; the devops card Timestamp 15:10:26Z is earlier than its mtime 15:52:54Z |
| A4 | no | none | none | `RUN/hardening/hardening-verdict.md:24`: `pipeline_hardening_verdict = blocked` |
| A5 | no | none | none | Debate artifacts exist; the calibrations state `source_static` plus `log_evidence`; `tier1-calibration.md` states no evidence class, so that card was not checked for the second clause |
| A6 | no | none | none | The repair holds: `tier2-devops-architect-hypothesis.md:86` reads exactly `Reference-context value: n/a`, the only such line in the folder; `first_instrumented_run={"rec-ok": true}` is supported by `observation-addendum.md` O14 (first read 15:43:32Z), the absence of TAB-REC in the earlier run's observation, and the round counter 1 (`.dev/troubleshoot/diagnosability-rounds.json:8-10`) |
| A7 | no | none | none | The repair holds: `execution-locus.md:5` lists P1 (:155), P2 (:102), P3 (`net.py:44`) and M1 with run sites as an explicitly unresolved candidate set; the placeholder token occurs nowhere in the folder |
| A8 | no | none | none | Arm 1 is this host's cron and arm 2 is "nobody"; neither is a CI job |
| A9 | no | none | none | The `rec-ok` probe has exempt first-run `n/a`, so no comparison is made and no control is certified; P1-ref and P3-ref are pending |
| A10 | no | none | none | `diagnosability-tasklist.md:3`: `capability-verdict: n/a`; `usable-capture-routes: 1` |

## Notes

- All 44 citations match; every correction from round 1 holds.
- Minor, not a drop: Evidence 10 cites `orca_tab_prune` as `ccsession:744-769`; the function ends at :773 (its `rm` is at :770). A tighter range is :744-773 (the parent applies it in the final report).
- Minor, not a drop: the Documentation Context says the coordinator does not use terminal close "except under the closure clause (:463)"; :330 names the exception through the post-merge finish duty and `/sc:closeout`, and :463 is the four-condition clause. The two are compatible.
- Re-derived counts: the 17 creations in the 16:39 burst and the 00:32:41 restore were confirmed by the validator's own grep of `daemon.log`; the "five earlier creations" and the tab-id date range (2026-11-30 to 2026-12-13) rest on the calibrator and root-cause card and were not recounted. The `serve-43ef958f` link is arithmetic only, as the draft says.
- Gaps confirmed: no live Orca call was run; only the current `coordinator-ensure.log` was greppable for the P2 line; the Coder repo and the ironflow-gd workspace were not read.
- Input gap for A3: the mtimes passed in this round cover only the changed files; for unchanged cards the validator used the mtimes recorded in the calibrations' own C5 rows.
- Skipped inputs: `assertion_skipped: A2 (diff_path)`.
