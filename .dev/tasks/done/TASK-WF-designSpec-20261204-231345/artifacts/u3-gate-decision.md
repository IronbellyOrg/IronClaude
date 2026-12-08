# U3 gate decision (Task 17, issue 1142)

Decision: **deferred**

Reason: the capture the gate reads was not taken. Source section 5.6 allows U3 to start only if the `paid-test:` prefix survives in `terminal.title` in both the `at-ask` and the `at-end` `worker-show` files and capture (b) (`sweep run --run <R>`) shows a person-visible Run-R row. Those captures are made by case C4, and C4 did not run: the suite stopped after C1 and C2 failed (the failed-case cap `MAX_FAILED_CASES = 2` of `tests/paid/budget.py`), so C3 to C6 were skipped (`./artifacts/t17-paid-run.log:14-17`). Per section 5.6 and Task 17, a failed or incomplete capture means "deferred", never "not reproduced".

Capture paths: none exist. `./artifacts/evidence/` holds only `C0.json`, `C1.json`, `C2.json`, `overlay-hashes.json`, `screens/` and `transcripts/`; it holds no `worker-show` file and no sweep capture.

`SUPPRESSED` entries: none (no capture (b) to read them from). Tasks 18 to 21 start only if this decision becomes "go", which needs a capture that was not taken.

What the run did show, so the next step can be chosen (details in `./artifacts/rerun-report.md`): C0 passed; C1 and C2 failed because the coordinator never read their relay messages while the ledger said `delivered`. The coordinator made one `check` call, then opened its own question menu and made no further call. This is a finding for the U1 brief and harness, and the single paid rerun is spent: it is not repeated here.
