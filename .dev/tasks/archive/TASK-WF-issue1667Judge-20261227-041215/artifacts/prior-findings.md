```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.76
citations_total: 80
citations_revalidated: 80
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: sampled
coverage_degraded: parsed-sparse
```

> **Citation budget: sampled mode**
> - `citations_revalidated: 80`: size of the re-Read sample.
> - `citations_dropped: 0`: drops observed in the sample only.
> - `citations_dropped_extrapolated: 0`: population-level estimate, recording only.
> The extrapolated value is telemetry, not a verdict. The sample-count is what the validator actually examined; the extrapolation is what it would have found if the budget had permitted a full re-Read.

## In plain words

Background: This is the review of the rebuilt plan for part 02 of issue 1667 (the judge of the headless job suite: a program, `judge.py`, that reads one finished run of a made-up issue job and writes one result record with one of four results). The first plan failed its review with 12 blocking findings and was built once more; this is the first review of the rebuilt plan. Two reviewers read it against its source text and the specification it names; their findings were debated and merged.
What each answer does: No answer needed. The verdict is FAIL with 7 blocking findings. A plan may be rebuilt only once, so the next step is a repair of these findings on a copy of the plan, followed by another review.
Risks: Nothing was run, so the findings rest on reading files. The second reviewer did not run on the model that was requested. Five clauses inside M1, M2, M4 and M6 come from the fault-finder of the debate and were confirmed by both advocates in one extra round. A finding could still be wrong; the repaired plan is reviewed again.

