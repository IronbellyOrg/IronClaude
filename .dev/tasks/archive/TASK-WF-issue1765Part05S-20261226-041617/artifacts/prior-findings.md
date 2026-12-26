```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.7
citations_total: 120
citations_revalidated: 120
citations_dropped: 1
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: this is the review of the build plan for part 05 of issue 1765 (`superclaude swarm run` must end with a failure code when the run failed or was only partly done, print one line that says so, and record real start and finish times). Two reviewers on different models read the plan against its requirements, two advocates debated their reviews, a fault-finder probed the result, a judge settled the grades and an independent checker re-read every cited line.
What each answer does: No answer needed. The plan workflow repairs the one blocking finding on a copy of the plan, has the repair reviewed, then repairs the medium findings once and asks the coordinator to approve the final plan.
Risks: one finding blocks the plan. Task 3 says some of its tests fail before its change, but Task 1 already makes them pass, so the proof the plan demands cannot be produced; the tests must move to Task 1. Six medium findings are real gaps that nothing else rests on. Everything was established by reading; no test was run for this review.

## Verdict

Plan verdict: FAIL until the blocking finding is repaired. Findings after the evidence check: 1 blocking, 0 labelled high, 6 medium, 5 note. Evidence check: all 120 citations re-read (46 in findings, 74 requirement quotes); 119 hold and 1 was dropped (in note F11); no finding was dropped; findings F5, F8 and F11 were corrected in wording. Because one citation was dropped, the status of this review run is partial. The debate converged (8 of 8 points agreed after two rounds).

- Plan reviewed: `.dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-031152/TASK-WF-issue1765Part05S-20261226-031152.md` (sha256 010c3a19ef3daccbc062eb580ba57cbb892ccde08333dcbc3325c76b13963ec3)
- Requirements: `.dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-031152/source.md`
- Input unchanged during the review: the tree hash recomputed at the end equals the snapshot (2bdad3147094eddf247c9315c74d9e8e40c781c0100061f5643c9a481115244c, 3 files).
- Requirement coverage: 0 labelled requirements and 74 inferred ones; 0.8108 of the combined list is matched to a task by the automatic text match, which does not read the plan's Constraints section. Not matched: INF-004, INF-011, INF-035, INF-037, INF-040, INF-041, INF-045, INF-046, INF-049, INF-051, INF-061, INF-071, INF-072, INF-074. Read by hand: INF-004, INF-035 and INF-074 (only the named test files while building; the full gate once before the single commit) are the constraint at plan line 26; INF-011 (the interrupted exit stays as today) is plan line 19; INF-037 (check each document line before editing) is plan line 30; INF-040 (stub transport, mock transport or a patched dispatch) is plan line 22; INF-045 (resume never rewrites the job record) is plan line 28; INF-046 (only the listed document lines) is plan line 30; INF-049 (failed shares code 1 with refused) is a reason, not a step: the plan's goal at line 15 gives 1 for failed; INF-051 (the line on the standard output stays) is plan lines 43 and 73; INF-061 (a custom status rule: the computed status decides the code) is the test at plan line 49; INF-071 (the pull request text) is plan line 33; INF-072 (no new issue; follow-ups on a list) is the follow-up list of Task 7 at plan line 193; INF-041 (also run tests/cli/reflect when reduce.py, normalize.py, merge.py or the transport factory changed) is not in the plan: no task edits those files (reduce.py is named at plan lines 49 and 121 as a reference only), so its condition does not arise.
- Debate: two rounds, 8 of 8 points agreed. Round 1 left three points open (the grade of the guard in test_raw_retention.py, the grade of the document check, and whether one fake dispatch covers the whole test file); round 2 closed them. The fault-finder found no high item, 5 medium items and 3 low items that no advocate had addressed; the judge graded them and they are in the merged findings (F5 to F7 and F9 to F12; one is part of the repair of F1).
- One reviewer finding is not in the merged list: reviewer 2's medium finding that the coverage list lacks rows for the merged prerequisite, the parallel-work limit, the old-record clauses and the conditional move-first check. It concerns this review's record, not the plan: the prerequisite is met (part 04 is merged), the plan adds no record field (plan line 28) and moves no code (plan line 29).
- The copied base checks 3 and 9 of the merged card are narrowed by findings F2, F3 and F5 (the merge log says so); the findings are the correct statement.
- Reviewers: analyzer on claude-sonnet-5-6; qa on the haiku alias, observed as gpt-6.1-sol. Judge, fault-finder and calibrators on claude-opus-5-6; merge helper and evidence checker on claude-sonnet-5-6. The plan's author (this session, Fable) took no reviewer, advocate, judge, merge or checker seat.

## Findings

| Id | Grade | Finding | Cited lines |
|---|---|---|---|
| F1 | Blocking (Decision) | Blocking (Decision): Task 3 says its reused-folder partial and failed tests and its order test fail before its change (plan lines 104 to 105, check at line 109). Task 1, which Task 3 depends on, already gives exit 3 or 1 and the error line for every dispatched run, and Task 3's code change touches only failed starts, so those tests pass when Task 3 starts and t3-fail.md cannot show them failing. The source allows a test that does not fail first only when its row says it already passes (source line 85); the rows for these tests do not (source lines 59 and 61). Repair: move the whole reused-folder test (the success case too) and the order test, with their failing run, into Task 1; Task 1's fail log names the reused-folder success case as passing beside the 3-of-3 case; add tests/swarm/test_done_sentinel.py to Task 1's pass list; the failed-start line tests stay in Task 3 and still fail first there; update plan lines 63, 64, 91, 104, 105 and 109 together. | TASK-WF-issue1765Part05S-20261226-031152.md:104-105; TASK-WF-issue1765Part05S-20261226-031152.md:109; TASK-WF-issue1765Part05S-20261226-031152.md:41-43; TASK-WF-issue1765Part05S-20261226-031152.md:23; TASK-WF-issue1765Part05S-20261226-031152.md:63-64; source.md:85; source.md:59; source.md:61 |
| F2 | Medium | Medium: Task 1 names only a new expected exit code for tests/swarm/test_raw_retention.py (plan line 58). Lines 89 to 90 of that file re-raise result.exception, which is a SystemExit for any exit code other than 0, before the assertion at line 91 is reached (the plan says line 90). The three parse-error cases therefore keep failing until that guard lets SystemExit through. The pass list (plan line 64) can still be met, because Task 1 already edits this file and no plan sentence forbids the guard edit. Repair: plan line 58 says that the guard at lines 89 to 90 lets SystemExit through and that the assertion is at line 91. | TASK-WF-issue1765Part05S-20261226-031152.md:58; TASK-WF-issue1765Part05S-20261226-031152.md:64; test_raw_retention.py:89-91 |
| F3 | Medium | Medium: plan line 56 says that once the fake dispatch at line 185 of tests/swarm/test_swarm_run_inputs.py returns successful workers, the test at line 428 keeps its assertion. That test (from line 393) installs its own fake dispatch at lines 411 to 420, which returns no workers, so its three exit-0 assertions at lines 428, 432 and 446 would get exit 1. Plan line 27 already says that a fake dispatch that returns no workers is changed to return successful ones, and Task 1 edits this file, so the pass list can be met. Repair: plan line 56 also names the fake at lines 411 to 420. | TASK-WF-issue1765Part05S-20261226-031152.md:56; TASK-WF-issue1765Part05S-20261226-031152.md:27; test_swarm_run_inputs.py:411-420; test_swarm_run_inputs.py:428; test_swarm_run_inputs.py:432; test_swarm_run_inputs.py:446 |
| F4 | Medium | Medium: Task 6 adds only the code 3 to the two general exit-code lines (plan lines 172 and 174), which today list 0, 1 and 2 (docs/swarm/command-reference.md lines 7 to 8, docs/swarm/operator-runbook.md lines 28 to 29). Its acceptance line (plan line 178) requires the three edited passages to state the codes 0, 1, 2, 3 and 130, so following the edit lines alone does not meet it. Repair: either the two edit lines also add 130, or line 178 says that the exit code table states all five codes and the two general lines state 0, 1, 2 and 3. | TASK-WF-issue1765Part05S-20261226-031152.md:172; TASK-WF-issue1765Part05S-20261226-031152.md:174; TASK-WF-issue1765Part05S-20261226-031152.md:178; command-reference.md:7-8; operator-runbook.md:28-29 |
| F5 | Medium | Medium: plan line 190 orders the pull request notes to say that scripts/run_swarm_real_e2e.sh stops on exit 3. That script never sees the exit code of swarm run: its last line (73) only runs pytest on tests/swarm/test_e2e_real_proxy.py. What a partial run would break there are the two exit-0 assertions at lines 369 and 386 of that test file, which the measured list could not include because the module is skipped without proxy settings (line 81). Repair: line 190 says this instead, and the two tests go on the follow-up list (the script and those tests spend real tokens and are not run or changed here). | TASK-WF-issue1765Part05S-20261226-031152.md:190; run_swarm_real_e2e.sh:73; test_e2e_real_proxy.py:369; test_e2e_real_proxy.py:386; test_e2e_real_proxy.py:81 |
| F6 | Medium | Medium: the fail logs of Tasks 1, 2 and 3 must name the case that passes today (plan lines 63, 86 and 109). The evidence command of plan line 24 keeps only the header, the failures, the short summary and the result line of a pytest run (src/superclaude/cli/evidence/summarize.py lines 214 to 281), and the project's pytest options add nothing that lists passing tests (pyproject.toml lines 107 to 110), so a plain run does not name a passing case. Repair: plan line 24 says that each failing run uses pytest with -rA, whose PASSED lines appear in the short summary that is kept. | TASK-WF-issue1765Part05S-20261226-031152.md:24; TASK-WF-issue1765Part05S-20261226-031152.md:63; TASK-WF-issue1765Part05S-20261226-031152.md:86; TASK-WF-issue1765Part05S-20261226-031152.md:109; summarize.py:214-281; pyproject.toml:107-110 |
| F7 | Medium | Medium: the plan says a refused run and a refused resume print no status= line (plan lines 66 and 88), and the source makes it an acceptance check that the error line never names a result file this attempt did not write (source line 48). No test proves it for refusals: tests/swarm/test_preflight.py never runs the command, tests/swarm/test_e2e_user_guide.py has no assertion on that text, and plan line 88 names no test. The behaviour is right as planned, because refusals keep their own exits. Repair: one refused new run in a folder that holds an older result file, and one refused resume, each assert that the error output holds no status= text. | TASK-WF-issue1765Part05S-20261226-031152.md:66; TASK-WF-issue1765Part05S-20261226-031152.md:88; source.md:48 |
| F8 | Note | Note: Task 4 says its tests fail today because the times are empty (plan lines 129 to 135). The two names they replace, commands._utc_now_iso and commands._monotonic, do not exist before the change, so monkeypatch.setattr with its default setting raises AttributeError first. Repair: the tests replace the names with raising=False, or the plan states that reason for the failure. | TASK-WF-issue1765Part05S-20261226-031152.md:129-135 |
| F9 | Note | Note: no planned test checks the exact error line for a resume that mixes workers kept from the first attempt with newly run ones (plan line 77). The code counts both (src/superclaude/cli/swarm/commands.py lines 3246 to 3252), so the line would be right. Optional: the 2-of-3 resume case keeps one worker from the first run and adds one new success. | TASK-WF-issue1765Part05S-20261226-031152.md:77; commands.py:3246-3252 |
| F10 | Note | Note: plan line 98 says that a plain refusal 'wrote no result'. When the empty-model-list rule fails together with another rule, the first checks still write a result file by hand (src/superclaude/cli/swarm/preflight.py lines 2202 to 2205). The planned exit code and output stay right. Repair: reword line 98, and say in the pull request notes that this hand-written file has no times and no status= line. | TASK-WF-issue1765Part05S-20261226-031152.md:98; preflight.py:2202-2205 |
| F11 | Note | Note: two texts inside src/superclaude/cli/swarm/commands.py go out of date and no task names them: the comment on the exit codes at lines 211 to 221 describes only 0 to 2, and the description of the resume branch says 'and exit 0' at line 2854. Repair: Tasks 1 and 2 update them. | commands.py:2854 |
| F12 | Note | Note: the table test of Task 1 must fail today because the new names do not exist (plan line 48). tests/swarm/test_commands_run.py imports from the commands module at the top (lines 43 to 49); adding the new names there would stop the whole file from loading, and no case could then be shown as passing in the fail log (plan line 63). Repair: the plan says that the new names are read inside the test function. | TASK-WF-issue1765Part05S-20261226-031152.md:48; TASK-WF-issue1765Part05S-20261226-031152.md:63; test_commands_run.py:43-49 |

F1 is Blocking (Decision): correcting it changes named acceptance checks of Tasks 1 and 3. Follow-up candidates: the Medium findings F2 to F7; the plan workflow repairs them in its one Medium pass, so no issue is proposed for them here.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | swarm run reports failed and partial runs in the exit code and records real times | source.md:7 | Task 7 |
| INF-002 | Practice and mock transports only, no model call, no real swarm run. | source.md:7 | Task 4 |
| INF-003 | new test ids that two CI lanes collect get keep rows in tests/ci_support/ledger.yaml (approver COORD-IronClaude, 2026-12-26) and the pinned counts in tests/c... | source.md:7 | Task 7 |
| INF-004 | Only the affected test files while building, the full run once before the commit. | source.md:7 | no task matched |
| INF-005 | The two known callers (the bare-review skill and the swarm wizard's reference list) change in the same pull request; other callers need the notice in the pul... | source.md:21 | Task 7 |
| INF-006 | The exit code of `swarm run`, new and resumed, reports the run's status, and the result file holds start, finish and elapsed time. | source.md:25 | Task 4 |
| INF-007 | success (also: a background job was launched). It does not promise a merged report; the caller reads `merged_path`. | source.md:29 | Task 6 |
| INF-008 | failed, or refused before any model was called | source.md:30 | Task 1 |
| INF-009 | usage error, as today | source.md:31 | Task 1 |
| INF-010 | partial: enough reviewers succeeded, but not all (new) | source.md:32 | Task 6 |
| INF-011 | interrupted, as today | source.md:33 | no task matched |
| INF-012 | A new constant `EXIT_PARTIAL = 3` and one table from status to code in `src/superclaude/cli/swarm/commands.py`, used by new and resumed runs. | source.md:35 | Task 1 |
| INF-013 | For codes 1 and 3, one line on the error output: `swarm run: status=<status> succeeded=<M>/<N>; see <contract path>`. | source.md:36 | Task 1 |
| INF-014 | The path is given only when this attempt wrote a result file. | source.md:36 | Task 3 |
| INF-015 | Start, finish and elapsed time are passed to every result-writing call. | source.md:37 | Task 4 |
| INF-016 | On resume they describe the resumed attempt only. | source.md:37 | Task 4 |
| INF-017 | `src/superclaude/skills/sc-bare-review/SKILL.md` lines 41-42 are replaced so that exit 3 is not a stop (continue with the reviews that succeeded and say the ... | source.md:38 | Task 5 |
| INF-018 | `src/superclaude/skills/sc-swarm-wizard-protocol/refs/cli-contract.md:10` gains code 3. | source.md:38 | Task 5 |
| INF-019 | `swarm status` keeps its own rule (1 for partial and failed). | source.md:39 | Task 1 |
| INF-020 | With the default status rule, 3 of 3 reviewers gives 0, 2 of 3 gives 3, and 0 or 1 of 3 gives 1, for new and resumed runs. | source.md:45 | Task 1 |
| INF-021 | With a custom status rule, the computed status decides the code. | source.md:46 | Task 1 |
| INF-022 | The table has exactly one entry per status value. | source.md:47 | Task 1 |
| INF-023 | The error line never names a result file that this attempt did not write. | source.md:48 | Task 3 |
| INF-024 | The times are filled, finish is not before start, and the elapsed value is a whole number of 0 or more. | source.md:49 | Task 4 |
| INF-025 | The bare-review skill file holds the sentence that exit 3 is not a stop. | source.md:50 | Task 5 |
| INF-026 | Stub workers and a patched clock; no model call, no skill run. | source.md:54 | Task 4 |
| INF-027 | New runs give the codes above and the exact error line; the table covers every status; a custom status rule decides the code. | source.md:58 | Task 1 |
| INF-028 | Reused folder with an older result file and completion file: the code and error line describe the current attempt only, for 0, 3 and 1. | source.md:59 | Task 3 |
| INF-029 | Resumed runs give the same codes. | source.md:60 | Task 2 |
| INF-030 | For partial and failed runs the order is result file, state, completion file. | source.md:61 | Task 1 |
| INF-031 | With a patched clock, new, resumed and failed-start result files hold the expected times. | source.md:62 | Task 4 |
| INF-032 | The partial scenario exits 3, and the skill file holds the new sentence. | source.md:63 | Task 5 |
| INF-033 | Tests that pin exit 0 for a run that did not succeed, found by reading (the suite may show more) | source.md:65 | Task 7 |
| INF-034 | must return successful reviewers; the assertion is not weakened. | source.md:65 | Task 1 |
| INF-035 | `uv run pytest tests/swarm`, `make lint`, and because a skill file changes also `make sync-dev` and `make verify-sync` (stage only the `src/` side) pass befo... | source.md:69 | no task matched |
| INF-036 | `docs/swarm/command-reference.md:7-8, 63-70`; `docs/swarm/README.md:128-136`; `docs/swarm/operator-runbook.md:28`. | source.md:73 | Task 6 |
| INF-037 | Check each line before editing; the list comes from reading. | source.md:73 | no task matched |
| INF-038 | Each new test is run before the change and must fail for the reason the finding gives, unless its row says that it already passes. | source.md:85 | Task 1 |
| INF-039 | The pull request shows that output and the passing output. | source.md:85 | Task 5 |
| INF-040 | Tests use the stub transport, `httpx.MockTransport` or a patched dispatch function. | source.md:86 | no task matched |
| INF-041 | `uv run pytest tests/cli/reflect` also runs when `reduce.py`, `normalize.py`, `merge.py` or the transport factory changed. | source.md:87 | no task matched |
| INF-042 | A test that pins the faulty behaviour is changed in the same pull request, and the pull request names it with the reason. | source.md:88 | Task 7 |
| INF-043 | No other test is loosened. | source.md:88 | Task 1 |
| INF-044 | `contract_version` stays `"1.0"`. | source.md:89 | Task 1 |
| INF-045 | Resume never rewrites the manifest. | source.md:89 | no task matched |
| INF-046 | Each pull request corrects exactly the docs/swarm lines its code change makes wrong, listed in the sub-issue text, and nothing else under docs/swarm. | source.md:90 | no task matched |
| INF-047 | No file is removed or moved, and frozen expected output under `fixtures/` is not re-recorded. | source.md:91 | Task 4 |
| INF-048 | Add `EXIT_PARTIAL = 3` and one table, `RUN_STATUS_EXIT_CODES`, from status to code. | source.md:110 | Task 1 |
| INF-049 | Failed shares code 1 with "refused", because both mean there is nothing to use. | source.md:111 | no task matched |
| INF-050 | The line gives the contract path only when a contract of the current attempt exists. | source.md:112 | Task 1 |
| INF-051 | The stdout line stays as it is, because tests and documents pin it. | source.md:112 | no task matched |
| INF-052 | Record a UTC start with `_utc_now_iso` (`state.py:127`) and a monotonic clock value when the attempt starts. | source.md:114 | Task 4 |
| INF-053 | Pass `started`, `finished` and `elapsed_ms` to all three `reduce_wave3` calls (fresh, resume, and the failed start from D4). | source.md:114 | Task 4 |
| INF-054 | The exit codes and the skill text must never be separated into two pull requests. | source.md:116 | Task 5 |
| INF-055 | Continue as for exit 0, say that the result is partial, and use only the `output_files` entries whose `status` is `success`. | source.md:118 | Task 1 |
| INF-056 | **Exit 0 does not promise a merged report.** Read `merged_path` in the contract. | source.md:119 | Task 5 |
| INF-057 | **Any other non-zero exit → STOP**; surface stderr verbatim. | source.md:120 | Task 5 |
| INF-058 | Line 43 then starts "On exit 0 or 3, `Read` ..." and is otherwise unchanged. | source.md:122 | Task 5 |
| INF-059 | add "**3** partial result (`swarm run` only)" to the list of codes. | source.md:122 | Task 3 |
| INF-060 | The wizard's own success check stays: it concerns a stub run, which must exit 0. | source.md:122 | Task 5 |
| INF-061 | With a custom status rule, the computed status decides the code, not a fixed count. | source.md:127 | no task matched |
| INF-062 | The table has exactly one entry for each `ResultStatus` value. | source.md:128 | Task 1 |
| INF-063 | The contract's times are filled, `finished` is not before `started`, and `elapsed_ms` is an integer of 0 or more. | source.md:130 | Task 4 |
| INF-064 | Reused-folder cases for codes 0, 3 and 1: with an older contract and marker file present, the code and the stderr line describe the current attempt only. | source.md:137 | Task 3 |
| INF-065 | For partial and failed runs, the order is contract, then state, then marker file. | source.md:139 | Task 1 |
| INF-066 | `test_battle_resume_20261120.py:188` and `:354` accept `(0, 1)`; add 3. | source.md:146 | Task 2 |
| INF-067 | Let them return successful workers; do not weaken the assertion. | source.md:147 | Task 1 |
| INF-068 | A refusal that leaves nothing: `test_commands_run.py:1052` (the `transport` case) and `test_e2e_user_guide.py:694`. | source.md:148 | Task 3 |
| INF-069 | D5 then confirms them. | source.md:148 | Task 1 |
| INF-070 | with the salvage switched off one worker keeps its parse error, so the run is partial (2 tests) | source.md:179 | Task 1 |
| INF-071 | The pull request text says "Refs #1765 (part 05)" and never a closing word. | source.md:188 | no task matched |
| INF-072 | No GitHub issue is created; a follow-up goes on a list in the pull request text. | source.md:188 | no task matched |
| INF-073 | A generated record of more than 1000 lines stays out of the commit and is listed with its sha256 in a `raw-records.md`, checked before the commit. | source.md:189 | Task 7 |
| INF-074 | Only the affected test files are run while building; the full test run happens once before the commit. | source.md:190 | no task matched |

Quotes longer than 160 characters are shortened here; the full text is in `artifacts/coverage-matrix.json`.

## Grounding Gaps

- Dropped citation: note F11 cited `src/superclaude/cli/swarm/commands.py:211-221` for 'the comment on the exit codes describes only 0 to 2 and goes out of date'. Those lines are the comment on the exit codes of the validate command (line 209 says so), which this work does not change. The citation is removed from the finding's row in this report; the other half of F11 (line 2854) holds.
- Incomplete statement in a kept finding: F5 named two exit-0 assertions in `tests/swarm/test_e2e_real_proxy.py` (369, 386); line 338 is a third. The orchestrator re-read lines 330 to 340 and confirms it.
- Hand mapping partly unsupported: INF-072 ('No GitHub issue is created; a follow-up goes on a list in the pull request text'). Plan line 193 gives a follow-up list for document passages and line 190 a follow-up for the script, but no plan line says that no GitHub issue is created. The plan orders no issue to be created either; the executor is bound by the coordinator's order for that. Recorded as a Note-level remark, no finding.
- The evidence checker ran no test and did not recompute the automatic match figure 0.8108.

## Deviations

None rendered: this is a pre-execution review (no completed work to classify). The findings table above is the full list.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 120` = 0.00

