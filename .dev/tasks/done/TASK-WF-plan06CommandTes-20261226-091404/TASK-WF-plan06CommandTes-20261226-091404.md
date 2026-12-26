---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-plan06CommandTes-20261226-091404
version: "1"
priority: Medium
created_date: "2026-12-26"
---

# The command tests of `superclaude eval run` run, can fail, and clean up after themselves

Source: ./source.md
Goal: The tests of `superclaude eval run` for exit codes 1 and 3 and for the disk budget run inside the test process with a substitute executor and go red when their product line is broken; no test in the five named files waits for task T04.10 any more; a missing `superclaude` program no longer makes two whole test files fail at collection, it skips only the tests that take the fixture `run_eval_cli`; the `--no-mcp` test is a strict expected failure that cannot hide a broken command line or a row that never ran; and the smoke test leaves no folder behind in `/tmp/eval-runs`.

## Constraints

- Only these six files change: `tests/cli/eval/conftest.py`, `tests/cli/eval/test_exit_codes.py`, `tests/cli/eval/test_retention_policy.py`, `tests/cli/eval/test_no_mcp_skip.py`, `tests/cli/eval/test_no_pty_exclusion.py`, `tests/cli/eval/test_single_command.py`. Evidence goes under `./artifacts/`.
- No file under `src/` is changed by this plan. Tasks 2, 3 and 4 each break one line of `src/superclaude/cli/eval/commands.py` on purpose for one recorded test run and put it back at once; each of them ends with `git diff --exit-code -- src/` printing nothing. Issue 924 plans its own edits to that file, so nothing else there is touched.
- Not changed: `src/superclaude/cli/eval/coverage.py`, `src/superclaude/cli/eval/pty/CHECKLIST.md`, `src/superclaude/cli/eval/pty/PROVENANCE.md`, `NOTICE`, the four installed texts of the command `/sc:cli-eval` (`src/superclaude/skills/sc-cli-eval-protocol/SKILL.md`, its `refs/run-pipeline.md`, its `templates/run-report.md`, `src/superclaude/agents/eval-run-reporter.md`), `tests/ci_support/timings.json`, and every other test file. `tests/cli/eval/test_eval_run.py` and `tests/cli/eval/test_artifact_reproducibility.py` also mention T04.10; the source does not name them and they stay as they are.
- Not built: the `--no-mcp` option is not connected to `eval run` (audit finding C-0421, recorded in issue 1703); the old test `test_keep_home_true_preserves_per_eval_homes_on_pass` is not rewritten, it only loses its dead guard; no real executor.
- No real evaluation run and no model call. The in-process tests use substitute executors through the fixture `inject_executor`. The tests for exit codes 0 and 2 and the smoke test stay real program runs; with the stand-in executor of today they start no evaluation.
- The line numbers 2001, 2012 and 2014 of `commands.py` in the source are older than parts 1 to 5. In the current file they are the three exits at the end of `eval_run`: line 2073 (`sys.exit(RUN_INTERRUPTED_EXIT_CODE)`), line 2084 (`sys.exit(DISK_BUDGET_EXCEEDED_EXIT_CODE)`) and line 2086 (`sys.exit(RUN_FAILURES_EXIT_CODE)`). A task finds its line by this text, not by the number.
- "Broken on purpose" means: the named `sys.exit(...)` call gets the argument `RUN_CLEAN_EXIT_CODE` for one test run. The edit is undone by the reverse edit, never by a git command that rewrites the file.
- Reading of the source, point 3: in `tests/cli/eval/test_single_command.py` only the guard that waits for T04.10 goes (the function `_eval_run_body_incomplete` and its row in `_SKIP_REASONS`). The two other rows of `_SKIP_REASONS` (suite file missing, evaluation E1 without inputs) wait for other things and stay.
- The interrupt test must not be able to stop the test run. Its guards are listed in Task 3 and each one has an acceptance criterion.
- Temporary HOME (full requirements, line 106; design, line 112). Task 1 makes one new folder with `mktemp -d` and reads the uv cache folder with `uv cache dir` while HOME is still the real one. Every pytest run this plan records is started as `env HOME=<that folder, written out> UV_CACHE_DIR=<that cache folder, written out> uv run pytest ...`, so the `argv:` line of its evidence file shows both values. Below, "the recorded form" means this prefix.
- Evidence files are written with `uv run superclaude evidence capture --kind <pytest|lint|command> --out <file> --owner TASK-WF-plan06CommandTes-20261226-075914 -- <command>`, run from the repository root, with `<file>` under this package's `artifacts/` folder. The capture command ends with the exit code of the command it ran. A search that finds nothing ends with exit code 1, and its evidence file then shows `exit code: 1`, `result: fail` and `lines=0`: where a criterion says "finds nothing", that is the wanted outcome.
- The folder `/tmp/eval-runs` is shared with other checkouts on this machine and holds old folders named `t04_11_...` from earlier runs. They are outside the repository and are not removed or counted by this plan. "No new folder" is checked only with a marker file made right before the run that is checked (Tasks 6 and 8).
- The pull request text is written at the pull request step from `./artifacts/t8-pr-notes.md`: one line for each of the audit findings C-1044, C-1045, C-1046, C-1089, C-1036 and C-1049, each with the commit that fixes it once the commit exists, "Refs IronbellyOrg/IronClaude#1763 (part 06)", and no closing word (Fixes, Closes, Resolves). The source asks for "Refs" with this sub-issue's number; the sub-issues no longer exist (each deliverable is now a numbered part of issue 1763), and the coordinator's order for this part reads: with "Refs IronbellyOrg/IronClaude#1763 (part 06)" and no closing word. No GitHub issue is created for a follow-up; follow-ups are lines in that file.
- The machine is busy: while building, run only the test files a task names. `uv run pytest tests/cli/eval`, `make lint`, `uv run ruff format --check src/ tests/`, `make sync-dev` and `make verify-sync` (two captures, review finding B3) run once, in Task 8. The one run of the whole test suite of the repository is done after this plan, before the commit, on a tree that holds commit 704c96b49.
- This part merges last of the seven parts of issue 1763; merging is the coordinator's step and no task of this plan.
- Use `uv` for every Python command.
- Size: about 6 and a half hours (an estimate, not measured): Task 1 three quarters of an hour, Task 2 three quarters, Task 3 one and a quarter, Task 4 one hour, Task 5 three quarters, Task 6 half an hour, Task 7 one hour, Task 8 half an hour. This is under the 8-hour limit of the source, so the `--no-mcp` test is not split off.

