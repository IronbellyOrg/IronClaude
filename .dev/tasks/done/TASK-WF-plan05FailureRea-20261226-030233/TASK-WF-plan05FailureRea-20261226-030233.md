---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-plan05FailureRea-20261226-030233
version: "1"
priority: Medium
created_date: "2026-12-26"
---

# A failure of the evaluation harness tells the user why

Source: ./source.md
Goal: With a corrupt settings file `superclaude eval doctor --check-coverage` and `superclaude eval run` print FAILED with the reason; the log of every evaluation that runs is written to `per-eval/<id>/logs.jsonl` in the run folder on every ending and is named in the row of that evaluation whenever the runner returns an outcome (M2); and a failing step of the harness leaves one `harness_failure` event with its message and traceback in that log.

## Constraints

- Only these files change: `src/superclaude/cli/eval/commands.py`, `src/superclaude/cli/eval/runner.py`, `tests/cli/eval/test_coverage_gate_integration.py`, `tests/cli/eval/test_runner_class.py`, `tests/cli/eval/test_eval_run.py`. Evidence goes under `./artifacts/`.
- Issue 924 also plans edits to `src/superclaude/cli/eval/commands.py`. The changes there stay small: the bodies and docstrings of the two message functions `_format_coverage_summary` and `_format_coverage_missing_roster`, and in `_run_one_spec` one argument of the `EvalRunner(...)` call with the docstring sentence that describes it.
- Not changed: `src/superclaude/cli/eval/coverage.py` (owned by issue 562), `src/superclaude/cli/eval/models.py`, `src/superclaude/cli/eval/run_report.py`, `src/superclaude/cli/eval/isolation.py`, `src/superclaude/cli/eval/artifact_layout.py`, the summary schema, the exit codes, `src/superclaude/cli/eval/pty/CHECKLIST.md`, `src/superclaude/cli/eval/pty/PROVENANCE.md`, `NOTICE`, and the four installed texts of the command `/sc:cli-eval` (`src/superclaude/skills/sc-cli-eval-protocol/SKILL.md`, its `refs/run-pipeline.md`, its `templates/run-report.md`, `src/superclaude/agents/eval-run-reporter.md`). No new field is added to any JSON output: the log is named through the existing `artifacts` mapping of a row.
- When the runner gets no log path, its behaviour is as today (the log goes to `<HOME>/.eval-logs/<id>.jsonl` and is lost when the HOME path is no longer known). The existing tests that read that location (`tests/cli/eval/test_runner_class.py`, `tests/cli/eval/test_signal_handling.py`, `tests/cli/eval/test_pty_lifecycle.py`) are not edited and keep passing.
- The traceback and the message of a failed step are written only to the log file in the local run folder. They are never printed on standard output or stderr and never put into `summary.json`, `summary.md` or the JUnit file.
- Not built: a reason for failures that are raised before the runner starts (they keep only their class name); a real executor; a link to the log in the table rows of `summary.md` (that file lists artifacts only for failed rows, as today); a row link or a `harness_failure` event for an exception raised inside `run_eval` outside its six step blocks (the log file is still written) (M2); a `harness_failure` event for a failing teardown, which keeps only its `teardown_error` event with class and message (M4).
- Known limit, stated and not fixed: when the runner repeats an evaluation (its retry-once option, which `eval run` does not switch on), the file at the log path holds the last attempt only. After a timeout, a step that fails later may leave no `harness_failure` event in the file (M5).
- No real evaluation run and no model call. Tests use substitute executors.
- The pull request text is written at the pull request step, not by a task: one line each for audit findings C-0419, C-0434 and C-0431 (fixed, with the commit), "Refs #1763 (part 05)", and no closing word.
- The machine is busy: while building, run only the test files a task names (`uv run pytest <file> -q`). The full `uv run pytest tests/cli/eval -q`, `make lint` and `uv run ruff format --check src/ tests/` run twice: before the first edit as the baseline (Task 1) and in Task 4 before the commit.
- Use `uv` for every Python command.
- Scheduling: parts 1, 2, 3, 4 and 7 of issue 1763 are merged; this part is built before part 6 and merges before it.