## Recommendations

### Recommendation R-001: Repair F1 in Tasks 1 and 3

- **File:** .dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-031152/TASK-WF-issue1765Part05S-20261226-031152.md
- **Change:** move the whole reused-folder test (the success case too) and the order test, with their failing run, into Task 1; Task 1's fail log names the reused-folder success case as passing beside the 3-of-3 case; add tests/swarm/test_done_sentinel.py to Task 1's pass list; the failed-start line tests stay in Task 3 and still fail first there; update plan lines 63, 64, 91, 104, 105 and 109 together.
- **Verifier:** the review of the repaired plan finds the finding resolved; re-Read of the changed lines.
- **Linked deviation(s):** none (finding F1)
- **Priority:** P0

### Recommendation R-002: Repair F2 in Task 1

- **File:** .dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-031152/TASK-WF-issue1765Part05S-20261226-031152.md
- **Change:** plan line 58 says that the guard at lines 89 to 90 lets SystemExit through and that the assertion is at line 91.
- **Verifier:** the review of the repaired plan finds the finding resolved; re-Read of the changed lines.
- **Linked deviation(s):** none (finding F2)
- **Priority:** P1

### Recommendation R-003: Repair F3 in Task 1

- **File:** .dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-031152/TASK-WF-issue1765Part05S-20261226-031152.md
- **Change:** plan line 56 also names the fake at lines 411 to 420.
- **Verifier:** the review of the repaired plan finds the finding resolved; re-Read of the changed lines.
- **Linked deviation(s):** none (finding F3)
- **Priority:** P1