## Phase 1: One shared helper that starts the program

## Task 1: Record the state of today, then add the fixture `run_eval_cli` to `tests/cli/eval/conftest.py`

Source point 1; audit finding C-1044. Today `tests/cli/eval/test_exit_codes.py` (lines 61 to 157) and `tests/cli/eval/test_retention_policy.py` (lines 64 to 130) each hold a copy of `_resolve_superclaude_bin`, the module constant `SUPERCLAUDE_BIN` and `_run_eval`. The lookup runs when the file is imported and calls `pytest.skip` outside a test without `allow_module_level=True` (`test_exit_codes.py` lines 78 to 81, `test_retention_policy.py` lines 75 to 78). Pytest reports that as a collection error, so a missing program makes the whole file fail at collection.

Before the first edit, record the state of today, each with the evidence command:

- `git status --porcelain --untracked-files=all` for the whole repository, written by plain shell redirect (not the evidence command) to `./artifacts/t1-untracked.txt` (review finding B2).
- `mktemp -d` (the temporary HOME of the Constraints) and `uv cache dir`.
- In the recorded form, `uv run pytest tests/cli/eval/test_single_command.py -q -k "local_runnability"`: the smoke test starts the program through `uv run`, and this one run shows that `uv run` works under the temporary HOME with `UV_CACHE_DIR` set. If it fails for a reason of the temporary HOME, the run is saved and reported to the coordinator, and nothing is changed to hide it.
- In the recorded form, `uv run pytest tests/cli/eval/test_exit_codes.py tests/cli/eval/test_retention_policy.py tests/cli/eval/test_no_mcp_skip.py tests/cli/eval/test_single_command.py tests/cli/eval/test_no_pty_exclusion.py -rs -q`. With `-rs` pytest prints the file, the line and the reason of each skip, not the test name. Expected are four skip lines: `tests/cli/eval/test_exit_codes.py:225` (in `test_exit_code_1_failing_run`), `tests/cli/eval/test_exit_codes.py:392` (in `test_exit_code_3_interrupted_run`), `tests/cli/eval/test_retention_policy.py:326` (in `test_cli_emits_retention_advice_on_disk_budget_breach`) and `tests/cli/eval/test_no_mcp_skip.py:507` (in `test_eval_run_no_mcp_skips_mcp_evals_end_to_end`).

Then add to `tests/cli/eval/conftest.py`:

- A module constant `REPO_ROOT` (`Path(__file__).resolve().parents[3]`).
- The fixture `run_eval_cli`. When a test asks for it, it looks for the program: first `Path(sys.executable).parent / "superclaude"`, then `shutil.which("superclaude")`. If neither exists it calls `pytest.skip` with a text that says the `superclaude` program was not found; because this happens inside a fixture, only the asking test is skipped. Otherwise it returns a function `run(*args, timeout=60.0, env=None)` that starts `[program, "eval", "run", *args]` with `subprocess.run(capture_output=True, text=True, cwd=str(REPO_ROOT), env=<os.environ plus env>, timeout=timeout, check=False)` and returns the completed process. This is the body of today's `_run_eval`, once.

Add one test to `tests/cli/eval/test_exit_codes.py`, `test_run_eval_cli_skips_only_its_user_without_the_program(monkeypatch, tmp_path, request)`: it sets `sys.executable` to a path under `tmp_path` and replaces `shutil.which` by a function that returns `None` (both with `monkeypatch`), then asserts that `request.getfixturevalue("run_eval_cli")` raises `pytest.skip.Exception`. This test is not in the source's list; it is the one check of the fixture's skip branch.

No existing test is changed in this task; both old copies stay until Task 5.

Acceptance criteria:
- `./artifacts/t1-untracked.txt` holds the output of `git status --porcelain --untracked-files=all` taken before the first edit (review finding B2).
- `./artifacts/t1-home.md` holds the output of `mktemp -d`, and `./artifacts/t1-uv-cache.md` the output of `uv cache dir`; both were taken with the real HOME.
- `./artifacts/t1-uv-under-temp-home.md` holds the summary of the smoke test run in the recorded form: its `argv:` line shows `HOME=` with the folder of `t1-home.md` and `UV_CACHE_DIR=` with the folder of `t1-uv-cache.md`, and the test passed.
- `./artifacts/t1-baseline.md` holds the summary of the five-file run in the recorded form taken before the first edit, with the skip lines pytest printed (file, line, reason). A skip line other than the four expected ones is copied into `./artifacts/t8-pr-notes.md` with its reason.
- `tests/cli/eval/conftest.py` defines the fixture `run_eval_cli`; the program lookup is inside the fixture body and nowhere at module level.
- `./artifacts/t1-green.md` holds the summary, in the recorded form, of `uv run pytest tests/cli/eval/test_exit_codes.py -q -k "run_eval_cli"` after the change: 1 passed.
- The existing fixtures `allowlisted_output_dir`, `clean_claude_home`, `inject_executor` and `scratch_snapshot` in `tests/cli/eval/conftest.py` are unchanged (`git diff` of the file shows only added lines and added imports); their users (`tests/cli/eval/test_eval_run.py`, `test_coverage_gate_integration.py`, `test_home_isolation_extend.py`, `test_scratch_root_policy.py`, `test_scratch_snapshot_race.py`) are not edited.
- `uv run ruff check` and `uv run ruff format --check` on the two edited files pass.

