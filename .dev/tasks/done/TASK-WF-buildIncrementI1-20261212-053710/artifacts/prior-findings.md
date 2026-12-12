# Reflect report (UC-1, pre-execution): regenerated plan for increment I-1 of the iteration planning skill

Plan: `.dev/tasks/to-do/TASK-WF-buildIncrementI1-20261212-050455/TASK-WF-buildIncrementI1-20261212-050455.md` (30 tasks, 8 phases). Source: `source.md` in the same folder. Governing design: `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md`.

Verdict: the plan is better than the first one but does not pass. One blocking finding (M2) and eleven Medium findings. All ten blocking findings of the first review (B-1 to B-10) are repaired in the plan text; none is repeated as a blocker. Confidence 0.63 (blind calibration of the first-pass card).

How the review ran: Tier 2 (the source has no requirement IDs, so Pass 2 inferred 50 requirement rows and the parse-density guard forbade a Tier-1 stop). Three reviewers on three model classes (sonnet, haiku, opus aliases, all gateway ids, so the legacy rotation ran, not the panel engine), each card blind-calibrated (C 0.74, 0.73, 0.68), then a one-round debate by a prosecution and a defense advocate on 18 deduplicated items. Abbreviated against the protocol: no Round 2.5 invariant probe, no second debate round, no 30-criterion scoring, merge done inline by the orchestrator. Convergence between the advocates is 0.53 (8 of 15 graded items agreed), below the 0.60 line, but every disagreement is one grade step and both advocates agreed each item is a real defect.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote (source.md, first 90 characters) | Citation | Match result |
|---|---|---|---|
| INF-001 | Build increment I-1 (Plan to the approval brief) of the iteration planning skill, and noth | source.md:1 | matched T25 (0.7273) |
| INF-002 | build only what the I-1 row names: the command, the router, the iterplan-worker agent with | source.md:1 | unmatched by single-task containment (best T10 0.5714) |
| INF-003 | the guard preflight in the worker verb with tests/skills/iteration_plan/test_worker_prefli | source.md:1 | matched T12 (1.0) |
| INF-004 | install-folder hashes, iterplan.py and the library, the config loader and example (accepti | source.md:1 | matched T2 (0.6364) |
| INF-005 | waves 0 to 7, wave 9 for the plan target, wave 10 live, plan-writes, brief and ruling appr | source.md:1 | matched T25 (0.6923) |
| INF-006 | wave 13 with the status verb, templates/build/result.md and tests/skills/test_iteration_pl | source.md:1 | matched T26 (1.0) |
| INF-007 | run folder, rulings, state, resume, lock; static and script tests with a fake gh | source.md:1 | unmatched by single-task containment (best T8 0.5455) |
| INF-008 | the read side of the release pieces (DV6) including plan-writes for all ten kinds, the lef | source.md:1 | matched T21 (0.7692) |
| INF-009 | test_names_match_watcher.py, the rule cases of test_release_order.py and the planning case | source.md:1 | matched T21 (0.8333) |
| INF-010 | features and tasks of section 7.2 | source.md:1 | matched T18 (1.0) |
| INF-011 | the revision 3f review loop on the shared review engine for the links and plan targets wit | source.md:1 | matched T24 (0.6667) |
| INF-012 | the reviewer-model brief line, the guard's copied secret lists with test_iterplan_guard_li | source.md:1 | matched T10 (0.6667) |
| INF-013 | the carry-over read of /sc:closeout's not-done note and the widened test_names_match_watch | source.md:1 | matched T9 (0.7778) |
| INF-014 | Rulings that stand: the approver's move ruling stays, and any already-set Status other tha | source.md:1 | matched T21 (0.6875) |
| INF-015 | Do NOT build I-2 (wave 11 apply, ready-check, set_approved, action journal) or I-3 (waves  | source.md:1 | unmatched by single-task containment (best T23 0.3913) |
| INF-016 | unbuilt waves report 'wave <n> not built in this version' as section 15 says. | source.md:1 | matched T26 (0.7) |
| INF-017 | I-1 writes nothing to GitHub; tests use a fake gh. | source.md:1 | matched T25 (0.625) |
| INF-018 | Never hardcode a branch name into any skill or test: resolve the pull request base from th | source.md:1 | unmatched by single-task containment (best T23 0.5) |
| INF-019 | Registration items 5 to 9 of section 14 (HOW-WE-WORK.md row and its byte copy, never-as-wo | source.md:1 | matched T30 (0.7222) |
| INF-020 | the I-1 builds list is the I-1 row of the table in its section 15 (Build increments), plus | source.md:1 | matched T25 (0.6) |
| INF-021 | Write a new plan that repairs every blocking finding below, repairs the Medium findings to | source.md:5 | unmatched by single-task containment (best T23 0.3333) |
| INF-022 | Every task must stand alone: name each file and each design section it needs. | source.md:5 | matched T25 (0.75) |
| INF-023 | In the new plan build live and plan-writes before the review round preparation and the rev | source.md:9 | matched T23 (0.9) |
| INF-024 | prepare qa for the plan target refuses with an existing code (E-ITER-LIVE-STALE, exit 4; n | source.md:9 | matched T23 (0.8) |
| INF-025 | plan-writes rewrites apply-plan.tsv only when an input changed and a repeat run with uncha | source.md:9 | matched T21 (1.0) |
| INF-026 | the state module lists apply-plan.tsv among the inputs of wave 9 so that a later change ma | source.md:9 | matched T4 (0.6923) |
| INF-027 | The new plan has prepare qa compute the ledger path from the input hash, record the path a | source.md:10 | matched T23 (0.7778) |
| INF-028 | Do not put into the protocol test a case that the wave 12 publish step or printed command  | source.md:11 | matched T28 (0.6667) |
| INF-029 | Write a test that a move ruling yields no Iteration write over a set value. | source.md:12 | matched T21 (0.75) |
| INF-030 | The result file records this choice as an interpretation for the coordinator to confirm. | source.md:12 | unmatched by single-task containment (best T25 0.4286) |
| INF-031 | intake writes the three lines from a data list of unbuilt waves, so that each ends_<wave>( | source.md:13 | matched T26 (0.6875) |
| INF-032 | wave 13 reports outcome partial with the escalation wave <n> is not built for each. | source.md:13 | matched T26 (0.8889) |
| INF-033 | put that refusal and a paired negative in the protocol test task, and make the review-prep | source.md:14 | unmatched by single-task containment (best T28 0.4167) |
| INF-034 | add it to the causes in the write-plan task, add its case to test_release_order.py (one ca | source.md:15 | matched T21 (0.6667) |
| INF-035 | The acceptance line of the write-plan task must say that an issue already approved gets no | source.md:16 | matched T21 (0.6667) |
| INF-036 | the refusal with E-ITER-LIVE-STALE when the newest live read is not newer than the last bu | source.md:17 | matched T25 (0.9091) |
| INF-037 | the refusal with E-ITER-REVIEW-STALE when the hashes recorded when wave 9 ended differ fro | source.md:17 | matched T25 (0.9091) |
| INF-038 | the exit 5 wait with E-ITER-REVIEW-CAP while a Missing or Safety ledger row is not resolve | source.md:17 | matched T25 (1.0) |
| INF-039 | a temporary home folder in which the shipped guard script and agent file are installed, th | source.md:18 | matched T27 (1.0) |
| INF-040 | fixture text inserted into each run's own stubs by a test helper (a stub's text outside th | source.md:18 | matched T27 (0.8667) |
| INF-041 | the session role played by the test, which calls the real superclaude review merge, verdic | source.md:18 | matched T27 (0.9412) |
| INF-042 | Nothing outside the temporary folder may change. | source.md:18 | matched T12 (0.8) |
| INF-043 | build the status verb with one status report per call, as design-spec.md:110 and 459 read, | source.md:25 | matched T26 (0.8571) |
| INF-044 | The name test reads ALLOWED_STATUSES from src/superclaude/cli/issue_watch/predicates.py (l | source.md:24 | matched T22 (0.9167) |
| INF-045 | A change found by live after a review that is neither a ruling nor drift (an assignee or a | source.md:28 | matched T23 (0.6842) |
| INF-046 | Wave 4 ends on a no-pairs record with no ledger; its end check reads the ledger only when  | source.md:29 | matched T15 (0.6667) |
| INF-047 | A release.status_word of backlog keeps the watcher route and plans no approved row; the br | source.md:30 | matched T21 (0.9091) |
| INF-048 | Add the missing acceptance cases: a round that files a finding again keeps the row open; r | source.md:23 | matched T24 (0.6364) |
| INF-049 | The no-em-dash check on render.py output needs a case in the render and status test. | source.md:27 | unmatched by single-task containment (best T26 0.4444) |
| INF-050 | Depends-on lines must name every input a task needs | source.md:22 | matched T23 (0.6667) |

Pass 1 parsed 0 requirement IDs, so `coverage_pct` is null and `coverage_degraded` is `parsed-sparse`. `coverage_pct_union` is 0.84 (42 of 50 by single-task containment). The eight unmatched rows are INF-002, INF-007, INF-015, INF-018, INF-021, INF-030, INF-033 and INF-049. Read by hand against the plan, all eight are covered by several tasks, by the Constraints (`plan:19`, `plan:23`), or by a paraphrase (`plan:313`, `plan:335`), except INF-030, whose recording place is finding M3.

## Repairs of the first review (B-1 to B-10), checked in plan order

- B-1 repaired: Tasks 20 and 21 (`plan:243`, `plan:253`) come before Tasks 23 and 24 (`plan:276`, `plan:286`); Task 4 lists `apply-plan.tsv` as a wave 9 input (`plan:67`). The way Task 23 tells "stale" is finding M1.
- B-2 repaired: `prepare qa` computes, records and prints the ledger path and never creates it (`plan:280`). Engine facts hold: `src/superclaude/cli/review/merge_cmd.py:101-108` creates the ledger at round 1 and `src/superclaude/cli/review/ledger_cmd.py` has `revise`, `defer`, `verdict` and `capture`.
- B-3 repaired (`plan:335`). B-4 repaired as a stated reading (`plan:27`); where it is recorded is finding M3. B-5 repaired (`plan:25`, `plan:111`, `plan:114`). B-6 repaired (`plan:284`, `plan:335`). B-7 and B-8 repaired (`plan:257`, `plan:260`, `plan:261`).
- B-9 repaired for `brief` (`plan:302`, `plan:305`); for `ruling approve` the stale-review refusal is named but not tested (finding M8). The stale-live refusal belongs to `brief` only (`merged-requirements.md:982`).
- B-10 repaired (`plan:324`).

## Deviations

### Deviation D-001 (M2)

Blocking (Decision): Task 24's acceptance cannot run at the end of Task 24. `plan:288` gives Task 24 "Depends on: Task 6, Task 23". `plan:294` requires its test to show "`ruling approve` refusing on an unresolved Missing or Safety row" and that such a row "makes `brief` refuse". Both verbs are built in Task 25, which "Depends on: Task 18, Task 21, Task 24" (`plan:300`, `plan:302`); each later verb task registers its own verb in the driver (`plan:100`), so a verb of Task 25 does not exist yet when Task 24 ends. Task 25's own acceptance (`plan:306`) does not repeat the unresolved-row refusal for `ruling approve`, so the case exists only where it cannot run. Class: Drift (a defect in the plan's own order). Affected action: the per-task acceptance check of Task 24 when `/sc:implement` runs it. If corrected: the two cases move into Task 25's acceptance and Task 24 tests the shared helper (`plan:290`) directly. Both advocates agreed (0.75, 0.7).

## Medium and Note findings (not repaired)

Medium: M1. The test for "stale" in Task 23 is "`apply-plan.tsv` is missing or older than the last build or ruling" (`plan:280`), while `plan-writes` "rewrites it only when an input changed" (`plan:257`) and a rebuild with unchanged inputs leaves `map.json` byte-equal (`plan:229`). A build or ruling that changes no `plan-writes` input leaves the file "older", and running `live` then `plan-writes` as the message says (`plan:283`) would not clear the refusal. The plan never says what "older" is measured against; staleness by the receipt hash of `plan-writes` would remove the doubt.

Medium: M3. "The result file" is named at `plan:27`, `plan:313` and `plan:339` with no path, no writing task and no check. Task 26 creates `templates/build/result.md` (`plan:313`), a different file that must hold exactly nine keys. The source uses the same term (`source.md:12`, `source.md:25`).

Medium: M4. Task 26 prints the nine-key block only for `status --final` (`plan:313`); design 110 says `--status` "writes one status report from live reads and prints the result block" and design 818 says "`--status` prints it too". The acceptance (`plan:316`) tests the block only at the end of a run.

Medium: M5. Stories left alone or left to a person are "named in `escalations`" (`plan:257`, `plan:260`; design 351 and 706), but `plan-writes` writes only `apply-plan.tsv` and Task 26 builds escalations only for unbuilt waves plus a general rule (`plan:313`); no task says where those lines come from.

Medium: M6. The ledger continues across "a ruling" (`plan:280`); design 613 says "rulings and rebuilds", and the case of a change that `live` finds has no acceptance case (`plan:283`).

Medium: M7. Task 21's acceptance (`plan:261`) leaves out the three cases design 884 requires: an open blocker, an `after-dependency` story with an open prerequisite, and a failed blocker read, each getting no `approved` row (the behaviour is stated at `plan:257`).

Medium: M8. `E-ITER-REVIEW-STALE` is named for `ruling approve` (`plan:302`) but tested only for `brief` (`plan:305`, `plan:306`).

Medium: M10. Task 24's acceptance (`plan:293`, `plan:294`) has no `ends_4()` or `ends_9()` ledger-row case, and the interim `ends_4()` form for link slices (`plan:192`) has no test beyond the no-pairs branch (`plan:195`).

Medium: M12. Task 21 gives no rule for filling the `restricted` column (design 453, 656) and no task tests the brief's list of planned restricted rows (`plan:302`; design 933).

Medium: M14. Task 20 sends the run back to selection on drift (`plan:247`) which needs `live/plan-facts.tsv` among wave 5's inputs (`merged-requirements.md:511`); Task 4 extends only wave 9's inputs (`plan:67`).

Medium: M15. The strictest-member refusal has no case for a `data-loss` row and none in `test_review_loop.py` (`plan:294`, `plan:306`); design 891 and 925 name `safety`, `data-loss`, `missing-requirement` rows and both test files.

Note: M9 (the wave 9 end record of the plan hash is inferable from `plan:67` but not stated); M11 (`plan/link-dependencies.tsv`, `plan:280`, has no named writer in Task 15); M13 (`refresh.md` would report a record line wave R never gets, `plan:335`); M16 (Depends-on lines of Tasks 9, 16 and 21 omit direct inputs); M17 (decisions not stated: "ten kinds" against blocked-by never planned at `plan:257`, `without blocked-by`, which entry point a resumed run uses); M18 (wording points: wave 13 step text, stub written from round 1, "about 129" at `plan:324`, a move test that passes vacuously at `plan:260`).

## Grounding Gaps

None. Every finding is grounded in plan, design or requirements lines.

## Inferred-claim audit

`citations_inferred` is 0. Reviewer 2's finding F-4 (the matrix omits spans of the source) and the T1 card's own path suggestion for the result file are not carried into the findings above.

## Recommendations

### Recommendation R-001: repair the one blocking finding

Move the `ruling approve` and `brief` cases of `plan:294` into Task 25's acceptance (`plan:305`, `plan:306`), and leave Task 24 a direct test of the shared helper (`plan:290`). Verifier: Task 24's acceptance names only verbs Task 24 builds.

### Recommendation R-002: fold the Medium findings into the same edit

M1, M3, M4, M5, M7, M8 and M10 each change one or two sentences of a task. The route rule counts Medium findings (eleven here, limit nine for a surgical repair), so the route is decided by the count, not by the one blocker; see the return contract.