## Phase 1: A corrupt settings file gives FAILED with the reason

## Task 1: Make `_format_coverage_summary` and `_format_coverage_missing_roster` in `src/superclaude/cli/eval/commands.py` print FAILED and the parse error

Source item 1; audit finding C-0419. `coverage_gate` in `src/superclaude/cli/eval/coverage.py` returns a `CoverageResult` whose `parse_error` holds a text when the settings file cannot be read, is not text, is not JSON, or is JSON whose top level is not a mapping; `passed` is then false and `matchers` and `missing` are empty. Today `_format_coverage_summary` (`commands.py:629`) looks at `matchers` first and returns `coverage gate: no in-scope matchers (passed)`, and `_format_coverage_missing_roster` (`commands.py:644`) prints its first line and then an empty list. `doctor` (`commands.py:826`) prints the summary on standard output and, because `passed` is false, the roster on stderr and exits with `COVERAGE_GATE_FAILED_EXIT_CODE` (2). `eval_run` (`commands.py:1709`) prints the roster on stderr and exits with the same code.

Before the first edit, save one run of `uv run pytest tests/cli/eval -q`, `make lint` and `uv run ruff format --check src/ tests/` as `./artifacts/t0-baseline.log`; "passed before" in this plan means this run.

First add two tests to `tests/cli/eval/test_coverage_gate_integration.py`, each parametrized over the three corrupt forms of the settings file, written with `write_bytes` to `clean_host["claude_home"] / "settings.json"`: bytes that are not text (`b"\xff\xfe\x00"`), text that is not JSON (`{not json`), and JSON whose top level is a list (`[]`). Each test computes the expected reason itself by calling `coverage_gate(settings_path=<that file>, suite=())` and reading `parse_error` (so no error text is copied into the test), and asserts that this reason is not empty. Run the file and save the output (the six cases must fail).

- `test_doctor_explains_corrupt_settings(clean_host, form)`: runs `eval doctor --check-coverage --suite <SUITE_FIXTURE>` in process. It asserts: exit code `COVERAGE_GATE_FAILED_EXIT_CODE`; standard output has exactly one line that starts with `coverage gate:`, and that line contains `FAILED` and does not contain `passed`; `result.stderr` starts with `eval doctor: coverage gate FAILED`; `result.stderr` contains the reason; `result.stderr` does not contain `uncovered matcher patterns`.
- `test_run_explains_corrupt_settings(clean_host, allowlisted_output_dir, form)`: runs `eval run --suite <SUITE_FIXTURE> --output-dir <dir under allowlisted_output_dir> --parallel 1` in process. It asserts: exit code `COVERAGE_GATE_FAILED_EXIT_CODE`; `result.stderr` starts with `eval run: coverage gate FAILED`; `result.stderr` contains the reason; the text `passed` is not in `result.stderr`.

Then change the two functions in `src/superclaude/cli/eval/commands.py`, and nothing else in the file:

- `_format_coverage_summary`: when `result.parse_error` is not `None`, checked before the `matchers` check, return `coverage gate: settings file could not be read (FAILED): <parse_error>`. The three existing return values stay as they are.
- `_format_coverage_missing_roster`: when `result.parse_error` is not `None`, return two lines: `<command>: coverage gate FAILED — settings file could not be read:` and, indented by two spaces, the `parse_error` text. Otherwise the text is as today, character for character.
- The docstrings of both functions say what is printed when `parse_error` is set.

