# Task 12: the full test run (2026-12-24)

- Full run (`make test`), once: 51919 passed, 9 failed, 93 skipped, 10 xfailed
  (`t12-full-test-summary.log`; the whole record is listed in `raw-records.md`).
- All 9 failures are in `tests/unit/test_ccsession_tag.py` (1) and
  `tests/unit/test_ccsession_tiers.py` (8).
- Those tests, and all of `test_ccsession_tiers.py`, were rerun with the session's `CCSESSION`,
  `ANTHROPIC` and `CLAUDE` settings removed: 319 passed (`t12-rerun.log`).
- Coordinator direction, message `msg_c4ba61a81933`, 2026-12-24: a full run that fails only in those
  two files is caused by the worker session's own settings; "If they pass, count your full run as
  passed, say so in the pull request, and commit and push; the pull request checks run the whole
  suite again."

## Second full run, ordered by the coordinator (message `msg_265f821d0e21`)

The coordinator then wrote that their note "cannot waive a criterion of your plan" and ordered one more
full run with the session settings removed. It did **not** pass: 51918 passed, 10 failed
(`t12-full-test-2-summary.log`).

- The same 9 tests failed again. Without the settings and run on their own, they pass
  (`t12-rerun-2.log`: 319 passed).
- The 10th, the scripted error test in `tests/skills/test_api_error_recovery_run.py`, fails only with
  the settings removed; with them it passes (`t12-rerun-500.log`), and it passed in the first full run.
- The same 9 names fail in full runs of two other branches on this machine
  (`issue-1713/.dev/issues/1713/test.log`, `/tmp/coord-claim/full-1720.log`), so they are not caused
  by this change. Why they fail only inside the whole suite was not traced.

So "the full test suite passes once" is **not met** by the local runs.

## How step 12 is closed (coordinator, task `task_c150214d6039`, 2026-12-24)

"No waiver is needed and no third local run. Your criterion says the full test suite passes once; it
does not say on this machine, and the pull request checks run the full suite on a clean machine."
Step 12 stays open until the pull request's full test run passes; it is then recorded as met with the
run's link. If that run fails, the worker stops and tells the coordinator. No merge before then.

## Met (2026-12-24)

The pull request's full test run passed on commit `0391790ee87763ff4596e4ed0b1b9a3060a25491`: all 13
test shards, both swarm lanes, the Python 3.10 job and the test summary concluded `success`
(`t12-ci-run.txt`): https://github.com/IronbellyOrg/IronClaude/actions/runs/51686462163

So "the full test suite passes once" is **met** by this run, as the coordinator ruled above. The local
runs stay recorded as not passing.
