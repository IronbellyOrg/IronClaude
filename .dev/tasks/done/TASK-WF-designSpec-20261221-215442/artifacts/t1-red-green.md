# Task 1 red-green record: real-sweep quiet-tick and workspace one-wake tests

Date of the runs: 2026-12-21. Every command ran from `/home/coder/workspaces/worktrees/IronClaude/issue-1347-2`
with `PYTHONDONTWRITEBYTECODE=1` and `-p no:cacheprovider`.

New tests (all six pass on the unchanged source; none needed a source change):

| # | Test | File |
|---|---|---|
| 1 | `test_a_quiet_tick_ends_success_and_moves_the_complete_scan_stamp` | `tests/engine/test_quiet_tick.py` |
| 2 | `test_a_publication_just_under_1800_seconds_old_is_quiet_and_exactly_1800_is_not` | `tests/engine/test_quiet_tick.py` |
| 3 | `test_a_quiet_tick_whose_report_is_gone_publishes_a_new_pair` | `tests/engine/test_quiet_tick.py` |
| 4 | `test_a_tick_with_incomplete_coverage_ends_degraded_and_keeps_the_stamp_even_when_quiet` | `tests/engine/test_quiet_tick.py` |
| 5 | `test_a_quiet_tick_whose_latest_file_cannot_be_written_ends_degraded_and_keeps_the_stamp` | `tests/engine/test_quiet_tick.py` |
| 6 | `test_a_workspace_tick_wakes_only_the_project_with_a_coordinator_run` | `tests/engine/test_workspace.py` |

Tests 1, 3, 4, 5 run the REAL sweep module (`superclaude.cli.sweep.module:SPEC`) through the real
`run_tick` and a real worker process, against a real `git init` checkout, a fake Orca executable
(answers only the three sweep reads with an empty Run, logs every argv) and a Run ledger naming that
Run. Test 2 uses the worker's own `run_attempt` with a pinned clock (the worker process reads the host
clock, so exactly 1800 s cannot be set through `run_tick`). Test 6 runs the real `run_workspace`, the
real `run_tick` and the real `coord_watch` module with the stand-in sweep of `fake_modules`.
A fixture check shows that no `claude`, `codex`, `orca` or `orca-ide` shim ran and that every Orca argv
is an allowed read (`probes.check_orca_argv`).

## Why a mutation and not a "before" run

All six tests pin behaviour that already exists in the code (the quiet branch, the 1800 s limit, the
reason tokens, the one-wake rule). There is no earlier code state in which they fail, so the red run of
each is a temporary change to the code, made and reverted by `/tmp/t1-mutations.sh` and
`/tmp/t1-mutation-ws.sh` (kept out of the checkout; each restores the file from a copy on exit and
prints `git diff` of it afterwards).

## Red runs (temporary mutation, then the failing test)

Command of each run: `uv run pytest tests/engine/test_quiet_tick.py -q -p no:cacheprovider -k "<selector>"`
(M1 to M5) or `... tests/engine/test_workspace.py ... -k wakes_only` (W1). Exit code of pytest is shown.

| Mutation | File changed | Change | Tests that fail (exit 1) | Key line |
|---|---|---|---|---|
| M1: a quiet tick publishes a pair | `src/superclaude/cli/sweep/module.py` | `QUIET_MAX_AGE_S = 1800` to `= 0` | tests 1, 2, 4, 5 | test 1: `AssertionError: assert ['20261221-22...234-sweep.md'] == ['20261221-22...232-sweep.md']` (a second pair appeared) |
| M2: exactly 1800 s counts as quiet | same | `QUIET_MAX_AGE_S = 1801` | test 2 | `AssertionError: assert ('success' == 'success'` (the pair count after 1800 s stayed at 2, not 4) |
| M2b: 1799 s no longer quiet | same | `QUIET_MAX_AGE_S = 1799` | test 2 | `AssertionError: assert ('success' == 'success'` (a new pair at 1799 s) |
| M3: the report file is not checked | same | `return report if report.is_file() else None` to `return report` | test 3 | `AssertionError: assert False` (latest.json named a report that is gone) |
| M4: incomplete coverage gives no reason | same | `elif complete is not True:` to `elif False:` | test 4 | `AssertionError: assert ('success', None) == ('degraded', ...e_incomplete')` |
| M5: a quiet tick ignores a failed latest write | same | in `quiet_step`, `latest_written = False` to `= True` | test 5 | `AssertionError: assert ('success', None) == ('degraded', ..._not_written')` |
| W1: every project finds a coordinator Run (the workspace tick would send for both projects) | `src/superclaude/cli/coord_watch/target.py` | `return repo_name_from_origin(proc.stdout)` to `return "IronClaude", ""` | test 6 | `AssertionError: assert ('success', None) == ('degraded', 'run_mismatch')` (project `other` no longer ends `run_mismatch`) |

Raw output of the two scripts (unedited):