Acceptance criteria:
- `./artifacts/t0-baseline.log` holds the output of the three baseline commands, taken before the first edit.
- `./artifacts/t1-red.log` holds the output of `uv run pytest tests/cli/eval/test_coverage_gate_integration.py -q` taken after adding the two tests and before changing `commands.py`: the three cases of `test_doctor_explains_corrupt_settings` and the three cases of `test_run_explains_corrupt_settings` fail, and every other test of the file passes.
- `./artifacts/t1-green.log` holds the output of the same command after the change: all tests of the file pass.
- With `parse_error` set, the summary line contains `FAILED` and the reason and never `passed`; the first roster line starts with `<command>: coverage gate FAILED`; with `parse_error` not set, both functions return the same text as before the change.
- `./artifacts/t1-dependents.log` holds the output of `uv run pytest tests/cli/eval/test_coverage_gate.py tests/cli/eval/test_doctor.py -q` after the change: nothing that passed before fails (these files read the first roster line, the roster of uncovered patterns and the summary line of a host without a settings file).
- `git diff` of `src/superclaude/cli/eval/commands.py` shows changes only inside `_format_coverage_summary` and `_format_coverage_missing_roster`; `git diff` of `src/superclaude/cli/eval/coverage.py` is empty.
- `uv run ruff check` and `uv run ruff format --check` on `src/superclaude/cli/eval/commands.py` and `tests/cli/eval/test_coverage_gate_integration.py` pass.
- Start state: none, reads no runtime id at start: src/superclaude/cli/eval/commands.py:826

## Phase 2: The runner writes its log to a path it is given

## Task 2: Add the optional argument `log_path` to `EvalRunner` in `src/superclaude/cli/eval/runner.py`, write the log there on every ending, and name the log in the outcome

Source item 2 (runner side); audit finding C-0434. `EvalRunner` (`runner.py:712`) collects the events of one evaluation in memory and writes them in `_flush_log` (`runner.py:1220`) to `<HOME>/.eval-logs/<id>.jsonl`. `_flush_log` is called on every ending: from `_execute_once` (`runner.py:880`) after a normal return and before an exception is raised again, from `_handle_timeout` (`runner.py:1026`) and from `_make_interrupted_outcome` (`runner.py:1152`). It asks the HOME object for its path; `HomeIsolation.teardown` (`src/superclaude/cli/eval/isolation.py:660`) clears that path on every call, also when it keeps the folder, so after a timeout, an interrupt or a failed setup the events are thrown away, and on any ending where `run_eval` returns an outcome, a passed evaluation included, no log file is written, because the HOME is torn down first (M1).

First change the helper `make_runner` in `tests/cli/eval/test_runner_class.py` so that it takes two more optional keyword arguments, `log_path` and `cancellation_token` (both default `None`), and passes `cancellation_token` to `EvalRunner` always and `log_path` only when it is not `None` (B1); then add these tests to that file, add only the keyword argument `log_path` to `EvalRunner.__init__`, stored and not used (M3), run the file and save the output (the new tests must fail, every existing test must pass):

- `test_timeout_log_is_written_with_a_real_home(scratch_root, eval_config, run_paths)`: builds a real `HomeIsolation` (eval id `HangReal1`, `home_root=scratch_root`), an executor whose `observe` blocks (`RecordingExecutor(observe_blocker=...)`), a timeout of 0.05 seconds and `log_path = run_paths["run_dir"] / "per-eval" / "HangReal1" / "logs.jsonl"`. It asserts: status `TIMEOUT`; the file at `log_path` exists; its events contain `timeout_fired` and one `outcome` event with status `TIMEOUT`; `outcome.artifacts["logs.jsonl"]` equals `per-eval/HangReal1/logs.jsonl`. The test releases the blocker at the end.
- `test_log_path_gets_the_log_of_a_passed_run(eval_spec, home, eval_config, run_paths)`: a passing run with `log_path` set. It asserts: status `PASS`; the file at `log_path` exists and holds `setup_started` and one `outcome` event; no file exists under `home.home_path / ".eval-logs"`; `outcome.artifacts["logs.jsonl"]` is the path of the log relative to the run folder.
- `test_log_path_gets_the_log_when_setup_fails(eval_spec, home, eval_config, run_paths)`: `home.setup_impl` raises `OSError("no space")`. It asserts: status `ERRORED`; the file at `log_path` exists and holds `setup_started` and one `outcome` event with status `ERRORED`.
- `test_log_path_gets_the_log_on_interrupt(eval_spec, home, eval_config, run_paths)`: two cases in one test. With a cancellation token that is already cancelled, the outcome is `INTERRUPTED` and the file at the first log path holds `interrupted_fired`. With no token and a check that raises `KeyboardInterrupt`, `runner.run` raises `KeyboardInterrupt` and the file at the second log path exists.