### Recommendation R-004: Repair F4 in Task 6

- **File:** .dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-031152/TASK-WF-issue1765Part05S-20261226-031152.md
- **Change:** either the two edit lines also add 130, or line 178 says that the exit code table states all five codes and the two general lines state 0, 1, 2 and 3.
- **Verifier:** the review of the repaired plan finds the finding resolved; re-Read of the changed lines.
- **Linked deviation(s):** none (finding F4)
- **Priority:** P1

### Recommendation R-005: Repair F5 in Task 7

- **File:** .dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-031152/TASK-WF-issue1765Part05S-20261226-031152.md
- **Change:** line 190 says this instead, and the two tests go on the follow-up list (the script and those tests spend real tokens and are not run or changed here). Corrected by the evidence check: there are three such tests, not two: tests/swarm/test_e2e_real_proxy.py line 338 (the test from line 332 checks only the job record) also asserts exit 0 and would fail on a partial run. All three (338, 369, 386) go on the follow-up list. The exit-0 assertions at lines 247 and 419 belong to tests that already require every worker to succeed (lines 253 and 424).
- **Verifier:** the review of the repaired plan finds the finding resolved; re-Read of the changed lines.
- **Linked deviation(s):** none (finding F5)
- **Priority:** P1

### Recommendation R-006: Repair F6 in the Constraints (evidence line)