## Phase 2: The tests for exit codes 1 and 3 and for the disk budget run in the test process

## Task 2: Rewrite `test_exit_code_1_failing_run` in `tests/cli/eval/test_exit_codes.py` to run in process, with five cases

Depends on: Task 1

Source point 2 and the second row of its table; audit finding C-1045. Today the test is skipped: it waits for a function `_build_expects_from_spec` that does not exist. The product line it checks is the exit at the end of `eval_run` in `src/superclaude/cli/eval/commands.py`: `if totals.failed > 0 or totals.errored > 0 or totals.timeout > 0: sys.exit(RUN_FAILURES_EXIT_CODE)`. `_compute_run_stats` (`commands.py:1555`) counts `FAIL` and `XPASS` as failed (`FAILED_STATUSES` in `src/superclaude/cli/eval/models.py`).

Replace the test by one parametrized test with five cases (ids `fail`, `errored`, `timeout`, `xpass`, `executor-raises`; the status values stay upper case; an id `[FAIL]` would make a green summary read as failed, review finding B1). It takes the fixtures `inject_executor`, `allowlisted_output_dir` and `monkeypatch`, and runs `eval run --suite eval_smoke --output-dir <a folder under allowlisted_output_dir> --parallel 1 --json` in process with `CliRunner().invoke` on `eval_group` and `catch_exceptions=False`, the pattern of `_run_smoke_with_executor` in `tests/cli/eval/test_eval_run.py`:

- The four status cases call `inject_executor` with a small executor class whose `spawn` and `inject` return `None` and whose `observe` returns `ObservedRun(exit_code=0, stdout="", stderr="", duration_sec=0.0)` (so `run_one` reaches `_run_one_spec`; with the tagged stand-in factory it would return the not-run row first), and replace `commands._run_one_spec` with `monkeypatch.setattr` by a function that returns an `EvalOutcome` with that status for the spec it is given.
- The case `executor-raises` calls `inject_executor` with an executor whose `spawn` raises `RuntimeError`, and does not replace `_run_one_spec`, so the real classification makes the rows.

Each case asserts: the exit code equals `RUN_FAILURES_EXIT_CODE` and equals 1; standard output (`result.stdout`) parses as JSON; every row of `evals` has the status of the case (`ERRORED` for `executor-raises`). The old skip on `_build_expects_from_spec`, the call of `_skip_unless_t0410_landed` and the temporary suite file of the old body are removed from this test. The module helpers at the top of the file stay until Task 5.

Proof that the test can fail: change the argument of `sys.exit(RUN_FAILURES_EXIT_CODE)` at the end of `eval_run` to `RUN_CLEAN_EXIT_CODE`, capture a run of the five cases, undo the edit, and capture a second run.

Acceptance criteria:
- `./artifacts/t2-red.md` holds the summary, in the recorded form, of `uv run pytest tests/cli/eval/test_exit_codes.py -q -k "exit_code_1"` taken with the product line broken: 5 failed, each on the exit code.
- `./artifacts/t2-green.md` holds the summary of the same command after the line is restored: 5 passed, none skipped.
- `./artifacts/t2-src-restored.md` holds the output of `git diff --exit-code -- src/` taken after the restore: no output, exit code 0.
- The test body contains no `pytest.skip` call and starts no subprocess.
- `uv run ruff check` and `uv run ruff format --check` on `tests/cli/eval/test_exit_codes.py` pass.

## Task 3: Rewrite `test_exit_code_3_interrupted_run` in `tests/cli/eval/test_exit_codes.py` to send a real interrupt signal in process, behind guards

Depends on: Task 2

Source point 2, the third row of its table and its "Risks" line; audit finding C-1045. Today the test is skipped because only the stand-in executor exists. The product line it checks is `if token.is_cancelled(): sys.exit(RUN_INTERRUPTED_EXIT_CODE)` at the end of `eval_run`. `eval_run` installs its handler with `SignalHandlerInstaller(token)` (`src/superclaude/cli/eval/signal_handler.py:136`, used at `commands.py:2018` to `2020`) only on the main thread (`_can_install_signal_handler`, `commands.py:1384`); the handler only cancels the token and raises nothing; on leaving, the installer puts the handler back that was there before. The executor runs in a worker thread of `RunOrchestrator`, and Python runs signal handlers only in the main thread.

Add to `tests/cli/eval/test_exit_codes.py` a substitute executor class for this test. Its `observe` method does this, and records each step in a state object the test reads:

- It reads `signal.getsignal(signal.SIGINT)`. If the `__module__` of that handler is not `superclaude.cli.eval.signal_handler`, it records "refused" and returns a normal `ObservedRun` without sending anything.
- Otherwise it sends the signal to the main thread by name, `signal.pthread_kill(threading.main_thread().ident, signal.SIGINT)`, records "sent", then waits for the run's cancellation token with `token.wait(10.0)` and records whether the token was cancelled in that time. It returns a normal `ObservedRun`. The wait makes sure the harness handler has taken the signal before the run can end and the installer can put the earlier handler back.

The test reaches the token by replacing `commands.CancellationToken` (with `monkeypatch.setattr`) by a function that builds the real `CancellationToken` and keeps it in a list.