Then change `src/superclaude/cli/eval/runner.py`:

- `EvalRunner.__init__` gets the keyword argument `log_path: Optional[Path] = None`, stored as `self._log_path`.
- `_flush_log`: when `self._log_path` is set and the log has at least one event, write the events to `self._log_path` with the existing `_JsonlLog.write_to` and return, whether or not the HOME path is known. When it is not set, the code is as today.
- `run`: before it returns, when `self._log_path` is set and that file exists, replace the outcome by a copy (`dataclasses.replace`) whose `artifacts` holds every earlier entry plus the key `LOGS_JSONL_NAME` (imported from `.artifact_layout`). The value is the path relative to `self._run_dir` in POSIX form (the form `tests/cli/eval/test_artifact_reproducibility.py:250` builds); when the log path does not lie inside the run folder, the value is the path as given.
- The class docstring of `EvalRunner` and the docstring of `_flush_log` say where the log goes with and without `log_path`, and that with a repeated evaluation the file holds the last attempt.

Acceptance criteria:
- `./artifacts/t2-red.log` holds the output of `uv run pytest tests/cli/eval/test_runner_class.py -q` taken after adding the tests and the unused `log_path` argument, before any other change to `runner.py`: the four new tests fail because no file exists at the log path (M3), and every other test of the file passes.
- `./artifacts/t2-green.log` holds the output of the same command after the change: all tests of the file pass.
- With `log_path` set, the file exists after each of these endings: passed, failed setup, timeout with a real `HomeIsolation`, interrupt through the token, and an interrupt that is raised again. With `log_path` not set, no code path of `_flush_log` differs from before the change.
- The outcome that `run` returns names the log under the key `logs.jsonl` only when the file exists; the value is relative to the run folder when the log lies inside it.
- `./artifacts/t2-dependents.log` holds the output of `uv run pytest tests/cli/eval/test_signal_handling.py tests/cli/eval/test_pty_lifecycle.py tests/cli/eval/test_eval_lifecycle.py tests/cli/eval/test_mcp_retry_once.py tests/cli/eval/test_retry_policy.py -q` after the change: nothing that passed before fails (these files build `EvalRunner` or call `run_eval` without a log path, or use the retry option).
- `git diff` of `tests/cli/eval/test_runner_class.py` shows no existing test changed: only `make_runner` gains the two arguments and the new tests are added.
- `uv run ruff check` and `uv run ruff format --check` on `src/superclaude/cli/eval/runner.py` and `tests/cli/eval/test_runner_class.py` pass.

## Phase 3: A failing step leaves its reason in the log

## Task 3: Add the callback `on_harness_failure` to `run_eval` and make `EvalRunner` write one `harness_failure` event

Depends on: Task 2

Source item 3; audit finding C-0431. When a step of `run_eval` (`runner.py:179`) raises, the step calls `state.record_harness_failure(step=..., exc=exc)` (`runner.py:395`; six call sites, for the steps setup, deploy_hooks, spawn, inject, observe and assert, and no caller outside `run_eval`). The method stores the step and the exception; `_classify_outcome` (`runner.py:400`) turns them into status `ERRORED` and the class name. The message and the traceback are lost.

First add two tests to `tests/cli/eval/test_runner_class.py`, run the file and save the output (both must fail):

