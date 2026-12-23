# Revision 2 log

- old package: TASK-WF-designSpecR1-20261222-204658
- new package: TASK-WF-designSpecR1-20261222-213126
- old plan sha256: 243a97848277498f451c02371fd12cbe0908f71e28151c5bff90e1b614c169bb
- review report: .dev/reflect/pre-TASK-WF-designSpecR1-20261222-204658-20261222205009/REPORT.md
- finding_counts: {"blocking": 11, "label_high": 0, "medium": 5, "note": 4}

## Fix map

## Fix map

```fixmap-v1
{"id": "M-01", "action": "applied", "reason": "Task 18 body now runs `check --files` over `./artifacts/`, converts uncited files with `capture --from`, lists cited refusals and ends `partial`, and keeps `--range` as a separate post-commit check; the third acceptance line was rewritten to match and keeps the hook-not-installed alternative."}
{"id": "M-02", "action": "applied", "reason": "Task 8 body now makes `backup` an optional fifth cleanup key, naming the key set (line 103), validator (line 219), constructor (line 382) and writable-key list (lines 467 to 470), with absent meaning `pending` and old four-key records still valid; the `handoff-mark --set cleanup.backup=pending` acceptance line now covers the write, the read-back and an old four-key record."}
{"id": "M-03", "action": "applied", "reason": "Task 12 body says the `argv:` to `raw:` header block after the start-sha line is not compared with the template; the Task 12 saved-prompt acceptance line adds a test over a real `capture --kind prompt` output; the Task 5 `prompt` summarizer sentence defines that header block as non-template text."}
{"id": "M-04", "action": "applied", "reason": "Task 4 body adds that the sanitized raw copy is durable before any summary is written, with a failure-injection acceptance bullet (after staging, after the raw rename); the Task 6 `capture` sentence writes the summary to a temp file beside `--out` and swaps it in with `os.replace` after the raw copy is durable, and the first Task 6 acceptance line gains swap failure-injection cases."}
{"id": "M-05", "action": "applied", "reason": "Task 6 body defines `--keep-first <n>` (first n existing lines of `--out` before the header) and an unknown `--kind` exiting 2; a new Task 6 acceptance bullet gives one `tests/evidence/test_capture.py` case for each."}
{"id": "M-06", "action": "applied", "reason": "Task 1 stop sentence adds that a derived limit would not refuse the raw fixtures, naming the 5,241-line `review-input-T3-A2.md`, the 2,000-line `t3-lc1.md` and the 70,000-line PASSED file and saying `review-input-*.md` is not reclassified; a new Task 1 acceptance bullet tests the stop."}
{"id": "M-07", "action": "applied", "reason": "Task 4 identity sentence now requires equal bytes and equal execution facts (argv, exit code, result) for reuse and stops with `E-EVIDENCE-CONFLICT` on any difference; the Task 4 reuse acceptance line adds same bytes with a different exit code."}
{"id": "M-08", "action": "applied", "reason": "Task 5 body adds the rule that exit zero never makes failing, unrecognized or incomplete output `pass` and that incomplete diagnostics are never launch-success evidence; a new Task 5 acceptance bullet tests exit-zero failing output, unrecognized output and rejection of incomplete diagnostics."}
{"id": "M-09", "action": "applied", "reason": "A new Task 5 acceptance bullet requires streaming with at most 64 MiB on a generated 50 MB log; a new Task 6 acceptance bullet requires `check --staged` under 2 s on 200 files and `--range` under 15 s on 50 commits; both record the measurements in `./artifacts/` and stop and report instead of loosening a bound."}
{"id": "M-10", "action": "applied", "reason": "Task 5 body gives the `review` rule (report whole within the cap, with verdict and `path:line` findings) and the `transcript` rule (first and last 30 lines, every `error|fail|refused` line in any case, the result line); a new Task 5 acceptance bullet adds one generated-fixture test file for each."}
{"id": "M-11", "action": "applied", "reason": "Task 2 body writes the red test `tests/vcs/test_stage_plan_bulky_evidence.py`, records its base-commit failure in `./artifacts/` and gives it a strict expected-failure mark; a new Task 2 acceptance bullet checks this; the first Task 13 acceptance line now reuses that test and removes the mark instead of writing the test."}
```
