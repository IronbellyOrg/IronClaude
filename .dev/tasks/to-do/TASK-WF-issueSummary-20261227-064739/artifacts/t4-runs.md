# Measured full runs

Commit `08d760979cd8e07215941a5aa211fa0d3218c3e6` plus the uncommitted change of this branch. 28 processors, shared machine.

**The serial comparison run was not made.** The coordinator ordered it skipped (message msg_e4f216a554f7, `/sc:decide` run 20261227T082756Z-1788-1969-1674). The issue's recorded serial times (73 to 93 minutes: 4,567 to 5,596 s) are from other commits, so the "same code state" criterion is not met.

## `make test`, first run (serial step held only the hook file)

- start 2026-12-27T07:43:38Z, load 53.49 at start, 44.15 at end
- elapsed 1196 s (parallel step 961.81 s, serial step 225.01 s)
- parallel: 55820 passed, 19 failed, 86 skipped, 10 xfailed; serial: 8 passed
- all 19 failures passed when rerun a few at a time (16 at first, the other 3 at load about 25)
- evidence: `./t4-parallel-2.md` (`./t4-parallel-1.md` was never finished: stopped seconds after start to remove a time limit)

## `make test`, final code (the gate run)

- start 2026-12-27T08:43:15Z, load 26.81 at start, 25.11 at end; no other full run active (coordinator's check)
- elapsed 1253 s (parallel step 808.45 s, serial step 437.92 s)
- parallel: 55730 passed, 3 failed, 86 skipped, 10 xfailed; serial: 113 passed, 1 failed
- evidence: `./t4-parallel-3.md`

Failed in this run, and all 4 passed when rerun together on their own:

- `tests/sweep/test_cli_contract.py::test_a_failing_json_publish_is_one_stderr_line_and_changes_nothing_else`
- `tests/skills/test_api_error_recovery_run.py::test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_message`
- `tests/review/test_review_handoff_eval_runner.py::test_at_most_three_calls_run_at_once`
- `tests/hooks/test_launch_level_guard_speed.py::test_speed_large_commands[backslash-lines-64KB]` (serial step)

## Files added to the serial step

- `tests/engine/test_worker.py`: two kill-timing tests failed under parallel load.
- `tests/hooks/test_launch_level_guard_speed.py`: a wall-clock limit of 3.5 s; it can also fail serially on a loaded machine.

Other files that failed under load stay in the parallel step: `make test` can still fail on timing on a busy machine.

## Code state and errors (both runs: 0 errors)

Final run (hashes recorded just before it):

```
08d760979cd8e07215941a5aa211fa0d3218c3e6
diff f080392f6665b4157f85490a26e8e27738dccb9be4a2af1364c4c9b905f1248b
newtest 1a1572b72f25a5fb077eef43f9793709af0726cea0e0dc2313d2f90e9a853d4d
```

The first run measured the change before the two files were added to `SERIAL_TESTS`.

## Comparison with the hosted shards

**This is a comparison with hosted shard results. It is not a full local serial run**, and it is not a one-process run either: each of the 13 shards used 4 parallel workers. Only `tests/cli/test_verify_sync_hooks.py`, which the shards leave out, ran alone (the hosted lint job). Ordered by the coordinator (a `/sc:decide` pick, not an owner ruling). No elapsed time is comparable.

Hosted run 52090415707, head `f3e8c5e063`, merged into `integration` at `d4036b5905`; Python 3.10. Local: the gate run above (`08d760979c` plus the change, the same content as later commit `e9ca4dee5d` for source, matched by the hashes above); Python 3.12.

| | passed | failed | skipped | xfailed | total |
|---|---|---|---|---|---|
| Local `make test` | 55843 | 4 | 86 | 10 | 55943 |
| Hosted shards | 55829 | 0 | 142 | 10 | 55981 |
| Hosted file run alone | 8 | 0 | 0 | 0 | 8 |
| Hosted together | 55837 | 0 | 142 | 10 | 55989 |

The code differs in two ways: the hosted run holds 10 merged pull requests that the local run did not, and the new test file was reformatted.

**Total: +46 hosted, fully explained.** All 46 are in test files changed by those merges: `test_install_keep.py` +18, `test_coordinator_startup_contract.py` +7, `test_worker_contract.py` +7, `test_coordinator_protocol.py` +6, `test_implement_launch_alias.py` +3, `test_release_testing_step_files.py` +3, `test_api_error_recovery_run.py` +1, `test_issue_estimate_claim_wiring.py` +1. Every other file has the same number of tests. (Some ids differ in text only: user ids, signal names between Python versions, and hosted secret masking.)

**Passed and failed:** hosted passed is 6 lower than local passed (10 lower if the 4 local failures, which passed on rerun, are counted as passes). That is the 46 new tests minus the 56 extra hosted skips.

**Skipped: +56 hosted.** 57 tests skipped hosted did not skip locally (rerun here: 56 passed; 1, the real-CLI API error test, failed on a folder trust prompt): `test_conflicts_core.py` 26, `troubleshoot/backtest` 12, `test_install_retired_files.py` 6, `test_propose.py` 6, `cli/eval` 3, `test_decide_permissions.py` 2, `test_workflow_archive.py` 1, `test_api_error_recovery_run.py` 1. Their hosted skip reasons were not checked one by one. **1 local skip is not identified** (the local log records no skip names), which gives 57 - 1 = 56.

Evidence (untracked, on this machine): `.dev/issues/1969/hosted/`.