- `test_failure_event_has_message_and_traceback(eval_spec, home, eval_config, run_paths)`: an executor whose `spawn` raises `RuntimeError("spawn died")`, a runner with `log_path` set. It asserts: status `ERRORED` and `error_class` equal to `builtins.RuntimeError`; the log holds exactly one event named `harness_failure`; its `step` is `spawn`; its `extra` has `error_class` equal to `builtins.RuntimeError`, `message` equal to `spawn died`, and a `traceback` text that contains `Traceback` and `RuntimeError: spawn died`; the event comes before the `outcome` event; the text `spawn died` is not in `json.dumps(outcome.to_dict())`.
- `test_run_eval_reports_a_failed_step_and_survives_a_failing_callback(eval_spec, home, eval_config, run_paths)`: calls `run_eval` directly with the same executor, once with a callback that records its arguments and once with a callback that raises. It asserts: the recording callback was called once with the step `spawn` and the `RuntimeError` object; in both calls the outcome is `ERRORED` with `error_class` equal to `builtins.RuntimeError`.

Then change `src/superclaude/cli/eval/runner.py`:

- `run_eval` gets the keyword argument `on_harness_failure: Optional[Callable[[str, BaseException], None]] = None`, described in its docstring, and passes it to `_LifecycleState`.
- `_LifecycleState` gets the field `on_harness_failure` with default `None`. `record_harness_failure` stores the step and the exception as today and then, when the callback is set, calls it with the step and the exception. An exception raised by the callback is swallowed, the way `_safe_teardown` treats `on_teardown_error`, so a failing callback cannot change the outcome.
- `EvalRunner` gets the constant `EVENT_HARNESS_FAILURE = "harness_failure"` next to the other event names. `_execute_once` passes to `run_eval` a callback that emits one event with that name, the step it was given, and in `extra` the keys `error_class` (module and qualified name of the exception class, the form the outcome uses), `message` (`str(exc)`) and `traceback` (the text of `traceback.format_exception(type(exc), exc, exc.__traceback__)`, joined).

Acceptance criteria:
- `./artifacts/t3-red.log` holds the output of `uv run pytest tests/cli/eval/test_runner_class.py -q` taken after adding the two tests and before the change: both fail and every other test of the file passes.
- `./artifacts/t3-green.log` holds the output of the same command after the change: all tests of the file pass.
- A failing step gives exactly one `harness_failure` event, with step, `error_class`, `message` and `traceback`; an evaluation with no failing step gives none.
- The message and the traceback appear in no field of `EvalOutcome`; `_classify_outcome` is unchanged.
- `./artifacts/t3-dependents.log` holds the output of `uv run pytest tests/cli/eval/test_eval_lifecycle.py tests/cli/eval/test_signal_handling.py tests/cli/eval/test_pty_lifecycle.py -q` after the change: nothing that passed before fails (`test_eval_lifecycle.py` calls `run_eval` without the new argument).
- `uv run ruff check` and `uv run ruff format --check` on `src/superclaude/cli/eval/runner.py` and `tests/cli/eval/test_runner_class.py` pass.

## Phase 4: `eval run` keeps the log in the run folder

## Task 4: Pass `paths.logs_jsonl` as `log_path` in `_run_one_spec`, and record the full checks

Depends on: Task 2, Task 3

Source item 2 (command side) and the acceptance checks. `_run_one_spec` (`commands.py:1452`) allocates the folders of one evaluation with `allocate_per_eval_paths` (line 1500); the result already holds `paths.logs_jsonl`, the path `per-eval/<id>/logs.jsonl` in the run folder, but the `EvalRunner(...)` call (lines 1517-1530) does not get it.

First add two tests to `tests/cli/eval/test_eval_run.py`, run the file and save the output (they must fail):

