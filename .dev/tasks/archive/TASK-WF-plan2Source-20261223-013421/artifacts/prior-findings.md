review: 2 of 4

(Persisted by the orchestrator from the re-reviewer's returned text. The evidence block of the reviewer is the `diff -w` file `diff-w.txt` in this folder; the reviewer's message with the evidence block was cut off by the harness and was not needed again. Candidate: .dev/tasks/to-do/TASK-WF-plan2Source-20261223-012043/TASK-WF-plan2Source-20261223-012043.md, sha256 c319052c0749e94acae92a428783814ef98b95df2264f6447bb55dad86ddc3ff; baseline: the archived plan of TASK-WF-plan2Source-20261223-004010; prior report: ../REPORT.md.)

## Prior blockers
- MF-01 resolved: `_models_totals` (decide_commands.py:159) now reads both row shapes; Tasks 25 and 26 say seconds excludes panel_s.
- MF-02 resolved: read_calls exists (calls.py:170); Task 9 owns it; evidence.py:378 is append_row, as the plan cites.
- MF-03 resolved: Run.__init__ (runner.py:460, resolved read at :483), keys_of (:508), ARM_RUNNERS (:803) exist; a test was added.
- MF-04 resolved for runs that end with a result: _decided (decision_commands.py:946) has no open-ask check; the event id stays unique; is_repeat counts only route answer.
- MF-05 open: the state key fixes READY/PARTIAL/EMPTY/BLOCKED, but the coordinator flow never records a timeout (see N2).
- MF-06 resolved: closeout.md lines 35, 42, 60 and 70 match; SKILL.md boundary at :102 and :111-113; the plugin file and the test file exist.
- MF-07 resolved: Tasks 12 and 29 end calibration with DECISION NEEDED; LR-5 and LR-7 include eval judge; Tasks 14 and 31 run score and report only.
- MF-08 resolved: make_run_id (decision_decide.py:179) feeds the folder (:264-265), the run_id check (:317) and the attempt (:370).

## New findings
- N1 Blocking (Decision), origin=changed: `route --timed-out` has no result, so pipeline falls back to standard and config to v0 (decide_commands.py:363-369; ledger doc :150). A timed-out quick or deep pair member lands on the wrong pipeline. shadow-record then says runs_pending, or --give-up writes failed. Fix: take pipeline and config from request.json. Affects Tasks 22 and 25; widens the old MF-09.
- N2 Blocking (Decision), repeat of MF-05, origin=changed: Task 28 calls only `shadow-record --give-up` (state failed, reason not_finished), never `route --timed-out`. route also refuses a closed ask with no result (decide_commands.py:354-355). So every timed-out shadow run is recorded as failed, against source.md:272 ("fails or times out is recorded with its state"). Affects Tasks 22, 25, 26 and 28.

## Follow-up candidates
- N3 Medium: calls is a frozen scorer module (freeze.py:63-65). Study 2's scorers hash will differ from study 1's, so "the same scorers" in Tasks 12 and 29 is not exact. Study 1 is safe: it runs from frozen copies.
- N4 Medium: test_closeout_command.py:159-176 needs the whole plugins sc-closeout-protocol skill tree to be a byte copy of src. Task 27 names only the command mirror, so that test fails.
- N5 Note: test_decision_decide_docs.py:43 pins 15 route tokens and :41 pins their order. The plan gives ask_closed no position.
- N6 Note: Constraints says live runs are three, then calls calibration a fourth.
- N7 Note: "no `answer`" (candidate :331) is unclear; route always writes the answer text (decide_commands.py:399, :427).
- N8 Note: the state list leaves out AWAITING_OWNER (Task 19).
- N9 Note: if the person answers between the two builds of a pair, the second member is recorded failed/not_finished, not answered_before_build.

## What I covered
- All 19 hunks and MF-01 to MF-08.
- The five brief points, checked by reading: decide_commands.py, decision_decide.py, decision_record.py, decision_commands.py:946-1019, runner.py:455-554, calls.py:1-200, evidence.py:350-396, freeze.py, closeout.md, SKILL.md, test_closeout_command.py, test_decision_decide_docs.py, decision-ledger.md:145-194.
- No command run, no file written.

verdict: FAIL

## Findings block

```findings-v1
{"prior": "MF-01", "status": "resolved"}
{"prior": "MF-02", "status": "resolved"}
{"prior": "MF-03", "status": "resolved"}
{"prior": "MF-04", "status": "resolved"}
{"prior": "MF-05", "status": "open"}
{"prior": "MF-06", "status": "resolved"}
{"prior": "MF-07", "status": "resolved"}
{"prior": "MF-08", "status": "resolved"}
{"id": "N1", "severity": "MAJOR", "blocking": true, "category": "contradiction", "anchor": "takes an optional flag `--timed-out` for a run folder that has no `result.json`", "refs": ["Task 22", "Task 25"], "claim": "With no result.json, route falls back to pipeline standard and config v0 (decide_commands.py:363-369), so a timed-out quick or deep pair member is recorded under the wrong pipeline and shadow-record reports runs_pending or failed for it.", "origin": "changed"}
{"id": "N2", "severity": "MAJOR", "blocking": true, "category": "missing-requirement", "anchor": "only when every pair member has a `decided` line or it has decided to give up (then with `--give-up`)", "refs": ["Task 22", "Task 25", "Task 28"], "claim": "The coordinator step never calls route --timed-out and route refuses a closed ask with no result, so every timed-out shadow run is recorded as failed/not_finished instead of with its timeout state (source.md:272).", "origin": "changed", "repeat_of": "1:MF-05"}
{"id": "N3", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "Task 9 extends `calls.read_calls` (and only that function's row handling)", "refs": ["Task 9", "Task 12", "Task 29"], "claim": "calls is a frozen scorer module (freeze.py:63-65), so study 2's scorers hash differs from study 1's and 'repeats study 1's frozen scorers' is no longer true byte for byte.", "origin": "changed"}
{"id": "N4", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "and the mirror `plugins/superclaude/commands/closeout.md`", "refs": ["Task 27"], "claim": "test_closeout_command.py:159-176 requires the whole plugins sc-closeout-protocol skill tree to be a byte copy of src; Task 27 edits SKILL.md and adds refs/shadow-results.md without naming that mirror, so the test fails.", "origin": "changed"}
{"id": "N5", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "which is added to `ROUTE_TOKENS` and to the ledger document tables so the existing equality test passes", "refs": ["Task 22"], "claim": "test_decision_decide_docs.py:43 pins 15 route tokens and line 41 pins their order, and the plan gives no check-order position for ask_closed.", "origin": "changed"}
{"id": "N6", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "calibration (`eval calibrate`) is a fourth owner-started step when a study needs it", "refs": ["Constraints"], "claim": "The sentence says live runs are three, then names a fourth owner-started step.", "origin": "changed"}
{"id": "N7", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "records two drafts with the reason `ask_closed` and no `answer`", "refs": ["Task 22"], "claim": "route always writes the answer text field (decide_commands.py:399, :427), so 'no answer' must mean no route answer.", "origin": "changed"}
{"id": "N8", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "`route` also writes the result's own `state` (READY, PARTIAL, EMPTY, BLOCKED)", "refs": ["Task 22", "Task 19"], "claim": "The state list leaves out AWAITING_OWNER, a run state of Task 19.", "origin": "changed"}
{"id": "N9", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "an ask answered before any build gets `runs: []` with reason `answered_before_build`", "refs": ["Task 25", "Task 28"], "claim": "A pair member refused not_open because the person answered between the two builds is recorded failed/not_finished instead of answered_before_build.", "origin": "changed"}
```
