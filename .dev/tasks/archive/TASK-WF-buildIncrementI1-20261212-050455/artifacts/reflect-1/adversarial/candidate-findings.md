# Candidate findings for the adversarial round (deduplicated from three reviewer cards and the T1 card)

Plan = `.dev/tasks/to-do/TASK-WF-buildIncrementI1-20261212-050455/TASK-WF-buildIncrementI1-20261212-050455.md`. Design = `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md`. REQ = `merged-requirements.md` in the same folder. Spec = the package `source.md`.

Severity rule (the review rule of this session). Blocking only if at least one holds, and the finding must say which one and name the affected action: Decision (correcting the text would change a named decision, required behaviour, destination, outcome, acceptance check or quoted number that the deliverable or a later step rests on; or the stated reason is false), Missing (a required deliverable, section, behaviour or step named by the task, the template or the acceptance criteria is absent in substance), Safety (data loss, exposure, boundary break). Medium = a real defect in substance that nothing named rests on. Note = wording, formatting or a wrong label on a true statement. Unknown consumer: keep the reviewer's label.

| Id | Sources | Claim | Provisional |
|---|---|---|---|
| M1 | R1-1, R3-4 | Plan 280 makes `prepare qa --target plan` refuse with E-ITER-LIVE-STALE when `apply-plan.tsv` is "missing or older than the last build or ruling"; plan 257 says `plan-writes` rewrites only when an input changed; plan 229 says a rebuild with unchanged inputs leaves map.json byte-equal. A build or ruling that changes no plan-writes input leaves the file "older" and neither `live` nor `plan-writes` can clear the refusal. | Blocking (Decision) |
| M2 | R1-2 | Task 24 (depends on Tasks 6 and 23, plan 288) has an acceptance bullet (plan 294) that runs `ruling approve` and `brief` refusing on an unresolved Missing or Safety row; both verbs are built in Task 25, which depends on Task 24 (plan 300). | Blocking (Decision: acceptance check) |
| M3 | F-3, R3-8, G1 | "The result file" is named in plan 27, 313 and 339 with no path, no writing task and no check; Task 26 creates `templates/build/result.md` (nine keys), a different thing. The spec (source.md:12, 25) requires the move reading and the status-verb choice to be recorded there. | Blocking (Missing) |
| M4 | R3-2 | Design 110 and 818 say `--status` writes a report and prints the result block; Task 26 (plan 313) prints the nine-key block only on `status --final`. | Blocking (Decision: required behaviour) |
| M5 | R3-1 | Design 351 and 706 put left-alone and "start left to a person" stories in the result block's `escalations`; Task 21 says they are "named in escalations" but `plan-writes` writes only apply-plan.tsv, and Task 26 builds only the "wave n is not built" escalations and a general rule with no source. | Blocking (Decision) or Medium |
| M6 | R3-3, R1-6 | Design 613: rulings and rebuilds that answer a round's rows continue the ledger; plan 280 names only rulings; the live-found-change case has no acceptance case (plan 283). | Medium |
| M7 | F-2 | Task 21 acceptance (plan 260-261) omits the cases design 884 requires: open blocker, after-dependency story with open prerequisite, failed blocker read each get no approved row. | Medium |
| M8 | F-1 | Task 25 names E-ITER-REVIEW-STALE for `ruling approve` (plan 302) but tests it only for `brief` (305-306); the exit-5 wait is not named for `ruling approve`. (E-ITER-LIVE-STALE belongs to `brief` only, REQ 982.) | Medium |
| M9 | R1-3 | No task says wave 9's end record includes the plan hash that `brief` compares (Task 4 records per-wave input and output hashes). | Medium |
| M10 | R1-4, G2 | Task 15's interim `ends_4()` form for link slices has no test, and Task 24 has no `ends_4()` or `ends_9()` ledger-row cases or "accepted at the cap" test. | Medium |
| M11 | R1-5 | `plan/link-dependencies.tsv` is in the links candidate (plan 280) but no earlier task is told to write it. | Medium |
| M12 | R3-5 | Task 21 gives no rule for filling the `restricted` column (design 656) and no task tests the brief's list of planned restricted rows (design 933). | Medium |
| M13 | R3-6 | `refresh.md` reports "the record line" for an unbuilt wave R but intake writes lines only for 8, 11, 12; `--refresh` in the command usage has no I-1 behaviour. | Medium |
| M14 | R3-7 | Task 20's "send the run back to selection on drift" needs `live/plan-facts.tsv` among wave 5's inputs; Task 4 extends only wave 9. | Medium |
| M15 | R3-9 | Strictest-member cases are placed only in `test_rulings.py` and only for `safety`; design 925 also puts them in `test_review_loop.py`; no `data-loss` or `missing-requirement` refusal case. | Medium |
| M16 | R1-7 | Depends-on lines of Tasks 9, 16, 21 omit direct inputs (Task 2 config; Tasks 13, 17). | Note |
| M17 | R1-8, R1-9, G3, R3-13 | "resumed run" names no entry point; "ten kinds" against blocked-by never planned, and `without blocked-by`, are not stated as decisions. | Note |
| M18 | R3-10, R3-11, R3-12, R3-14, F-4 | Wording points: wave 13 text, stub from round 1, "about 129", move test passes vacuously (a moved story is out of selection), matrix omits two source spans. | Note |
