# Pull request notes: issue 1763, part 06 (the command tests run, can fail, and clean up after themselves)

Refs IronbellyOrg/IronClaude#1763 (part 06)

Only six test files change; nothing under `src/` or `docs/` changes. Evidence files named below are in this folder.

## The six audit findings

- C-1044 (two copies of the helper that starts the program; a missing program made two whole test files fail at collection): one fixture `run_eval_cli` in `tests/cli/eval/conftest.py`; both copies and the module-level lookup are removed. Commit: `<filled at the pull request step>`.
- C-1045 (exit codes 1 and 3 were never tested): `test_exit_code_1_failing_run` and `test_exit_code_3_interrupted_run` run `eval run` inside the test process with a substitute executor. Commit: `<filled at the pull request step>`.
- C-1046 (the disk budget test never ran and could not have worked): `test_cli_emits_retention_advice_on_disk_budget_breach` runs in the test process and writes into the run folder. Commit: `<filled at the pull request step>`.
- C-1089 (dead guards that waited for task T04.10, in five files): removed from `test_exit_codes.py`, `test_retention_policy.py`, `test_no_pty_exclusion.py`, `test_single_command.py` and `test_no_mcp_skip.py`. Commit: `<filled at the pull request step>`.
- C-1036 (the `--no-mcp` test could not see the missing feature): `test_eval_run_no_mcp_skips_mcp_evals_end_to_end` is a strict expected failure. The feature itself is C-0421: out of scope for this run, stays recorded in issue 1703. Commit: `<filled at the pull request step>`.
- C-1049 (the smoke test left a folder behind in `/tmp/eval-runs`): `test_single_command_local_runnability` uses the fixture `allowlisted_output_dir`, which removes its folder. Commit: `<filled at the pull request step>`.

## Proof for the revived tests

Each test was skipped before this part (skip lines copied from `t1-baseline.md`), fails when one product line is broken on purpose, and passes when the line is restored. "Broken" means the named `sys.exit(...)` call at the end of `eval_run` in `src/superclaude/cli/eval/commands.py` got the argument `RUN_CLEAN_EXIT_CODE` for one run; `git diff --exit-code -- src/` printed nothing after each restore.

- `test_exit_code_1_failing_run`
  - Skip before: `tests/cli/eval/test_exit_codes.py:225: M5 expects-resolver (_build_expects_from_spec) not yet landed; _run_one_spec ships with expect_callables=() so this test cannot exercise the FAIL path. Un-skips when the resolver lands.`
  - Line broken: `sys.exit(RUN_FAILURES_EXIT_CODE)`.
  - Red: `t2-red.md`, 5 failed (all five cases), each with `AssertionError: failing run must exit 1, got 0`. Green: `t2-green.md`, 5 passed. Restored: `t2-src-restored.md`.
- `test_exit_code_3_interrupted_run`
  - Skip before: `tests/cli/eval/test_exit_codes.py:392: T04.10-followup-K002 production LifecycleExecutor (ClaudeProcessAdapter + PtyDriver) not yet landed; _NullLifecycleExecutor returns canned PASS instantly so this test cannot exercise the SIGINT cancellation path. Un-skips when the production executor replaces the null stub.`
  - Line broken: `sys.exit(RUN_INTERRUPTED_EXIT_CODE)`.
  - Red: `t3-red.md`, 1 failed, 10 passed, `AssertionError: an interrupted run must exit 3, got 0`. Green: `t3-green.md`, 11 passed. Restored: `t3-src-restored.md`.
- `test_cli_emits_retention_advice_on_disk_budget_breach`
  - Skip before: `tests/cli/eval/test_retention_policy.py:326: T04.10-followup-K002 production LifecycleExecutor (ClaudeProcessAdapter + PtyDriver) not yet landed; _NullLifecycleExecutor returns canned exit 0 instantly so the disk-budget poller cannot tick before the run completes. Un-skips when the production executor replaces the null stub.`
  - Line broken: `sys.exit(DISK_BUDGET_EXCEEDED_EXIT_CODE)`.
  - Red: `t4-red.md`, 1 failed, 5 passed, `AssertionError: disk-budget breach must exit 2, got 0`. Green: `t4-green.md`, 6 passed. Restored: `t4-src-restored.md`.