Rewrite `test_exit_code_3_interrupted_run(inject_executor, allowlisted_output_dir, monkeypatch)`:

- If the test is not on the main thread it calls `pytest.fail` (the harness would install no handler, so the test could prove nothing).
- Before the run it installs its own harmless SIGINT handler with `signal.signal`: a function that only appends to a list. It keeps the handler that was there before and puts it back in a `finally` block. While the test runs, the handler that the harness restores on leaving is therefore this harmless one, never the default one of Python that raises `KeyboardInterrupt`. This is what keeps a late signal from stopping the test run.
- It runs `eval run --suite eval_smoke --output-dir <a folder under allowlisted_output_dir> --parallel 1 --json` in process, inside `try` / `except KeyboardInterrupt`, and the `except` branch calls `pytest.fail`. This branch only covers a `KeyboardInterrupt` that leaves the command; one that the command handles itself shows as a wrong exit code, which the exit code assertion reports.
- It asserts: the executor recorded "sent" and not "refused"; the token was cancelled within the wait; the exit code equals `RUN_INTERRUPTED_EXIT_CODE`, equals `EXIT_INTERRUPTED` and equals 3; the list of the harmless handler is empty (the harness handler took the signal); after the `finally` block `signal.getsignal(signal.SIGINT)` is the handler from before the test.

Add `test_interrupt_executor_sends_nothing_without_the_harness_handler`: with the harmless handler installed (and restored in `finally`), it calls the `observe` method of the substitute executor directly and asserts that the executor recorded "refused", that it did not record "sent", and that the harmless handler was never called. This test is not in the source's list; it is the check of the first guard.

The old body (a child process, a two-second sleep, `proc.send_signal`), its skip on `_NullLifecycleExecutor` and its call of `_skip_unless_t0410_landed` are removed. The name of the test stays, because `docs/eval/retry.md` line 174 names it.

Proof that the test can fail: change the argument of `sys.exit(RUN_INTERRUPTED_EXIT_CODE)` at the end of `eval_run` to `RUN_CLEAN_EXIT_CODE`, capture a run, undo the edit, capture a second run. Both runs take the whole file with `-v -rfEp` and are captured with `--kind pytest` (review finding B1), so the output names every test and shows that the tests after the interrupt test still ran.

Acceptance criteria:
- `./artifacts/t3-red.md` holds the summary, in the recorded form, of `uv run pytest tests/cli/eval/test_exit_codes.py -v -rfEp` taken with the product line broken: it holds the line `FAILED tests/cli/eval/test_exit_codes.py::test_exit_code_3_interrupted_run`, the failing exit code assertion of that test, the line `PASSED tests/cli/eval/test_exit_codes.py::test_no_magic_exit_code_literals_in_eval_module` (the test after it in the file), and pytest's normal last line with the counts (the signal did not stop the run) (review finding B1).
- `./artifacts/t3-green.md` holds the summary of the same command after the line is restored: exit code 0, `result: pass`, a `PASSED tests/cli/eval/test_exit_codes.py::<name>` line for each of `test_exit_code_3_interrupted_run`, `test_interrupt_executor_sends_nothing_without_the_harness_handler` and `test_no_magic_exit_code_literals_in_eval_module`, and pytest's normal last line with the counts (review finding B1).
- `./artifacts/t3-src-restored.md` holds the output of `git diff --exit-code -- src/` taken after the restore: no output, exit code 0.
- Guard one: the executor sends the signal only when the installed SIGINT handler comes from `superclaude.cli.eval.signal_handler`; `test_interrupt_executor_sends_nothing_without_the_harness_handler` proves it.
- Guard two: the signal is sent with `signal.pthread_kill` to `threading.main_thread().ident`; the file contains no `os.kill`, no `signal.raise_signal` and no `send_signal` call.
- Guard three: every wait in the test and in the executor has a time limit (`token.wait(10.0)`); the file contains no `time.sleep` call for this test and no wait without a limit.
- Guard four: the test installs its own harmless SIGINT handler around the run and restores the earlier handler in `finally`; a `KeyboardInterrupt` that leaves the command becomes `pytest.fail`.
- `tests/cli/eval/test_signal_handling.py` is not edited; `./artifacts/t3-dependents.md` holds the summary, in the recorded form, of `uv run pytest tests/cli/eval/test_signal_handling.py -q` after the change: no failed test and no error.
- `uv run ruff check` and `uv run ruff format --check` on `tests/cli/eval/test_exit_codes.py` pass.

## Task 4: Rewrite `test_cli_emits_retention_advice_on_disk_budget_breach` in `tests/cli/eval/test_retention_policy.py` to run in process

Depends on: Task 1

Source point 2 and the fourth row of its table; audit finding C-1046. Today the test is skipped because only the stand-in executor exists, and its old body could never have worked: it wrote its 2 MB file into the output root, but `eval_run` builds the watcher on the run folder (`DiskBudgetPoller(resolved_run_dir, max_disk_mb=..., ensure_output_dir=True)`, `commands.py:1936`), and the first check of the watcher comes after 5 seconds (`DEFAULT_DISK_POLL_TICK_SEC`, `src/superclaude/cli/eval/disk_budget.py` lines 128 to 131, the default of the keyword `tick_sec`). The product lines it checks are, at the end of `eval_run`, `click.echo(DISK_BUDGET_RETENTION_ADVICE, err=True)` and `sys.exit(DISK_BUDGET_EXCEEDED_EXIT_CODE)`.

Rewrite the test as `test_cli_emits_retention_advice_on_disk_budget_breach(inject_executor, allowlisted_output_dir, monkeypatch)`:

- It replaces `commands.DiskBudgetPoller` (with `monkeypatch.setattr`) by `functools.partial(DiskBudgetPoller, tick_sec=0.05)`, so the watcher checks every 50 milliseconds.
- It calls `inject_executor` with an executor whose `observe` writes a file of 2 MB into `ctx.run_dir` (the run folder, field `run_dir` of `ExecutorContext`, `src/superclaude/cli/eval/runner.py:90`), then waits, checking every 50 milliseconds for at most 10 seconds, for the file `disk_budget_exceeded.json` (`DISK_BUDGET_EXCEEDED_ARTIFACT_NAME`) in `ctx.run_dir`, records whether it appeared, and returns a normal `ObservedRun`.
- It runs `eval run --suite eval_smoke --output-dir <a folder under allowlisted_output_dir> --parallel 1 --max-disk-mb 1` in process with `CliRunner`.
- It asserts: the breach file appeared within the time limit; the exit code equals `DISK_BUDGET_EXCEEDED_EXIT_CODE` and equals 2; `DISK_BUDGET_RETENTION_ADVICE` is in `result.stderr`.

Both skips of the old body (`_t0410_missing` and `_NullLifecycleExecutor`) and the docstring text about them (lines 292 to 311 of the file today) are removed from this test. The module helpers at the top of the file stay until Task 5.

Proof that the test can fail: change the argument of `sys.exit(DISK_BUDGET_EXCEEDED_EXIT_CODE)` at the end of `eval_run` to `RUN_CLEAN_EXIT_CODE`, capture a run, undo the edit, capture a second run.

Acceptance criteria:
- `./artifacts/t4-red.md` holds the summary, in the recorded form, of `uv run pytest tests/cli/eval/test_retention_policy.py -q` taken with the product line broken: 1 failed, and the failure text names `test_cli_emits_retention_advice_on_disk_budget_breach` and the exit code.
- `./artifacts/t4-green.md` holds the summary of the same command after the line is restored: no failed test, no error and no skipped test.
- `./artifacts/t4-src-restored.md` holds the output of `git diff --exit-code -- src/` taken after the restore: no output, exit code 0.
- The test starts no subprocess, and its only wait has a limit of 10 seconds.
- The other tests of the file that read the advice text and `docs/eval/retention.md` are not edited.
- `uv run ruff check` and `uv run ruff format --check` on `tests/cli/eval/test_retention_policy.py` pass.

## Phase 3: The guards that wait for task T04.10 and the two helper copies are removed

## Task 5: Remove the program lookup, the helper copies and the T04.10 guards from `test_exit_codes.py` and `test_retention_policy.py`, and add `test_modules_import_without_the_program`

Depends on: Task 3, Task 4

Source points 1 and 3 and the first row of the source's table; audit findings C-1044 and C-1089. After Tasks 2, 3 and 4 the only users of `_run_eval` are `test_exit_code_0_clean_run` and `test_exit_code_2_harness_error` in `tests/cli/eval/test_exit_codes.py` and `test_keep_home_true_preserves_per_eval_homes_on_pass` in `tests/cli/eval/test_retention_policy.py`, and the only users of `_skip_unless_t0410_landed` are `test_exit_code_0_clean_run` and `test_keep_home_true_preserves_per_eval_homes_on_pass`. Every name the guards wait for (`_new_run_id`, `_run_one_spec`, `_compute_run_stats`, `RUN_CLEAN_EXIT_CODE`, `RUN_FAILURES_EXIT_CODE`, `RUN_INTERRUPTED_EXIT_CODE`) exists in `src/superclaude/cli/eval/commands.py`, so the guards never fire.

First add `test_modules_import_without_the_program(monkeypatch, tmp_path)` to `tests/cli/eval/test_exit_codes.py`: it sets `sys.executable` to a path under `tmp_path` and replaces `shutil.which` by a function that returns `None`, then imports `tests/cli/eval/test_exit_codes.py` and `tests/cli/eval/test_retention_policy.py` with `runpy.run_path`. A raised `pytest.skip.Exception` is caught and turned into `pytest.fail` with the file name, because otherwise the skip would skip this test itself. Capture a run of this test (it must fail: both files call `pytest.skip` at import).

Then, in both files:

- Remove `_resolve_superclaude_bin`, `SUPERCLAUDE_BIN`, `_run_eval`, `_t0410_missing` and `_skip_unless_t0410_landed`, and the imports that only they used.
- `test_exit_code_0_clean_run`, `test_exit_code_2_harness_error` and `test_keep_home_true_preserves_per_eval_homes_on_pass` take the fixture `run_eval_cli` and call it where they called `_run_eval`. They stay real program runs with the same arguments and the same assertions. `test_exit_code_0_clean_run` and `test_keep_home_true_preserves_per_eval_homes_on_pass` lose their guard call; nothing else in them changes.
- Rewrite every text that describes the removed helpers and guards. In `tests/cli/eval/test_exit_codes.py`: the opening of the module docstring (lines 1 to 5, which say all four codes are pinned by starting the program) and its "Forward-compat" part (lines 29 to 41) now say that codes 0 and 2 are tested with a real program run and codes 1 and 3 in the test process with a substitute executor; the section comment "Forward-dependency probe (T04.10 helpers)" (line 88) goes with the helpers; the sentences about T04.10 in the docstrings and comments of the tests (lines 173 to 177, 204 to 216, 295, 370 to 393) are removed or corrected. In `tests/cli/eval/test_retention_policy.py`: lines 22 to 25 (the module "reuses" the forward-dep probe), the "Forward-dependency note" (lines 30 to 39), the section comment at line 60 ("subprocess + forward-dep helpers") and the one at line 365 ("forward-dep gated"), and the sentences about T04.10 in the docstring of `test_keep_home_true_preserves_per_eval_homes_on_pass` (lines 375 to 380) are removed or corrected.