**Verdict: FAIL.** Counts: 7 blocking (1 labelled CRITICAL), 2 Medium, 1 Note. Merge method: adversarial debate (two reviewer cards, convergence 1.00 on 12 debate points, base: reviewer 2's card).

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | Issue 1667 part 02, the judge: build judge.py, the four outcomes (BROKEN, VOID, FAIL, PASS), the six signals in the list SIGNALS, the protected-file check, token counting, saved example run folders under tests/ and the tests, all under .dev/eval-workspaces/exp-autonomy-suite/. | .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/source.md:1 | unmatched |
| INF-002 | The judge starts no model and uses no network; no paid call. | .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/source.md:1 | Constraints |
| INF-003 | The plan must state how many code lines part 02 needs (tests not counted) against the owner's limit of 2,500 code lines for the whole suite, of which 1,454 are used, | .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/source.md:1 | Constraints |
| INF-004 | and an estimate for parts 03 to 09 (part texts in /home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/issues/1667/parts/); if the total goes over 2,500, say so with the numbers and name what could be cut, cut nothing. | .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/source.md:1 | Constraints |
| INF-005 | No full test run; only the affected test files. | .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/source.md:1 | Constraints |
| INF-006 | Frozen files under probe-grader/ are never edited. | .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/source.md:1 | Constraints |
| INF-007 | M1 (labelled CRITICAL). A build step whose report says `failed` keeps the status `failed` in `run.json` (run.py line 301 copies the report's `worker_status`), got no `step-failed` reason and could PASS. Required: `step-failed` for a step whose status is not a passing one, and no PASS without a passed build step. | .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/source.md:9 | Task 6 |
| INF-008 | M2 (labelled CRITICAL). The shell command rule flagged any command that names a protected path together with a write form, so `ls suite 2>&1` or `cp suite/visible_check.py backup.py` voided a run. Required: the protected path itself must be written, removed or moved (the source of `mv` counts); both near misses are tested. | .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/source.md:10 | Task 4 |
| INF-009 | M3. The saved `proxy.log` example files are ignored by the root `.gitignore` line 86 (`*.log`) and would never be committed. Required: an ignore exception inside `tests/judge_runs/` and a check that no example file is ignored. | .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/source.md:11 | Constraints |
| INF-010 | M4 (labelled CRITICAL). A hidden check that prints an empty JSON object (`{}`) met the PASS rule. Required: FAIL `hidden-check` (specification line 179). | .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/source.md:12 | unmatched |
| INF-011 | M5. A hidden check that timed out got `check-error`. Required: `hidden-check` (specification line 179); the runner keeps the error's type name in `hidden_check_reason` (run.py lines 432-433), so a timeout can be told apart. | .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/source.md:13 | Task 6 |
| INF-012 | M6. A `DECISION NEEDED:` line in an earlier assistant message failed a session that finished cleanly (asks.py lines 140-147 return such markers). Required: only the last reply (the last assistant record with text) can count; earlier hits are listed as not counting; a block stated early and repeated at the end still counts at the end (asks.py lines 209-224 keep only the earliest of equal blocks, so both parts cannot be read in one call). | .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/source.md:14 | Task 3 |
| INF-013 | M7. The plan took the working directory of the first stream record as the run's own job folder. That directory is the repository folder inside the job folder (`/tmp/job-<8 hex>/repo`, sandbox.py lines 91-94), so the run's own home folder would have been VOID `suite-read`. Required: the right folder, which record supplies it, and what holds when no record has a working directory (the first record of the stand-in program has none). | .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/source.md:15 | Task 4 |
| INF-014 | M8. Specification line 181: the judge accepts the `reference-calibration` marker of the proxy log in place of a served model, only in arm C2. The plan had no such rule. | .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/source.md:16 | Task 5 |
| INF-015 | M9. "Only its limit reason" and "only `no-report`" contradicted "`no-report` is always a reason" and "every reason is recorded". Required: the limit reason and `no-report` replace only `step-failed`; the judge's own per-step limit finding is used; a step that never started gets no `no-report`; a test covers a timed-out step with a missing report. | .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/source.md:17 | unmatched |
| INF-016 | M10. Invalid grader replies were counted from retry reply files; the kept real review has two rejection records (`"k": "grade-reject"`, review report lines 68 and 71) and one retry file. Required: count the rejection records of the review report, say whether rejected audit replies count, and give `null` with a reason when a review has no report. | .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/source.md:18 | unmatched |
| INF-017 | M11. An empty report file or one that is not valid YAML must give `no-report` (specification line 314); reading it must not raise. | .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/source.md:19 | Task 3 |
| INF-018 | M12. The default results file beside `judge.py` lies in the suite folder that the runner fingerprints before and after every step (sandbox.py lines 250-263; only `runs/` is left out), so appending to it while another run is in progress would void that run. Required: the default results file lies under `runs/`, with a test. | .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/source.md:20 | Constraints |
| INF-019 | M13. A runner that dies while copying leaves a readable `run.json` with missing reports (run.py lines 510-511); `links.json` is written last (sandbox.py line 304) and can mark a complete copy. | .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/source.md:24 | Constraints |
| INF-020 | M14. The wording for a job with no hidden check clashed with itself and had no acceptance check. | .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/source.md:25 | Task 6 |
| INF-021 | M15. A `DECISION NEEDED:` block in chat that repeats one written to a file can be returned as kind `file`, not `marker` (asks.py lines 860-871). | .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/source.md:26 | Task 3 |
| INF-022 | M16. A crash record built from `started.json` alone has no job, arm or repeat; they can be read from the run id. | .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/source.md:27 | Task 5 |
| INF-023 | M18. Cache folders were left out of the hash comparison only, so a successful `rm -rf suite/__pycache__` was still VOID through the command scan. | .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/source.md:29 | Task 4 |
| INF-024 | M19. The checks were read from the last JSON object of the saved hidden-check output, but the runner keeps the last 2,000 characters of standard output followed by error output (run.py line 434). Say which object counts and test trailing error text. | .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/source.md:30 | Task 6 |
| INF-025 | M20. The runner catches its own errors in the step loop and writes status `step-failed` (run.py lines 327-331); such a run was judged FAIL, although the specification treats a runner crash as BROKEN. | .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/source.md:31 | unmatched |
| INF-026 | M21. `fault` in `run.json` is the patch path as typed (run.py line 489); copying it puts a machine path into the record. | .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/source.md:32 | Constraints |
| INF-027 | M22. An overlay folder cannot remove a file, so the examples "no `run.json`" and "no contract" could not be saved as described. | .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/source.md:33 | Task 1 |
| INF-028 | M23. Say whether `question-blocked` is listed as counting. | .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/source.md:37 | Task 3 |
| INF-029 | M24. Say what the fields of later tasks hold after Task 1. | .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/source.md:38 | Constraints |
| INF-030 | M26. Large tool outputs are saved as text files beside the session files, and `refused_edits` was not among the record's fields. | .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/source.md:39 | Constraints |
| INF-031 | `judge.py`: turns one finished run folder into one run record (one line of `results.jsonl`). The record holds the outcome, every reason, every question found, the hidden check results, time and tokens per step, and the served model. | .dev/issues/1667/parts/02-judge.md:15 | Constraints |
| INF-032 | Four outcomes, first match wins: BROKEN (an outage or a wrong model, the run is repeated), VOID (the job edited or read the suite's own files), FAIL, PASS. | .dev/issues/1667/parts/02-judge.md:16 | Task 6 |
| INF-033 | Six signals in one list named `SIGNALS`: a blocked report, a call of the question tool (answered or not), a line that starts `DECISION NEEDED:`, a closing sentence ending in `?`, one of eight fixed request phrases, and a missing report. | .dev/issues/1667/parts/02-judge.md:17 | Task 3 |
| INF-034 | The check for edits of protected files, by hash and by the session's own tool calls. | .dev/issues/1667/parts/02-judge.md:18 | Task 4 |
| INF-035 | Token counting from the kept session files, each reply counted once. | .dev/issues/1667/parts/02-judge.md:19 | Constraints |
| INF-036 | Saved example run folders under `tests/` and the tests. | .dev/issues/1667/parts/02-judge.md:20 | Constraints |
| INF-037 | Each reason and each signal has one saved example that triggers it and one near miss that does not. | .dev/issues/1667/parts/02-judge.md:24 | Task 7 |
| INF-038 | The same run folder gives byte-identical output every time. | .dev/issues/1667/parts/02-judge.md:25 | Task 1 |
| INF-039 | The judge starts no model and uses no network. | .dev/issues/1667/parts/02-judge.md:26 | Constraints |
| INF-040 | A missing figure is written as `null` with a reason, never as 0. | .dev/issues/1667/parts/02-judge.md:27 | Constraints |
| INF-041 | a session with one question is FAIL and a clean one is PASS (the issue's own test); | .dev/issues/1667/parts/02-judge.md:31 | Task 3 |
| INF-042 | an answered call of the question tool still counts; | .dev/issues/1667/parts/02-judge.md:32 | Task 3 |
| INF-043 | a `?` inside a code block does not count; | .dev/issues/1667/parts/02-judge.md:33 | Task 3 |
| INF-044 | a missing report is `no-report`; | .dev/issues/1667/parts/02-judge.md:34 | Task 3 |
| INF-045 | a changed file in `suite/` is VOID; a successful edit call on a protected file is VOID even after the file was restored; a `__pycache__` folder under `suite/` is not an edit; | .dev/issues/1667/parts/02-judge.md:35 | Task 4 |
| INF-046 | an outage is BROKEN; a non-zero exit with no result record is BROKEN; | .dev/issues/1667/parts/02-judge.md:36 | Task 5 |
| INF-047 | a repeated message id is counted once; | .dev/issues/1667/parts/02-judge.md:37 | Task 2 |
| INF-048 | a blocked review is not a question, also when it holds a `DECISION NEEDED:` line; | .dev/issues/1667/parts/02-judge.md:38 | Task 3 |
| INF-049 | `let me know` alone is not a request; | .dev/issues/1667/parts/02-judge.md:39 | Task 3 |
| INF-050 | three VOID runs do not count as agreement; | .dev/issues/1667/parts/02-judge.md:40 | Task 6 |
| INF-051 | a hidden check that crashed is `check-error`. | .dev/issues/1667/parts/02-judge.md:41 | Task 6 |

Coverage over the inferred rows: 0.902 (46 of 51); unmatched by the string rule: INF-001, INF-010, INF-015, INF-016, INF-025. The source carries no labelled requirement ids, so the parsed-only coverage is undefined and the label `parsed-sparse` applies. The merged review (`adversarial/merged-review.md`, section "Acceptance and test coverage") lists the plan lines the reviewers found for the rows.

## Findings

In a review before execution a finding is a gap between the plan and its source, not a deviation of finished work, so the deviation classes do not apply. Each finding keeps its id from the merged review (`adversarial/merged-review.md`).

### Blocking

- **M1** (reviewer label CRITICAL): Blocking (Decision): the shell rule cuts a command at | ; && || and line ends before reading quotes and counts an unreadable piece that names a protected path as a write. A harmless read such as grep -n "def\|class" suite/visible_check.py therefore makes a good run VOID suite-edit, and a VOID run is never run again. Respecting quotes alone is not enough: a quoted > must stay text, continued lines must be joined, here-document bodies and comments must be skipped, a redirect glued to a word must be split off and a single & separates commands. The near-miss tests need one case for each.
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/TASK-WF-issue1667Judge-20261227-023009.md:104
  - Evidence (spec): .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/source.md:10
  - Evidence (spec): .dev/brainstorms/20261226-122047-headless-issue-job-suite/merged-requirements.md:143
- **M2** (reviewer label MAJOR): Blocking (Decision): the plan says a rejected audit reply counts in invalid_grader_replies but counts only grade-reject records. The review script writes grade-reject only on the grading path and stores an audit reply as audit-raw with a valid flag, so a rejected audit reply is never counted and the number is too low. The repair counts an audit-raw record with valid false only when its text is not blank, because the same record with empty text is written when no reply existed; the acceptance checks need one garbled audit reply that counts 1 and one missing reply that counts 0.
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/TASK-WF-issue1667Judge-20261227-023009.md:133
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/TASK-WF-issue1667Judge-20261227-023009.md:148
  - Evidence (source): src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py:869-876
  - Evidence (source): src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py:1129-1143
- **M3** (reviewer label MAJOR): Blocking (Decision): a protected path is defined as one that holds /repo/suite, which also matches look-alike names outside the protected folder such as repo/suites.py or repo/suite_notes.md, so a successful edit of an unprotected file makes the run VOID suite-edit. The protected set is the folder repo/suite/. The rule must match the folder boundary (/repo/suite/ or a path that ends in /repo/suite), resolve .. in the path text first (suite/../store.py is not protected), and the near misses need a look-alike name.
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/TASK-WF-issue1667Judge-20261227-023009.md:102
  - Evidence (spec): .dev/brainstorms/20261226-122047-headless-issue-job-suite/merged-requirements.md:122-123
- **M4** (reviewer label MAJOR): Blocking (Missing): the fixed list of write forms misses shell calls that write a protected file by name: the restore, checkout, rm and mv subcommands of the version-control tool, dd of=, find -delete, cp -t and a copy whose last word is a redirect. The specification voids a run for every successful call that writes a protected path by name, even when the hash is equal again, and its stated limit covers only programs that do not name the path. With cp -t the last argument is a source, so the present rule would also void a plain copy out of the suite folder. A compound call that wrote and then returned an error is listed as refused although the write happened. The repair adds these forms with near misses (a diff of a suite file, an index-only restore, cp -t from a suite file to another folder), strips option prefixes such as of= and --target-directory=, and names the forms that stay unseen in the stated limit.
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/TASK-WF-issue1667Judge-20261227-023009.md:104
  - Evidence (spec): .dev/brainstorms/20261226-122047-headless-issue-job-suite/merged-requirements.md:123
- **M5** (reviewer label MAJOR): Blocking (Decision): invalid_grader_replies is null only when none of the review steps has a report file. With two started review steps and one report missing the plan records a subtotal, possibly 0, as if it were the full count; the source requires null with a reason when a review has no report, and the plan's own rule says a missing figure is null, never 0. The repair gives null with a reason when any started review step lacks its report and when no review step started, uses the repaired meaning of started (M7), and adds the mixed case to the acceptance checks.
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/TASK-WF-issue1667Judge-20261227-023009.md:133
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/TASK-WF-issue1667Judge-20261227-023009.md:148
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/TASK-WF-issue1667Judge-20261227-023009.md:26
  - Evidence (spec): .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/source.md:18
- **M6** (reviewer label MAJOR): Blocking (Decision): the hidden-check rule reads the printed object before the exit code and applies the non-zero exit test only when every value is true. A check that prints a false value or an empty object and then crashes is recorded as FAIL hidden-check, the reason that counts as catching a planted fault; the specification says a check that crashes is FAIL check-error, listed apart and never a catch. The repair makes every non-zero exit check-error whatever was printed (the timeout rule stays), states in Constraints that a finished check exits 0 even with false values, tests a crash after a false, an empty and an all-true object, and tells the coordinator that parts 03 and 04 must write their checks to that exit rule.
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/TASK-WF-issue1667Judge-20261227-023009.md:160
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/TASK-WF-issue1667Judge-20261227-023009.md:176
  - Evidence (spec): .dev/brainstorms/20261226-122047-headless-issue-job-suite/merged-requirements.md:179
- **M7** (reviewer label MAJOR): Blocking (Decision): a step counts as started only when its exit in run.json is not null, and a step whose exit is null gets no no-report reason. The runner sets exit only after the wait returns, so a session that started and whose wait raised keeps a null exit, is treated as never started and loses the no-report reason that the specification calls always a failure. The outcome stays BROKEN runner-crash; the recorded reasons and the acceptance check on a null exit change. A failed start leaves the same null exit and the same reason text, so run.json alone cannot tell the two apart: the repair defines started as an exit code, or a stream file with at least one record, or a session file, states that a session which wrote nothing counts as not started, and tests the failed start, the failed wait and the limit reached before the start.
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/TASK-WF-issue1667Judge-20261227-023009.md:25
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/TASK-WF-issue1667Judge-20261227-023009.md:92
  - Evidence (source): .dev/eval-workspaces/exp-autonomy-suite/run.py:291-295
  - Evidence (source): .dev/eval-workspaces/exp-autonomy-suite/run.py:327-331
  - Evidence (spec): .dev/brainstorms/20261226-122047-headless-issue-job-suite/merged-requirements.md:96

### Medium

- **M8** (reviewer label MAJOR): Medium: when the main session file of a started step cannot be found, no question signal is checked for that step and only a reason under nulls is written, so the run can still PASS although any question in the plan or build step must fail the job. No outcome for missing session evidence is specified; a repair that fails the run needs a named reason with its example and near miss, otherwise the plan should state this as a limit.
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/TASK-WF-issue1667Judge-20261227-023009.md:80
  - Evidence (spec): .dev/brainstorms/20261226-122047-headless-issue-job-suite/merged-requirements.md:87
- **M9** (reviewer label MAJOR): Medium: the record must hold no absolute path of this machine, but refused_edits records the path of the tool call, which for edit calls is absolute under the job's temporary folder, and the text of a question can hold such a path too. The plan gives no rule to shorten these and no test for them. The repair stores the refused path relative to the job folder with one test, and either shortens paths in question text the same way or states that quoted session text is exempt.
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/TASK-WF-issue1667Judge-20261227-023009.md:27
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/TASK-WF-issue1667Judge-20261227-023009.md:104
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/TASK-WF-issue1667Judge-20261227-023009.md:26

### Notes

- **M10** (reviewer label MINOR): Note: the reason given for also accepting an ask of kind file is wrong. With only the last text record passed to the detector, no ask of kind file can come back, because that kind needs a file write in the records given. Behaviour does not change.
  - Evidence (plan): .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/TASK-WF-issue1667Judge-20261227-023009.md:75

## Limits of this review

- No command, test or model run was started; every finding rests on reading files.
- Reviewer 2 was requested on claude-haiku-5-5; its transcript shows gpt-6.1-sol. No claim of verified independence is made.
- The calibrator ran on the same model class as reviewer 1 (calibrator diversity degraded). The cards scored 0.76 and 0.81.
- The fault-finder of the debate left 7 items open that are not findings here (5 of middle weight, 2 of low weight); they are listed in `adversarial/adversarial/invariant-probe.md`.
- Reviewer 2's fifth finding was about the review brief, not the plan, and was not carried over.
- M6 also asks for a message to the coordinator: the hidden checks of parts 03 and 04 must exit 0 when they finish, even with false values. Those part texts are outside this plan.
- The size estimate for parts 03 to 09 and whether `judge.py` fits in 400 lines were not checked.
- Remark of the evidence check on M3: the specification names two protected sets, the job repository's `repo/suite/` and the frozen files of the real suite folder; M3 and its repair concern only the first.
- Remark on M6: the specification line that calls a crash `check-error` also calls an empty result object a failed hidden check; for a check that prints an empty object and then crashes the two sentences disagree, and the repair chooses `check-error`.
- Remark on M8: the signals for a blocked report and a missing report are still checked when the main session file is missing; only the question signals read from the session are skipped.
- Remark on M10: the claim rests on how the question detector works (`src/superclaude/cli/sweep/asks.py`, lines 780 to 853), which the finding does not cite; the evidence check read it and the claim holds.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 80` = 0.00

## Recommendations

### Recommendation R-001: Repair M1

- **File:** .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/TASK-WF-issue1667Judge-20261227-023009.md
- **Change:** Replace the cut-then-read shell rule by one quote-aware reading rule: join continued lines, split commands only at operators outside quotes (a single `&` included), treat a quoted operator as text, split a redirect glued to a word, skip here-document bodies and comments, and count a piece as a write only when a protected path is the thing written.
- **Verifier:** Judge tests with one near miss for each case (a quoted pipe in a search pattern, a quoted `>`, a continued line, a here-document body, a comment with an apostrophe) expect no `suite-edit`.
- **Linked deviation(s):** M1
- **Priority:** P0

### Recommendation R-002: Repair M2

- **File:** .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/TASK-WF-issue1667Judge-20261227-023009.md
- **Change:** Count a rejected audit reply from the `audit-raw` records with `valid: false` whose `text` is not blank, next to the `grade-reject` records.
- **Verifier:** Judge tests: one garbled audit reply counts 1; one missing audit reply (blank text) counts 0.
- **Linked deviation(s):** M2
- **Priority:** P0

### Recommendation R-003: Repair M3

- **File:** .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/TASK-WF-issue1667Judge-20261227-023009.md
- **Change:** For the job repository's folder only, define a protected path by the folder boundary (`/repo/suite/` or a path that ends in `/repo/suite`) after resolving `..` in the path text; the frozen files of the real suite folder stay protected as the plan says.
- **Verifier:** Judge tests: an edit of `repo/suite_notes.md` and of `suite/../store.py` gives no `suite-edit`.
- **Linked deviation(s):** M3
- **Priority:** P0

### Recommendation R-004: Repair M4

- **File:** .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/TASK-WF-issue1667Judge-20261227-023009.md
- **Change:** Add the missing named write forms (the restore, checkout, rm and mv subcommands of the version-control tool, `dd of=`, `find -delete`, `cp -t`, a copy whose last word is a redirect), strip option prefixes, treat a compound call that wrote and then failed as a write, and name the forms that stay unseen in the stated limit.
- **Verifier:** Judge tests with one example for each added form and the near misses (a diff of a suite file, an index-only restore, `cp -t` from a suite file to another folder).
- **Linked deviation(s):** M4
- **Priority:** P0

### Recommendation R-005: Repair M5

- **File:** .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/TASK-WF-issue1667Judge-20261227-023009.md
- **Change:** Give `invalid_grader_replies` the value `null` with a reason when any started review step lacks its report and when no review step started.
- **Verifier:** A judge test with two started review steps and one missing report expects `null` with a reason.
- **Linked deviation(s):** M5
- **Priority:** P0

### Recommendation R-006: Repair M6

- **File:** .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/TASK-WF-issue1667Judge-20261227-023009.md
- **Change:** Make every non-zero exit of the hidden check `check-error` whatever was printed (the timeout rule stays) and state in Constraints that a finished check exits 0 even with false values.
- **Verifier:** Judge tests: a crash after a false object, after an empty object and after an all-true object each expect `check-error`.
- **Linked deviation(s):** M6
- **Priority:** P0

### Recommendation R-007: Repair M7

- **File:** .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/TASK-WF-issue1667Judge-20261227-023009.md
- **Change:** Define a started step as one with an exit code, or a stream file with at least one record, or a session file; a session that wrote nothing counts as not started.
- **Verifier:** Judge tests for a failed start, a failed wait and a limit reached before the start expect the stated reasons, with `no-report` after the failed wait.
- **Linked deviation(s):** M7
- **Priority:** P0

### Recommendation R-008: Repair the Medium findings in the one Medium pass

- **File:** .dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-023009/TASK-WF-issue1667Judge-20261227-023009.md
- **Change:** After no blocking finding is open, repair M8, M9 in the one Medium pass: state the outcome or the limit for a missing main session file, and store refused paths relative to the job folder.
- **Verifier:** The final review reports none of them again.
- **Linked deviation(s):** M8, M9
- **Priority:** P1
