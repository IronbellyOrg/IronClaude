# Revision 5 log

- old package: TASK-WF-plan2Source-20261223-004010
- new package: TASK-WF-plan2Source-20261223-012043
- old plan sha256: dbc977d9dc1cea5892d06a88463adde2dfb2524de1ca778d361dfdab2cbce0e5
- review report: .dev/reflect/pre-TASK-WF-plan2Source-20261223-004010-20261223004648/REPORT.md
- finding_counts: {"blocking": 8, "label_high": 0, "medium": 6, "note": 5}

## Fix map

## Fix map

```fixmap-v1
{"id": "MF-01", "action": "applied", "reason": "Task 22 got the `_models_totals` change (line 159 onward) and the acceptance bullet with counters 10, 20, 30, 40 and `wall_s` 2.5 giving tokens 100 and seconds 2.5; Tasks 25 and 26 got the clause that ledger seconds excludes `timings.panel_s`."}
{"id": "MF-02", "action": "applied", "reason": "Task 9 got the `calls.read_calls` extension sentence and a one-arm-cell scoring test bullet, the Constraints single-writer sentence now lists `calls.py`, and Tasks 14 and 31 sum only the pipeline's `decide-models/1` rows, never the supervisor row at `evidence.py` line 378."}
{"id": "MF-03", "action": "applied", "reason": "Task 9's \"only edit to that file\" parenthetical is replaced by the `Run.__init__` and `keys_of` edits plus the dispatch entry, `runner.py` is added to the single-writer sentence, and a new bullet tests that `eval run` opens a study with a direct arm."}
{"id": "MF-04", "action": "applied", "reason": "Task 22 got the `ask_closed` token for a draft on a closed ask (`build` still refuses `not_open`) with an answer-first test; Task 25 got `runs_pending`, `--give-up` and `answered_before_build` with a test bullet; Task 28 calls `shadow-record` only when every pair member has a `decided` line or it gives up."}
{"id": "MF-05", "action": "applied", "reason": "Task 22 got the optional `state` key on the `decided` line and the `--timed-out` flag with a test bullet; Task 25 now reads `state` from that key and falls back to the status, with a bullet testing PARTIAL, EMPTY, BLOCKED and timed-out through the route-to-recorder chain."}
{"id": "MF-06", "action": "applied", "reason": "Task 27 names the amended lines 35, 42, 60 and 70 of `closeout.md`, the SKILL.md boundary text, the plugin mirror and `tests/commands/test_closeout_command.py`, and has two new acceptance bullets for the `--no-pr --issue` intake and the unchanged \"Will Not\" list."}
{"id": "MF-07", "action": "applied", "reason": "Tasks 12 and 29 end the `eval calibrate` branch with one owner-start `DECISION NEEDED:` line, Tasks 13 and 30 put `eval judge` in the owner's ready command, Tasks 14 and 31 check the judge outputs and run only `eval score` and `eval report`, and the Constraints live-run sentence is adjusted (with LR-6 noted as having nothing to judge)."}
{"id": "MF-08", "action": "applied", "reason": "Task 22 now builds the run id as `<UTC stamp>-<code>-<depth>` in `make_run_id` with a fixed-clock two-folder test bullet, and Task 28 says the two builds of a pair use that naming."}
```