Acceptance criteria:
- `./artifacts/t5-red.md` holds the summary, in the recorded form, of `uv run pytest tests/cli/eval/test_exit_codes.py -q -k "modules_import"` taken after adding the test and before the removals: 1 failed, and the failure text names the file whose import raised a skip.
- `./artifacts/t5-green.md` holds the summary, in the recorded form, of `uv run pytest tests/cli/eval/test_exit_codes.py tests/cli/eval/test_retention_policy.py -rs -q` after the change: no failed test, no error and no skipped test.
- `./artifacts/t5-no-guard-text.md` holds the output of `grep -n -i "_t0410_missing\|_skip_unless_t0410_landed\|SUPERCLAUDE_BIN\|_resolve_superclaude_bin\|def _run_eval\|T04\.10\|_NullLifecycleExecutor\|forward-dep"` on the two files: nothing found (exit code 1, `lines=0`).
- Neither file calls `pytest.skip` at module level.
- `test_keep_home_true_preserves_per_eval_homes_on_pass` differs from before only by the fixture argument, the call of the fixture, the removed guard call and its docstring.
- `uv run ruff check` and `uv run ruff format --check` on the two files pass.

## Task 6: Remove the T04.10 guard from `test_no_pty_exclusion.py` and `test_single_command.py`, and make the smoke test use `allowlisted_output_dir`

Depends on: Task 1

Source points 3 and 5 and the last row of the source's table; audit findings C-1089 and C-1049. `tests/cli/eval/test_no_pty_exclusion.py` holds the same dead guard inline in `test_eval_run_no_pty_skips_real_suite_end_to_end` (the `forward_deps` block, lines 309 to 325, and the docstring paragraph at lines 301 to 304). `tests/cli/eval/test_single_command.py` holds it as the function `_eval_run_body_incomplete` and the third row of `_SKIP_REASONS` (lines 133 to 179), and its smoke test `test_single_command_local_runnability` builds its own folder `/tmp/eval-runs/t04_11_<pid>_<id>` (lines 224 and 225) and never removes it.

First add `test_smoke_uses_the_self_cleaning_folder` to `tests/cli/eval/test_single_command.py`: it asserts that `allowlisted_output_dir` is a parameter of `test_single_command_local_runnability` (`inspect.signature`) and that the source text of that function (`inspect.getsource`) does not contain `t04_11_`. Capture a run of this test (it must fail).

Then:

- In `tests/cli/eval/test_no_pty_exclusion.py`, remove the `forward_deps` block with its import of `commands` and its `pytest.skip`, and the docstring paragraph that describes it. Nothing else in the test changes.
- In `tests/cli/eval/test_single_command.py`, remove `_eval_run_body_incomplete` and its row in `_SKIP_REASONS`; correct the module docstring paragraph that describes the T04.10 guard (lines 28 to 32; the texts `make dev`, `summary.md` and `summary.json` stay in the docstring, because `test_single_command_contract_is_documented` reads them); `test_single_command_local_runnability` takes `allowlisted_output_dir` in place of `tmp_path` and passes that folder as `--output-dir`; remove the import of `os` if nothing else uses it. The command line of the smoke test (`uv run superclaude eval run --suite real --eval E1 --output-dir <folder>`) and its assertions stay as they are.

Check for "no new folder", after the change: make an empty marker file inside the temporary HOME folder of Task 1; then run the two files (the green run below); then capture `find /tmp/eval-runs -maxdepth 1 -name 't04_11_*' -newer <the marker file>`. The search prints only entries made after the marker, so the old folders and their number play no part. If it prints a name, the output is kept, and marker, run and search are done once more; a name on the second search too is reported to the coordinator with both outputs (another checkout can add such a folder at any time) and the criterion is not counted as met.

Acceptance criteria:
- `./artifacts/t6-red.md` holds the summary, in the recorded form, of `uv run pytest tests/cli/eval/test_single_command.py -q -k "self_cleaning"` taken after adding the test and before the change: 1 failed.
- `./artifacts/t6-green.md` holds the summary, in the recorded form, of `uv run pytest tests/cli/eval/test_single_command.py tests/cli/eval/test_no_pty_exclusion.py -rs -q` after the change, started after the marker file was made: no failed test, no error and no skipped test.
- `./artifacts/t6-no-new-folder.md` holds the output of the `find` command with `-newer` taken after that run: no line (exit code 0, `lines=0`).
- `./artifacts/t6-no-guard-text.md` holds the output of `grep -n -i "T04\.10\|_eval_run_body_incomplete\|forward_deps\|forward-dep\|t04_11_"` on the two files: exactly one line, the line of `test_smoke_uses_the_self_cleaning_folder` that holds the text `t04_11_`.
- `_SKIP_REASONS` in `tests/cli/eval/test_single_command.py` still holds its first two rows, unchanged.
- `test_single_command_contract_is_documented` is not edited.
- `uv run ruff check` and `uv run ruff format --check` on the two files pass.

## Phase 4: The `--no-mcp` test is a strict expected failure

## Task 7: Rewrite `test_eval_run_no_mcp_skips_mcp_evals_end_to_end` in `tests/cli/eval/test_no_mcp_skip.py` as a strict expected failure

Depends on: Task 1

Source point 4 and the fifth row of the source's table; audit finding C-1036. Today the test is skipped: its probe `_no_mcp_runtime_wired` reads the source text of `eval_run` for `capability_gate:`, which is not there, because `eval_run` builds `CapabilityGates` with the skip flags and then drops the object (`commands.py:1925` to `1931`). If it ran, it would pass `--suites-dir`, an option `eval run` does not have, and `--no-pty`, which skips every row of the real suite whatever `--no-mcp` does.