## The interrupt test cannot stop the test run

Four guards, each in `tests/cli/eval/test_exit_codes.py`:

1. The substitute executor sends the signal only when the installed SIGINT handler belongs to the module `superclaude.cli.eval.signal_handler` (the harness's own handler). Otherwise it sends nothing and records a refusal; `test_interrupt_executor_sends_nothing_without_the_harness_handler` proves that branch.
2. The signal is sent with `signal.pthread_kill` to the main thread of the test process only, never with `os.kill` to a process or a group.
3. Every wait has a limit of 10 seconds.
4. The test installs its own harmless SIGINT handler around the run and restores the earlier handler in `finally`; a `KeyboardInterrupt` that leaves the command becomes `pytest.fail`.

Evidence that the test run went on after the signal: `t3-red.md` and `t3-green.md` are runs of the whole file; in both, the tests that come after the interrupt test ran and pytest printed its normal count line (1 failed, 10 passed; 11 passed).

## The `--no-mcp` test: four results

- Today: expected failure, `t7-xfail.md` and `t7-xfail-final.md` (11 passed, 1 xfailed).
- With the unknown option `"--suites-dir", "x"` added: reported failed, `t7-bad-flag.md` (`Failed: eval run --no-mcp exit_code=2`).
- With a substitute executor whose `spawn` raises: reported failed, `t7-row-errored.md` (`row M1 is in an unexpected state: status='ERRORED'`).
- With the skip simulated (a replaced `_run_one_spec` returns the gated SKIPPED row): reported failed as an unexpected pass, `t7-unexpected-pass.md` (`[XPASS(strict)]`).

The three temporary edits were undone. `t7-clean.md` shows that the file then holds no `"--suites-dir"` and no `_run_one_spec` replacement; that search has no pattern for the raising-executor edit. For all three, the last run `t7-xfail-final.md` shows the expected counts again (11 passed, 1 xfailed).

## Tests added beyond the source's list

- `test_run_eval_cli_skips_only_its_user_without_the_program`: the one check of the skip branch of the new fixture.
- `test_interrupt_executor_sends_nothing_without_the_harness_handler`: proves guard 1 of the interrupt test.

## Tests of the source's list that failed first

- `test_modules_import_without_the_program` (red: `t5-red.md`, green: `t5-green.md`): importing the two test files no longer raises a skip when the program is missing.
- `test_smoke_uses_the_self_cleaning_folder` (red: `t6-red.md`, green: `t6-green.md`): the smoke test uses the folder that is removed afterwards.

## Temporary HOME

Every recorded test run used a temporary HOME and the real uv cache folder, both written out in the `argv:` line of its evidence file: `t1-home.md` (`/tmp/tmp.h5GAHBGjZH`) and `t1-uv-cache.md` (`/home/coder/.cache/uv`).

## The run of `tests/cli/eval`

`t8-eval-tests.md`: 1418 passed, 1 xfailed, no failed test, no error. The only expected failure is `test_eval_run_no_mcp_skips_mcp_evals_end_to_end`. The run printed no other expected failure and no skip. `t8-no-skips.md` (the three files with `-rs`): 29 passed, 1 xfailed, no skip. `t8-no-new-folder.md`: no new `t04_11_` folder. `t8-lint.md`, `t8-format.md`, `t8-sync.md`, `t8-verify-sync.md`: exit code 0 each.

## Follow-ups (for the coordinator; no new issue)

- `docs/user-guide/eval-pipeline.md` (lines 198 and 414) calls `tests/cli/eval/test_exit_codes.py` the process-boundary contract, while codes 1 and 3 are now tested in process.
- The docstring of `_new_run_id` in `src/superclaude/cli/eval/commands.py` (line 1366) says `tests/cli/eval/test_single_command.py` asserts that the name can be imported, which is no longer so.
- Old `t04_11_` folders are still in `/tmp/eval-runs` on this machine.
- `tests/cli/eval/test_eval_run.py` and `tests/cli/eval/test_artifact_reproducibility.py` still mention T04.10.
- The docstring of `test_exit_code_2_harness_error` cites `commands.py:1398` and `:1405`; the two option checks are now at lines 1776 and 1783 (the lines existed before this part).