- **File:** .dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-031152/TASK-WF-issue1765Part05S-20261226-031152.md
- **Change:** plan line 24 says that each failing run uses pytest with -rA, whose PASSED lines appear in the short summary that is kept.
- **Verifier:** the review of the repaired plan finds the finding resolved; re-Read of the changed lines.
- **Linked deviation(s):** none (finding F6)
- **Priority:** P1

### Recommendation R-007: Repair F7 in Tasks 1 and 2

- **File:** .dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-031152/TASK-WF-issue1765Part05S-20261226-031152.md
- **Change:** one refused new run in a folder that holds an older result file, and one refused resume, each assert that the error output holds no status= text.
- **Verifier:** the review of the repaired plan finds the finding resolved; re-Read of the changed lines.
- **Linked deviation(s):** none (finding F7)
- **Priority:** P1

Notes F8 to F12 are recorded only. Corrected by the evidence check for note F8: this holds for the tests that replace the two names (plan lines 131 to 133); the real-clock test of plan line 134 replaces nothing and does fail today on the empty times, as the plan says. Corrected by the evidence check for note F11: only the description of the resume branch ('and exit 0', commands.py line 2854) goes out of date. The comment at commands.py lines 209 to 221 is headed as the exit codes of the validate command, which do not change, so it stays true; at most the new code for partial runs added below line 224 needs its own comment.