Rewrite the test:

- It is marked `@pytest.mark.xfail(strict=True, raises=AssertionError, reason=...)`; the reason names audit finding C-0421 and issue 1703 and says that `--no-mcp` is not connected to `eval run`.
- It takes `inject_executor`, `allowlisted_output_dir` and `tmp_path`. It writes a small suite file under `tmp_path` with one evaluation that has `requires: [mcp_server.auggie]`, no `no_pty` tag, and one row in `optional_capabilities` (`name: mcp_server.auggie`, `gate_flag: "--no-mcp"`, `failure_mode: skip`), in the shape of `src/superclaude/cli/eval/suites/real.yaml`. `resolve_suite_manifest` (`commands.py:1109`) takes a file path as the `--suite` value.
- It calls `inject_executor` with a passing substitute executor. Without it every row would be the not-run row, which is a skipped row with a reason.
- It runs `eval run --suite <that file> --output-dir <a folder under allowlisted_output_dir> --no-mcp --parallel 1 --max-disk-mb 0 --json` in process, with `catch_exceptions=False` inside `try` / `except Exception`, and the `except` branch calls `pytest.fail`. It passes neither `--suites-dir` nor `--no-pty`.
- An exit code other than 0 or 1 calls `pytest.fail` with the exit code and stderr. Standard output (`result.stdout`, never `result.output`) that does not parse as JSON calls `pytest.fail`. A summary without a row for the evaluation calls `pytest.fail`.
- Row state check, before the assertion: the test reads the row's `status` and `skip_reason`. It goes on only in two states: `status` is `PASS` (the evaluation ran although `--no-mcp` was given, which is the fault the marker records), or `status` is `SKIPPED` and the reason starts with `capability_gate:` (the feature is connected). In every other state (`ERRORED`, `TIMEOUT`, `FAIL`, `SKIPPED` with another reason such as the not-run row, anything else) it calls `pytest.fail` with the status and the reason. If today's row is in neither state, the suite file or the substitute executor of this test is corrected, never the check.
- `pytest.fail` raises an exception that is not an `AssertionError`, so the marker does not accept it and the test is reported as failed.
- The one assertion: `assert row["status"] == "SKIPPED" and (row.get("skip_reason") or "").startswith("capability_gate:")`.

Remove `_no_mcp_runtime_wired`, the inline `forward_deps` block, the patch of `_run_one_spec`, and every import that nothing else in the file uses. Correct the module docstring paragraph (lines 28 to 36) that describes the old end-to-end test and its gates, and the docstring of the test (line 479 and around). The other tests of the file are not edited; lines 17, 187 and 225 of the file, which mention the option name without quotation marks in the docstrings of other tests, stay.

Three more recorded runs show that the marker cannot hide a fault; each needs a temporary edit of the test, which is undone before the next step:

- With `"--suites-dir", "x"` added to the command line, the test is reported FAILED (exit code 2 goes to `pytest.fail`), not as an expected failure.
- With the substitute executor replaced by one whose `spawn` raises `RuntimeError`, the row is `ERRORED` and the test is reported FAILED by the row state check, not as an expected failure.
- With `commands._run_one_spec` replaced, inside the test, by a function that returns a `SKIPPED` outcome whose `skip_reason` is `capability_gate:mcp_server.auggie`, the test is reported FAILED as an unexpected pass (`XPASS(strict)`).

Acceptance criteria:
- `./artifacts/t7-xfail.md` holds the summary, in the recorded form, of `uv run pytest tests/cli/eval/test_no_mcp_skip.py -rxs -q` after the change: 1 xfailed, and the `-rx` line names `test_eval_run_no_mcp_skips_mcp_evals_end_to_end`; no failed test, no error and no skipped test.
- `./artifacts/t7-bad-flag.md` holds the summary of the run with `"--suites-dir", "x"`: the test is reported FAILED.
- `./artifacts/t7-row-errored.md` holds the summary of the run with the raising executor: the test is reported FAILED and the failure text holds `ERRORED`.
- `./artifacts/t7-unexpected-pass.md` holds the summary of the run with the replaced `_run_one_spec`: the test is reported FAILED with `XPASS(strict)`.
- After the three temporary edits are undone: `./artifacts/t7-clean.md` holds the output of `grep -n "\"--suites-dir\"\|\"--no-pty\"\|_run_one_spec\|_no_mcp_runtime_wired\|forward_deps\|T04\.10" tests/cli/eval/test_no_mcp_skip.py`, run on the file as it then is: nothing found (exit code 1, `lines=0`). `./artifacts/t7-xfail-final.md` holds a last run of the command of `t7-xfail.md` with the same counts.
- The marker text contains `C-0421` and `1703`, and the marker has `strict=True` and `raises=AssertionError`.
- If the test passes unexpectedly without any temporary edit, nothing is changed to make it fail: the run is saved and reported, because it would mean that `--no-mcp` is already connected.
- `uv run ruff check` and `uv run ruff format --check` on `tests/cli/eval/test_no_mcp_skip.py` pass.

## Phase 5: The record for the pull request

## Task 8: Write the pull request notes with the proof for every revived test, and record the full checks

Depends on: Task 5, Task 6, Task 7

Source section "Acceptance checks" and its line "Proof for revived tests". Write `./artifacts/t8-pr-notes.md`, the text the pull request step copies from. It holds:

