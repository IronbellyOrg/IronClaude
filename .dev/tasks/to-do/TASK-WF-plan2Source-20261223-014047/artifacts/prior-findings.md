review: 3 of 4

(Persisted by the orchestrator from the re-reviewer's returned text in three messages: the evidence block and the status of N1 and N2, then the follow-up items, then the verdict and the findings block. The evidence block is the `diff -w` file `diff-w.txt` in this folder. Candidate: .dev/tasks/to-do/TASK-WF-plan2Source-20261223-013421/TASK-WF-plan2Source-20261223-013421.md, sha256 58810cb65ee8ea64db06541ad22a19a8792b29f1d142be661c20b1595ecd1b2a; baseline: the archived plan of TASK-WF-plan2Source-20261223-012043; prior report: ../rereview-1/REPORT.md.)

## Status of the prior blockers

N1 resolved. `route` already reads `request.json` first (decide_commands.py:356) and it carries `config` (decision_decide.py:235); Task 22 maps `standard`, `deep` and `quick-*` to the pipeline names of `decision_record.PIPELINES` (decision_record.py:60); the new test at plan line 334 pins it including the `already_decided` follow-up.

N2 resolved. `timed_out` is an allowed `decided` status (decision_record.py:61, :295). Task 22 lets `route --timed-out` through for a closed ask with no `result.json` as a draft (plan line 332 tests it); Task 28 calls `route --timed-out` before `shadow-record` (line 410 pins the order); Task 25 maps status `timed_out` to state `timeout` and limits `--give-up` to a never-built member (`not_built`). `_decided` (decision_commands.py:946) does no open-ask check. The flow meets source.md:272.

## New findings

No new blocking finding.

## Follow-up candidates

- P1 Medium (changed, written MINOR in the block): Task 25 does not say where `shadow-record` looks for a run folder (`build --out-root` can move it; default `.dev/decide`, decide_commands.py:39); its test at plan line 373 checks only the never-built case.
- P2 Medium (changed): `ask_closed` has no place in the check order; `_rule` returns `no_result` first (decision_decide.py:378), so the new test at plan line 332 needs a slot.
- P3 Medium (unchanged): Task 9 does not cover the decide arm's cost. The eval's row and the pipeline's rows share `out/models.jsonl` (runner.py:380, :567); `read_cell` counts tokens and seconds only from rows matched to run-state units (score.py:459-492), so a decide cell's cost leaves out the pipeline's panel calls; the eval sums 2 token counters, Task 22's ledger sums 4; Task 9 does not say how a pipeline row gets an allowed `role` (calls.py:56).
- P4 Medium (unchanged): test_decision_decide_docs.py:43 pins 15 route tokens, Task 22 makes 17, and that file is not in its list of tests to edit.
- P5 Note (changed): what `route --timed-out` does on a folder that already has `result.json` is not stated.
- P6 Note (unchanged): Task 25's "(an older line)" is incomplete; the N2 sentence covers the gap.

## What I covered

All 7 changed parts of the diff plus N1 and N2. Code read: decide_commands.py, decision_decide.py, decision_record.py, decision_commands.py:930-1024, test_decision_decide_docs.py, calls.py, score.py:370-507, runner.py:370-660, source.md:272. No command run, no file written.

verdict: PASS

scoped PASS: changed lines + prior blockers; 1 critical or major finding(s) deferred, demoted or withdrawn

## Findings block

```findings-v1
{"prior": "N1", "status": "resolved"}
{"prior": "N2", "status": "resolved"}
{"id": "P1", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "that has no run folder at all (it was never built)", "refs": ["Task 25"], "claim": "No folder location given; any-missing as not_built passes.", "origin": "changed"}
{"id": "P2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "reason `ask_closed` and the status `timed_out`, never a route `answer` (N2)", "refs": ["Task 22"], "claim": "ask_closed has no order slot; no_result fires first.", "origin": "changed"}
{"id": "P3", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "Task 9 extends `calls.read_calls`", "refs": ["Task 9"], "claim": "score counts only run-state rows; panel cost is dropped.", "origin": "unchanged"}
{"id": "P4", "severity": "MINOR", "blocking": false, "category": "unpassable-check", "anchor": "keeps the document and `ROUTE_TOKENS` and `BUILD_REFUSALS` equal", "refs": ["Task 22"], "claim": "Docs test pins 15 tokens; Task 22 makes 17.", "origin": "unchanged"}
{"id": "P5", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "takes an optional flag `--timed-out`", "refs": ["Task 22"], "claim": "--timed-out with result.json present is unstated.", "origin": "changed"}
{"id": "P6", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "when the key is absent (an older line), from its status", "refs": ["Task 25"], "claim": "New timed-out lines also lack state; covered by N2.", "origin": "unchanged"}
```