- `test_run_writes_and_links_the_log(inject_executor, allowlisted_output_dir, keep_home)`, parametrized over `keep_home` false and true: injects an executor whose three methods succeed (exit code 0, the kind `test_injected_executor_still_reports_pass` uses), runs `eval run --suite eval_smoke --output-dir <dir> --parallel 1 --json` in process, with `--keep-home` added in the second case. It asserts: exit code `RUN_CLEAN_EXIT_CODE`; three rows, all `PASS`; for every row, `artifacts["logs.jsonl"]` in the printed JSON and in the `summary.json` of the run folder equals `per-eval/<id>/logs.jsonl`, that file exists in the run folder (found with the helper `_find_run_dir`), and each of its lines parses as JSON with one `outcome` event of status `PASS`; without `--keep-home` the folder `homes` of the run folder has no entry whose name starts with an evaluation id followed by `-`, with `--keep-home` it has one such entry for each of the three evaluations.
- `test_failed_step_leaves_its_reason_in_the_run_folder_log(inject_executor, allowlisted_output_dir)`: injects an executor whose `spawn` raises `RuntimeError("spawn died")` and runs the same command without `--keep-home`. It asserts: exit code `RUN_FAILURES_EXIT_CODE`; every row is `ERRORED` with `error_class` equal to `builtins.RuntimeError`; `per-eval/ES1/logs.jsonl` holds one `harness_failure` event whose `message` is `spawn died` and whose `traceback` is not empty; the `summary.md` of the run folder contains `per-eval/ES1/logs.jsonl`; the text `spawn died` is not in `result.stdout`, not in `result.stderr` and not in the text of `summary.json` and `summary.md`.

Then change `src/superclaude/cli/eval/commands.py`: in `_run_one_spec` add the argument `log_path=paths.logs_jsonl` to the `EvalRunner(...)` call, and add to the docstring of `_run_one_spec` one sentence that says the runner writes its log to `per-eval/<id>/logs.jsonl` in the run folder and names it in the row. Change nothing else in the file.

Then run the full checks and save them.

Acceptance criteria:
- `./artifacts/t4-red.log` holds the output of `uv run pytest tests/cli/eval/test_eval_run.py -q` taken after adding the tests and before changing `commands.py`: both cases of `test_run_writes_and_links_the_log` and `test_failed_step_leaves_its_reason_in_the_run_folder_log` fail, and every other test of the file passes.
- `./artifacts/t4-green.log` holds the output of the same command after the change: all tests of the file pass, `test_injected_executor_still_reports_pass` and `test_untagged_stand_in_executor_never_reports_pass` among them.
- After a run with a substitute executor, `per-eval/<id>/logs.jsonl` exists and is named in the row of the evaluation with and without `--keep-home`; the temporary HOME of a passed evaluation exists only with `--keep-home`.
- A row that did not run (the stand-in executor, or `--no-pty`) has no `logs.jsonl` entry and no log file, as before, because it returns before any `EvalRunner` is built (M6); `test_run_without_executor_never_reports_pass` and `test_run_no_pty_full_suite_skips_every_eval` pass unchanged.
- `git diff` of `src/superclaude/cli/eval/commands.py` shows, outside `_format_coverage_summary` and `_format_coverage_missing_roster`, only the one new argument and the docstring sentence in `_run_one_spec` (M6).
- `./artifacts/final-checks.log` holds the output of `uv run pytest tests/cli/eval -q`, `make lint` and `uv run ruff format --check src/ tests/`, run with all tasks' changes in place; all three pass. Any failure stops the task and is reported (B2).
- `./artifacts/final-files.txt` holds the output of `git status --porcelain --no-renames -- . ':!.dev'`; it lists no file outside the five named in the first Constraints line.
- `./artifacts/final-src-refs.txt` holds the output of `git grep -n -E "log_path|on_harness_failure|harness_failure" -- src`; `log_path` is passed once in `commands.py`, and `on_harness_failure` appears only in `runner.py`.
- Start state: none, reads no runtime id at start: src/superclaude/cli/eval/commands.py:1709
