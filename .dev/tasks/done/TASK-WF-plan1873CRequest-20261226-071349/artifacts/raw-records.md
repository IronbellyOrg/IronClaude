# Raw records kept out of git

Generated logs of more than 1,000 lines are not committed. They are listed here with their line count and sha256, as their capture summary gives them.

| File | Lines | sha256 | What it is |
|---|---|---|---|
| .dev/evidence/TASK-WF-plan1873CRequest-20261226-071349/t6-make-test-20261226T093442Z-6675a62f.log | 2,032 | 6675a62f2cffa1071c98f12cbf289d988727ad3ffecd7a1013611a83ca3ddf07 | full output of the first `make test` run of Task 6 (2026-12-26 08:18 to 09:34 UTC); summary in `t6-make-test.md` |
| .dev/evidence/TASK-WF-plan1873CRequest-20261226-071349/t6-make-test-2-20261226T105259Z-580f8aa5.log | 2,022 | 580f8aa5f9e48e1bd824e9e7a23dc7462681de0aaac4c7878cdf57a2e0512c56 | full output of the second `make test` run of Task 6 (2026-12-26 09:39 to 10:52 UTC); summary in `t6-make-test-2.md` |

The logs of `make lint` (200 lines) and `make verify-sync` (248 lines) are under the limit; their summaries are `t6-make-lint.md` and `t6-make-verify-sync.md`.

## The two runs of `make test`

Both runs were made on the same tree: HEAD c6977b1fd35b62ee72b5c94028dba50591541b1e (it holds commit 704c96b49) with the uncommitted change of this plan.

First run, kept as it is: `make test` did NOT pass (exit code 2; 1 failed, 54,713 passed, 93 skipped, 10 xfailed). The failing test was `tests/engine/test_worker.py::test_a_kill_before_the_final_state_commit_is_interrupted_on_the_next_tick` (line 325: the first module's status was None where "running" was expected). None of the nine session-settings tests failed. The executor changed nothing, stopped and reported to the coordinator.

The coordinator did not accept that failure (message msg_0bbbe7daedcc, repeated in msg_15839bf5df17) and ordered: the test alone three times, then, if it passes, one more full run on the same tree; "No failure: Task 6 is met by that run; record both runs, the first as it is". No Ruling line is written.

The test alone, three times: 3 of 3 passed (`t6-single-test.md`). The coordinator reports the same result on integration 311c111e6 in its own checkout.

Second run: `make test` passed (exit code 0; 54,714 passed, 93 skipped, 10 xfailed, no failure). By the coordinator's order the criterion "`make test` exits 0" is met by this run. The plan's words "each run once" are not met for `make test`: it was run twice, on the coordinator's order.