## Process notes

- This is review 1 of at most 4 for this plan.
- The orchestrator (the plan's author) wrote the merge plan from the judge's rulings; every merged finding goes against the author's own plan. The untried part of F6 (pytest -rA inside the evidence command) is named as untried in the finding.
- Reviewer 2 and one advocate were asked on the haiku alias and observed as gpt-6.1-sol; the panel had one slot fewer than its template (2 reviewers). The judge's self-report names a gateway tier, not a model; the session record says claude-opus-5-6.
- claude-opus-5-6 ran five times in this review: three blind calibrations, the fault-finder and the judge, chosen by the rule that these seats use a model class different from the reviewers.
- The judge made its two scoring passes in one session, so the second pass is not fully independent of the first. The base card was chosen by the first tiebreaker (debate points 3 to 2), the scores being 0.8067 and 0.7583.
- Helper replies were read from the helpers' saved records, because their completion notices did not arrive in this session.
- The times of the run log rows from wave 4 on are approximate (written at the end).

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Blocking (Decision): Task 3 says its reused-folder partial and failed tests and its order test fail before its change (plan lines 104 to 105, check at line 109). Task 1, which Task 3 depends on, already gives exit 3 or 1 and the error line for every dispatched run, and Task 3's code change touches only failed starts, so those tests pass when Task 3 starts and t3-fail.md cannot show them failing. The source allows a test that does not fail first only when its row says it already passes (source line 85); the rows for these tests do not (source lines 59 and 61). Repair: move the whole reused-folder test (the success case too) and the order test, with their failing run, into Task 1; Task 1's fail log names the reused-folder success case as passing beside the 3-of-3 case; add tests/swarm/test_done_sentinel.py to Task 1's pass list; the failed-start line tests stay in Task 3 and still fail first there; update plan lines 63, 64, 91, 104, 105 and 109 together.","refs":["C-001","INV-004","R1"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-031152/TASK-WF-issue1765Part05S-20261226-031152.md","line_start":104,"line_end":105},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-031152/TASK-WF-issue1765Part05S-20261226-031152.md","line_start":109,"line_end":109},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-031152/TASK-WF-issue1765Part05S-20261226-031152.md","line_start":41,"line_end":43},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-031152/TASK-WF-issue1765Part05S-20261226-031152.md","line_start":23,"line_end":23},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-031152/TASK-WF-issue1765Part05S-20261226-031152.md","line_start":63,"line_end":64},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-031152/source.md","line_start":85,"line_end":85},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-031152/source.md","line_start":59,"line_end":59},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-031152/source.md","line_start":61,"line_end":61}]}
{"id":"F2","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Medium: Task 1 names only a new expected exit code for tests/swarm/test_raw_retention.py (plan line 58). Lines 89 to 90 of that file re-raise result.exception, which is a SystemExit for any exit code other than 0, before the assertion at line 91 is reached (the plan says line 90). The three parse-error cases therefore keep failing until that guard lets SystemExit through. The pass list (plan line 64) can still be met, because Task 1 already edits this file and no plan sentence forbids the guard edit. Repair: plan line 58 says that the guard at lines 89 to 90 lets SystemExit through and that the assertion is at line 91.","refs":["U-001","INV-021","R4"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-031152/TASK-WF-issue1765Part05S-20261226-031152.md","line_start":58,"line_end":58},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-031152/TASK-WF-issue1765Part05S-20261226-031152.md","line_start":64,"line_end":64},{"role":"test","path":"tests/swarm/test_raw_retention.py","line_start":89,"line_end":91}]}
{"id":"F3","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Medium: plan line 56 says that once the fake dispatch at line 185 of tests/swarm/test_swarm_run_inputs.py returns successful workers, the test at line 428 keeps its assertion. That test (from line 393) installs its own fake dispatch at lines 411 to 420, which returns no workers, so its three exit-0 assertions at lines 428, 432 and 446 would get exit 1. Plan line 27 already says that a fake dispatch that returns no workers is changed to return successful ones, and Task 1 edits this file, so the pass list can be met. Repair: plan line 56 also names the fake at lines 411 to 420.","refs":["A-002","INV-009","R4"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-031152/TASK-WF-issue1765Part05S-20261226-031152.md","line_start":56,"line_end":56},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-031152/TASK-WF-issue1765Part05S-20261226-031152.md","line_start":27,"line_end":27},{"role":"test","path":"tests/swarm/test_swarm_run_inputs.py","line_start":411,"line_end":420},{"role":"test","path":"tests/swarm/test_swarm_run_inputs.py","line_start":428,"line_end":428},{"role":"test","path":"tests/swarm/test_swarm_run_inputs.py","line_start":432,"line_end":432},{"role":"test","path":"tests/swarm/test_swarm_run_inputs.py","line_start":446,"line_end":446}]}
{"id":"F4","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Medium: Task 6 adds only the code 3 to the two general exit-code lines (plan lines 172 and 174), which today list 0, 1 and 2 (docs/swarm/command-reference.md lines 7 to 8, docs/swarm/operator-runbook.md lines 28 to 29). Its acceptance line (plan line 178) requires the three edited passages to state the codes 0, 1, 2, 3 and 130, so following the edit lines alone does not meet it. Repair: either the two edit lines also add 130, or line 178 says that the exit code table states all five codes and the two general lines state 0, 1, 2 and 3.","refs":["U-002","R6"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-031152/TASK-WF-issue1765Part05S-20261226-031152.md","line_start":172,"line_end":172},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-031152/TASK-WF-issue1765Part05S-20261226-031152.md","line_start":174,"line_end":174},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-031152/TASK-WF-issue1765Part05S-20261226-031152.md","line_start":178,"line_end":178},{"role":"source","path":"docs/swarm/command-reference.md","line_start":7,"line_end":8},{"role":"source","path":"docs/swarm/operator-runbook.md","line_start":28,"line_end":29}]}
{"id":"F5","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Medium: plan line 190 orders the pull request notes to say that scripts/run_swarm_real_e2e.sh stops on exit 3. That script never sees the exit code of swarm run: its last line (73) only runs pytest on tests/swarm/test_e2e_real_proxy.py. What a partial run would break there are the two exit-0 assertions at lines 369 and 386 of that test file, which the measured list could not include because the module is skipped without proxy settings (line 81). Repair: line 190 says this instead, and the two tests go on the follow-up list (the script and those tests spend real tokens and are not run or changed here).","refs":["INV-001","R4"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-031152/TASK-WF-issue1765Part05S-20261226-031152.md","line_start":190,"line_end":190},{"role":"source","path":"scripts/run_swarm_real_e2e.sh","line_start":73,"line_end":73},{"role":"test","path":"tests/swarm/test_e2e_real_proxy.py","line_start":369,"line_end":369},{"role":"test","path":"tests/swarm/test_e2e_real_proxy.py","line_start":386,"line_end":386},{"role":"test","path":"tests/swarm/test_e2e_real_proxy.py","line_start":81,"line_end":81}]}
{"id":"F6","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Medium: the fail logs of Tasks 1, 2 and 3 must name the case that passes today (plan lines 63, 86 and 109). The evidence command of plan line 24 keeps only the header, the failures, the short summary and the result line of a pytest run (src/superclaude/cli/evidence/summarize.py lines 214 to 281), and the project's pytest options add nothing that lists passing tests (pyproject.toml lines 107 to 110), so a plain run does not name a passing case. Repair: plan line 24 says that each failing run uses pytest with -rA, whose PASSED lines appear in the short summary that is kept.","refs":["INV-002","R1"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-031152/TASK-WF-issue1765Part05S-20261226-031152.md","line_start":24,"line_end":24},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-031152/TASK-WF-issue1765Part05S-20261226-031152.md","line_start":63,"line_end":63},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-031152/TASK-WF-issue1765Part05S-20261226-031152.md","line_start":86,"line_end":86},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-031152/TASK-WF-issue1765Part05S-20261226-031152.md","line_start":109,"line_end":109},{"role":"source","path":"src/superclaude/cli/evidence/summarize.py","line_start":214,"line_end":281},{"role":"source","path":"pyproject.toml","line_start":107,"line_end":110}]}
{"id":"F7","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Medium: the plan says a refused run and a refused resume print no status= line (plan lines 66 and 88), and the source makes it an acceptance check that the error line never names a result file this attempt did not write (source line 48). No test proves it for refusals: tests/swarm/test_preflight.py never runs the command, tests/swarm/test_e2e_user_guide.py has no assertion on that text, and plan line 88 names no test. The behaviour is right as planned, because refusals keep their own exits. Repair: one refused new run in a folder that holds an older result file, and one refused resume, each assert that the error output holds no status= text.","refs":["INV-003"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-031152/TASK-WF-issue1765Part05S-20261226-031152.md","line_start":66,"line_end":66},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-031152/TASK-WF-issue1765Part05S-20261226-031152.md","line_start":88,"line_end":88},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-031152/source.md","line_start":48,"line_end":48}]}
{"id":"F8","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Note: Task 4 says its tests fail today because the times are empty (plan lines 129 to 135). The two names they replace, commands._utc_now_iso and commands._monotonic, do not exist before the change, so monkeypatch.setattr with its default setting raises AttributeError first. Repair: the tests replace the names with raising=False, or the plan states that reason for the failure.","refs":["U-003","INV-017","R1"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-031152/TASK-WF-issue1765Part05S-20261226-031152.md","line_start":129,"line_end":135}]}
{"id":"F9","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Note: no planned test checks the exact error line for a resume that mixes workers kept from the first attempt with newly run ones (plan line 77). The code counts both (src/superclaude/cli/swarm/commands.py lines 3246 to 3252), so the line would be right. Optional: the 2-of-3 resume case keeps one worker from the first run and adds one new success.","refs":["INV-005"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-031152/TASK-WF-issue1765Part05S-20261226-031152.md","line_start":77,"line_end":77},{"role":"source","path":"src/superclaude/cli/swarm/commands.py","line_start":3246,"line_end":3252}]}
{"id":"F10","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Note: plan line 98 says that a plain refusal 'wrote no result'. When the empty-model-list rule fails together with another rule, the first checks still write a result file by hand (src/superclaude/cli/swarm/preflight.py lines 2202 to 2205). The planned exit code and output stay right. Repair: reword line 98, and say in the pull request notes that this hand-written file has no times and no status= line.","refs":["INV-006"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-031152/TASK-WF-issue1765Part05S-20261226-031152.md","line_start":98,"line_end":98},{"role":"source","path":"src/superclaude/cli/swarm/preflight.py","line_start":2202,"line_end":2205}]}
{"id":"F11","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Note: two texts inside src/superclaude/cli/swarm/commands.py go out of date and no task names them: the comment on the exit codes at lines 211 to 221 describes only 0 to 2, and the description of the resume branch says 'and exit 0' at line 2854. Repair: Tasks 1 and 2 update them.","refs":["INV-007"],"citations":[{"role":"source","path":"src/superclaude/cli/swarm/commands.py","line_start":2854,"line_end":2854}]}
{"id":"F12","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Note: the table test of Task 1 must fail today because the new names do not exist (plan line 48). tests/swarm/test_commands_run.py imports from the commands module at the top (lines 43 to 49); adding the new names there would stop the whole file from loading, and no case could then be shown as passing in the fail log (plan line 63). Repair: the plan says that the new names are read inside the test function.","refs":["INV-008","R1"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-031152/TASK-WF-issue1765Part05S-20261226-031152.md","line_start":48,"line_end":48},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-031152/TASK-WF-issue1765Part05S-20261226-031152.md","line_start":63,"line_end":63},{"role":"test","path":"tests/swarm/test_commands_run.py","line_start":43,"line_end":49}]}
```