- One line for each of the six audit findings, with what was done and a place for the commit that fixes it (filled at the pull request step): C-1044 (two helper copies, and a missing program made two whole files fail at collection: one fixture `run_eval_cli`), C-1045 (exit codes 1 and 3 never tested: both tests run in process), C-1046 (disk budget test never ran and could not have worked: runs in process, writes into the run folder), C-1089 (dead T04.10 guards in five files: removed), C-1036 (`--no-mcp` test could not see the missing feature: strict expected failure; the feature itself is C-0421, out of scope for this run, stays recorded in issue 1703), C-1049 (smoke test left a folder behind: uses `allowlisted_output_dir`).
- For each revived test (`test_exit_code_1_failing_run`, `test_exit_code_3_interrupted_run`, `test_cli_emits_retention_advice_on_disk_budget_breach`): the skip of today with its file, line and reason, copied from `./artifacts/t1-baseline.md`; the product line that was broken; the red result and the green result, with the names of the evidence files of Tasks 2, 3 and 4.
- For the interrupt test: the four guards of Task 3 and the evidence that the test run went on after the signal (`./artifacts/t3-red.md`, `./artifacts/t3-green.md`).
- For the `--no-mcp` test: the four results of Task 7.
- The two tests that this plan added beyond the source's list (`test_run_eval_cli_skips_only_its_user_without_the_program`, `test_interrupt_executor_sends_nothing_without_the_harness_handler`), each with its reason in one line.
- That every recorded test run used a temporary HOME, with the names of `./artifacts/t1-home.md` and `./artifacts/t1-uv-cache.md`.
- Every expected failure and every skip the full run of `tests/cli/eval` printed, other than the test of Task 7, with its printed reason.
- The line "Refs IronbellyOrg/IronClaude#1763 (part 06)" and no closing word.
- Follow-up lines, for the coordinator and without a new issue: `docs/user-guide/eval-pipeline.md` (lines 198 and 414) calls `tests/cli/eval/test_exit_codes.py` the process-boundary contract, while codes 1 and 3 are now tested in process; the docstring of `_new_run_id` in `src/superclaude/cli/eval/commands.py` (line 1366) says `tests/cli/eval/test_single_command.py` asserts that the name can be imported, which is no longer so; old `t04_11_` folders are still in `/tmp/eval-runs` on this machine; `tests/cli/eval/test_eval_run.py` and `tests/cli/eval/test_artifact_reproducibility.py` still mention T04.10.

Then run the full checks once and capture each. Make a new empty marker file inside the temporary HOME folder first. The commands: in the recorded form, `uv run pytest tests/cli/eval -q -rxs`; `find /tmp/eval-runs -maxdepth 1 -name 't04_11_*' -newer <the new marker file>` (the same rule as in Task 6 when it prints a name); `make lint`; `uv run ruff format --check src/ tests/`; `make sync-dev` and, only after it ends with exit code 0, `make verify-sync` (review finding B3); in the recorded form, `uv run pytest tests/cli/eval/test_exit_codes.py tests/cli/eval/test_retention_policy.py tests/cli/eval/test_no_mcp_skip.py -rs -q`; `grep -rn --include="*.py" "_t0410_missing" tests/cli/eval`; `git diff --name-only HEAD -- . ':(exclude).dev/tasks'` (capture kind `command`); and, by plain shell redirect, `git diff --name-only HEAD -- .dev/tasks` to `./artifacts/t8-tasks-diff.txt` and `git status --porcelain --untracked-files=all` to `./artifacts/t8-untracked.txt` (review finding B2).

Write `./artifacts/t8-files.md` by hand: the tracked files that changed, and every new untracked line, found by `grep -vxFf` with the `grep '^?? '` lines of `t1-untracked.txt` as patterns and those of `t8-untracked.txt` as input (exit code 1 with no output means nothing is new). A new path that this run did not write (for example under `.dev/issues/` or `.dev/decisions/`) is listed with who wrote it and reported to the coordinator; it is never deleted or left out. The file states two limits: an edit to a file that was already untracked, and paths that git ignores, are not seen (review finding B2).

Acceptance criteria:
- `./artifacts/t8-pr-notes.md` exists and holds every item of the list above; each named evidence file exists.
- `./artifacts/t8-eval-tests.md` holds the summary of the run of `tests/cli/eval`, with `HOME=` and `UV_CACHE_DIR=` in its `argv:` line: no failed test and no error; `test_eval_run_no_mcp_skips_mcp_evals_end_to_end` is among the expected failures; every other expected failure is a test this plan does not change.
- `./artifacts/t8-no-new-folder.md` holds the output of the `find` command with `-newer` taken after that run: no line (exit code 0, `lines=0`).
- `./artifacts/t8-lint.md`, `./artifacts/t8-format.md`, `./artifacts/t8-sync.md` and `./artifacts/t8-verify-sync.md` hold the summaries of `make lint`, `uv run ruff format --check src/ tests/`, `make sync-dev` and `make verify-sync` (review finding B3): each ends with exit code 0.
- `./artifacts/t8-no-skips.md` holds the summary of the three-file run with `-rs`: no skipped test.
- `./artifacts/t8-no-guard.md` holds the output of the `grep` for `_t0410_missing`: nothing found (exit code 1, `lines=0`).
- `./artifacts/t8-diff-names.md` holds the output of `git diff --name-only HEAD -- . ':(exclude).dev/tasks'`: exactly the six files of the first constraint, and nothing under `src/` or `docs/`. Every path in `./artifacts/t8-tasks-diff.txt` is under this package or an archived earlier plan of this part (`.dev/tasks/archive/TASK-WF-plan06CommandTes-*`); an empty file is accepted (review finding B2).
- `./artifacts/t8-files.md` lists every new untracked line: each one is under this package's folder or a review folder this run made in `.dev/reflect/`, or, for a path this run did not write, is listed with who wrote it and reported to the coordinator (review findings B2, F1).