```
-QUIET_MAX_AGE_S = 1800  # a quiet tick stops being quiet when the last pair is this old
+QUIET_MAX_AGE_S = 0  # a quiet tick stops being quiet when the last pair is this old
=== M1 QUIET_MAX_AGE_S=0 (a quiet tick publishes a pair)
E   AssertionError: assert ['20261221-22...234-sweep.md'] == ['20261221-22...232-sweep.md']
E   AssertionError: assert ('success' == 'success'
E   AssertionError: assert (4 == 4 and ['20261221-22...237-sweep.md'] == ['20261221-22...236-sweep.md']
E   AssertionError: assert ['20261221-22...239-sweep.md'] == ['20261221-22...237-sweep.md']
FAILED tests/engine/test_quiet_tick.py::test_a_quiet_tick_ends_success_and_moves_the_complete_scan_stamp
FAILED tests/engine/test_quiet_tick.py::test_a_publication_just_under_1800_seconds_old_is_quiet_and_exactly_1800_is_not
FAILED tests/engine/test_quiet_tick.py::test_a_tick_with_incomplete_coverage_ends_degraded_and_keeps_the_stamp_even_when_quiet
FAILED tests/engine/test_quiet_tick.py::test_a_quiet_tick_whose_latest_file_cannot_be_written_ends_degraded_and_keeps_the_stamp
exit=1
-QUIET_MAX_AGE_S = 1800  # a quiet tick stops being quiet when the last pair is this old
+QUIET_MAX_AGE_S = 1801  # a quiet tick stops being quiet when the last pair is this old
=== M2 QUIET_MAX_AGE_S=1801 (exactly 1800 s still quiet)
E   AssertionError: assert ('success' == 'success'
FAILED tests/engine/test_quiet_tick.py::test_a_publication_just_under_1800_seconds_old_is_quiet_and_exactly_1800_is_not
======================= 1 failed, 16 deselected in 1.62s =======================
exit=1
-QUIET_MAX_AGE_S = 1800  # a quiet tick stops being quiet when the last pair is this old
+QUIET_MAX_AGE_S = 1799  # a quiet tick stops being quiet when the last pair is this old
=== M2b QUIET_MAX_AGE_S=1799 (1799 s no longer quiet)
E   AssertionError: assert ('success' == 'success'
FAILED tests/engine/test_quiet_tick.py::test_a_publication_just_under_1800_seconds_old_is_quiet_and_exactly_1800_is_not
======================= 1 failed, 16 deselected in 1.59s =======================
exit=1
-    return report if report.is_file() else None
+    return report
=== M3 report existence not checked
E   AssertionError: assert False
FAILED tests/engine/test_quiet_tick.py::test_a_quiet_tick_whose_report_is_gone_publishes_a_new_pair
======================= 1 failed, 16 deselected in 3.45s =======================
exit=1
-        elif complete is not True:
+        elif False:
=== M4 incomplete coverage gives no reason
E   AssertionError: assert ('success', None) == ('degraded', ...e_incomplete')
FAILED tests/engine/test_quiet_tick.py::test_a_tick_with_incomplete_coverage_ends_degraded_and_keeps_the_stamp_even_when_quiet
======================= 1 failed, 16 deselected in 3.96s =======================
exit=1
-            latest_written = False
+            latest_written = True
=== M5 quiet tick ignores a failed latest write
E   AssertionError: assert ('success', None) == ('degraded', ..._not_written')
FAILED tests/engine/test_quiet_tick.py::test_a_quiet_tick_whose_latest_file_cannot_be_written_ends_degraded_and_keeps_the_stamp
======================= 1 failed, 16 deselected in 3.43s =======================
exit=1
--- after restore: diff of the module file follows (empty = clean)
--- end
-    return repo_name_from_origin(proc.stdout)
+    return "IronClaude", ""
=== W1 every project finds the coordinator Run (the workspace tick sends to both)
E   AssertionError: assert ('success', None) == ('degraded', 'run_mismatch')
FAILED tests/engine/test_workspace.py::test_a_workspace_tick_wakes_only_the_project_with_a_coordinator_run
======================= 1 failed, 28 deselected in 2.56s =======================
exit=1
--- after restore: diff of the target file follows (empty = clean)
--- end
```

Reading of the raw output: the lines starting `-`/`+` are the temporary change (from `git diff -U0`); the
`E` lines are the assertion that failed; `exit=1` is the pytest exit code; the empty output between
`--- after restore ...` and `--- end` shows `git diff` of the mutated file is empty, so every mutation was
reverted completely. At the end `git diff --stat` lists only `tests/engine/test_quiet_tick.py` and
`tests/engine/test_workspace.py`.

## Green runs (after reverting, on the unchanged source)

- `uv run pytest tests/engine/test_quiet_tick.py tests/engine/test_workspace.py -q -p no:cacheprovider`:
  `46 passed in 34.18s`, exit 0 (run again after the last revert). The same command before the final
  comment-only tidy of the tests gave `46 passed in 36.88s`, exit 0. The baseline before any change was
  `40 passed in 24.60s`, exit 0 (so 6 tests were added).
- The two guard tests of the acceptance list:
  `uv run pytest "tests/engine/test_quiet_tick.py::test_every_process_the_ticks_start_is_the_allowed_send_and_none_is_a_model" "tests/engine/test_quiet_tick.py::test_a_host_whose_scans_never_complete_shows_not_seeded_and_never_looks_healthy" -q -p no:cacheprovider`:
  `2 passed in 3.76s`, exit 0.
- `uv run pytest tests/engine -q -p no:cacheprovider`: `567 passed in 77.58s`, exit 0.
- `uv run ruff format --check` and `uv run ruff check` on the two test files: `2 files already formatted`,
  `All checks passed!`, exit 0.

## Notes

- Tests 1, 3, 4, 5 sleep 1.1 s between ticks because `last_complete_scan_at` and a report pair are named by the
  second.
- The fixture of tests 1 to 5 removes `ORCA_AGENT_SESSION_ID` and `ORCA_TERMINAL_HANDLE` from the test
  environment so the real sweep takes the Run ledger (as a cron tick does); Task 2 will make the engine drop them itself.
