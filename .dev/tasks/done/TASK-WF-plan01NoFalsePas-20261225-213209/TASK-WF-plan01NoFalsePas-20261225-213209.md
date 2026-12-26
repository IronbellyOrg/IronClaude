---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-plan01NoFalsePas-20261225-213209
version: "1"
priority: Medium
created_date: "2026-12-25"
---

# An evaluation that did not run is never reported as PASS

Source: ./source.md
Goal: When no executor is connected, `superclaude eval run` reports every evaluation as SKIPPED with a reason that says it did not run and is not authoritative, prints its warning on stderr with and without `--json`, and the two guides say what such a row means; the shared test fixtures that later parts reuse exist.

## Constraints

- Owner answer on how a not-run evaluation is reported, given in chat to the coordinator on 2026-12-25 at 20:41 UTC and relayed by the coordinator (message msg_ffa639bb0bef). The question put to the owner was: until the evaluation tool can really run evaluations, should `superclaude eval run` report each evaluation as skipped or as errored. The owner's own words, verbatim: "eval tool reports as skipped". So the shipped value of `_NOT_RUN` is the SKIPPED one. The ERRORED value is never shipped; it appears only as the second value in the test `test_not_run_status_is_one_switch`.
- Only these files change: `src/superclaude/cli/eval/commands.py`, `tests/cli/eval/conftest.py`, `tests/cli/eval/test_eval_run.py`, `tests/cli/eval/test_no_pty_exclusion.py`, `docs/eval/runtime.md`, `docs/eval/validation-commands.md`. Evidence goes under `./artifacts/`.
- Issue 924 also plans edits to `src/superclaude/cli/eval/commands.py`. The changes there stay small: one constant, one value read once, one branch in `run_one`, the warning condition, and the comments and docstrings that describe them.
- Not changed: the rule in `src/superclaude/cli/eval/runner.py` that an empty list of checks is PASS; `src/superclaude/cli/eval/coverage.py`; `src/superclaude/cli/eval/models.py`; the summary schema; `src/superclaude/cli/eval/pty/CHECKLIST.md`, `src/superclaude/cli/eval/pty/PROVENANCE.md`, `NOTICE`. No new field is added to any JSON output. The class `_NullLifecycleExecutor`, the function `_resolve_executor_factory` and its tag `produces_null_executor` stay.
- Not built: a real executor; connecting the checks of a suite file; `--no-mcp`.
- No real evaluation run and no model call. A run without an executor starts no model and is allowed.
- Texts outside the allowed files that describe the warning (`docs/user-guide/eval-pipeline.md`, `src/superclaude/agents/eval-run-reporter.md`, the files of `src/superclaude/skills/sc-cli-eval-protocol/`) are not changed here; the pull request names them as a follow-up.
- The pull request text is written at the pull request step, not by a task: one line for audit finding C-0379 (fixed, with the commit), the `summary.json` saved by Task 5, "Refs" with sub-issue 1828 and with issue 1763, and no closing word.
- The machine is busy: while building, run only the test files a task names (`uv run pytest <file> -q`). The full `uv run pytest tests/cli/eval -q`, `make lint` and `uv run ruff format --check src/ tests/` run twice: before the first edit as the baseline (Task 1, R2:M4) and in Task 5 before the commit.
- Use `uv` for every Python command.
- (R2:M3) Scheduling: this part may be built beside parts 2, 3, 4 and 7 of issue 1763, must not be built beside parts 5 and 6 (they need it), and merges first.

## Phase 1: Shared test fixtures

## Task 1: Move the fixture `clean_claude_home` to `tests/cli/eval/conftest.py`, add the fixture `inject_executor` there, and add the guard test `test_injected_executor_still_reports_pass`

Source items 6 and the fourth row of the test table. `tests/cli/eval/test_eval_run.py` defines the fixture `clean_claude_home(monkeypatch, tmp_path)` (it replaces `Path.home` with a function that returns `tmp_path`, so the coverage check of `eval run` does not read the developer's own settings file). It is used only in that file. Parts 5 and 6 of issue 1763 need it, and a second fixture, in other test files.

(R2:M4) Before the first edit, save one run of `uv run pytest tests/cli/eval -q`, `make lint` and `uv run ruff format --check src/ tests/` as `./artifacts/t0-baseline.log`; "passed before" in this plan means this run.

Move the fixture, with its docstring, unchanged from `tests/cli/eval/test_eval_run.py` to `tests/cli/eval/conftest.py` (pytest finds it by name, so the tests in `test_eval_run.py` that request it need no edit). Remove from `test_eval_run.py` only what the move leaves unused.

Add the fixture `inject_executor` to `tests/cli/eval/conftest.py`. It requests `clean_claude_home` and `monkeypatch`, so every test that uses it is shielded from the developer's settings. It returns a function that takes one argument, a callable that builds an executor (an object with the methods `spawn`, `inject` and `observe` of the `LifecycleExecutor` protocol). That function replaces `superclaude.cli.eval.commands._resolve_executor_factory` (with `monkeypatch.setattr`) by a function returning a factory that accepts any keyword arguments, returns a new executor from the callable, and does not carry the attribute `produces_null_executor`. Its docstring says what it is for and that the factory is untagged on purpose.

Add the test `test_injected_executor_still_reports_pass(inject_executor, allowlisted_output_dir)` to `tests/cli/eval/test_eval_run.py`. It injects `commands_module._NullLifecycleExecutor` as the executor builder (the same canned behaviour as today, but through an untagged factory), runs `eval run --suite eval_smoke --output-dir <dir under allowlisted_output_dir> --parallel 1 --json` in process with `CliRunner` and `catch_exceptions=False`, and asserts: exit code `RUN_CLEAN_EXIT_CODE`; standard output (`result.stdout`) parses as JSON; the JSON has exactly three rows (R2:M2); every row has status `PASS`; `totals.passed` is 3; the text `NullLifecycleExecutor` is not in `result.stderr`. This is a guard: it passes before and after the product change of Task 3.

Acceptance criteria:
- (R2:M4) `./artifacts/t0-baseline.log` holds the output of the three baseline commands, taken before the first edit.
- `tests/cli/eval/conftest.py` defines `clean_claude_home` and `inject_executor`; `tests/cli/eval/test_eval_run.py` no longer defines `clean_claude_home`, and the fixture's body and docstring are the same text as before the move.
- `inject_executor` requests `clean_claude_home`; the factory it installs has no attribute `produces_null_executor`.
- `./artifacts/t1-eval-run.log` holds the output of `uv run pytest tests/cli/eval/test_eval_run.py -q` after the change: every test that passed before still passes, and `test_injected_executor_still_reports_pass` passes.
- `./artifacts/t1-collect.log` holds the output of `uv run pytest tests/cli/eval --collect-only -q` after the change and shows no collection error (the moved fixture is visible to every file of the folder).
- `uv run ruff check tests/cli/eval/conftest.py tests/cli/eval/test_eval_run.py` and `uv run ruff format --check` on the same two files pass.

## Phase 2: An existing test reads standard output only

## Task 2: Make `tests/cli/eval/test_no_pty_exclusion.py` parse `result.stdout`, not `result.output`

Source item 7. The test in `tests/cli/eval/test_no_pty_exclusion.py` that runs `eval run ... --no-pty --max-disk-mb 0 --json` with `_run_one_spec` replaced by a function that raises, then calls `json.loads(result.output)`. With the locked click version (8.5.1, `uv.lock`), `result.output` holds standard output and standard error mixed. Today the warning of `eval run` is not printed under `--json`, so the mix is clean JSON. Task 4 prints the warning on stderr under `--json` too; the mixed text then no longer parses. Change that one call to `json.loads(result.stdout)`. The failure message of the exit-code assertion just above it may keep `result.output`. Change nothing else in the file.

Acceptance criteria:
- In `tests/cli/eval/test_no_pty_exclusion.py` the JSON of the run is parsed from `result.stdout`; `git diff` of the file shows only that call changed.
- `./artifacts/t2-no-pty.log` holds the output of `uv run pytest tests/cli/eval/test_no_pty_exclusion.py -q` after the change: the same tests pass as before.

## Phase 3: The not-run row and the warning

## Task 3: Add the constant `_NOT_RUN` to `src/superclaude/cli/eval/commands.py` and return a not-run row from `run_one` when no executor is connected

Depends on: Task 1

Source items 1, 2 and 4; audit finding C-0379. Today `eval_run` in `src/superclaude/cli/eval/commands.py` calls `_resolve_executor_factory()`, which returns a factory for the stand-in `_NullLifecycleExecutor` and tags it with `produces_null_executor = True`. The closure `run_one(spec)` first handles `--no-pty` (a row with status SKIPPED and reason `--no-pty`) and otherwise calls `_run_one_spec`, which makes a per-evaluation folder and a temporary HOME and runs the stand-in. The stand-in returns exit code 0 and there are no checks, so every row is PASS.

First add two tests to `tests/cli/eval/test_eval_run.py`, run the file and save the output (they must fail):

- `test_run_without_executor_never_reports_pass(clean_claude_home, allowlisted_output_dir)`: with `superclaude.cli.eval.commands._run_one_spec` replaced by a function that raises `AssertionError` (the pattern `tests/cli/eval/test_no_pty_exclusion.py` already uses), runs `eval run --suite eval_smoke --output-dir <dir> --json` in process. It asserts: exit code `RUN_CLEAN_EXIT_CODE`; the printed JSON has exactly three rows (R2:M2); no row of the printed JSON (`result.stdout`) has status `PASS`; `totals.passed` is 0; every row's status equals `commands_module._NOT_RUN["status"]`; the folder `homes` of the run folder (found with the file's helper `_find_run_dir`) has no entry; every row's `skip_reason` in the `summary.json` of the run folder contains `not authoritative`; the text of `summary.md` in the run folder contains `not authoritative`.
- `test_not_run_status_is_one_switch(value, ...)`, parametrized over the two values `{"status": "SKIPPED", "skip_reason": "not run: no executor is connected to eval run; this result is not authoritative"}` and `{"status": "ERRORED", "error_class": "builtins.NotImplementedError"}`: sets `commands_module._NOT_RUN` to the value with `monkeypatch.setattr`, runs the same command, and asserts for SKIPPED exit code `RUN_CLEAN_EXIT_CODE`, every row's `skip_reason` equal to the text and `error_class` null; for ERRORED exit code `RUN_FAILURES_EXIT_CODE`, every row's `error_class` equal to `builtins.NotImplementedError` and `skip_reason` null; and in both cases that the printed JSON has exactly three rows (R2:M2) and is valid against the summary schema (`Draft202012Validator(load_summary_schema())` with `load_summary_schema` from `superclaude.cli.eval.schemas`, the validator the file `tests/cli/eval/test_summary_schema.py` uses).

Then change `src/superclaude/cli/eval/commands.py`:

- Add at module level, next to `_resolve_executor_factory`, the constant `_NOT_RUN: dict[str, Any]` with the two keys `"status": "SKIPPED"` and `"skip_reason": "not run: no executor is connected to eval run; this result is not authoritative"`. A short comment says that this constant is the only place where the owner's choice of issue 1763 is written, and gives the other value (`{"status": "ERRORED", "error_class": "builtins.NotImplementedError"}`) as a comment.
- In `eval_run`, directly after `executor_factory = _resolve_executor_factory()`, read the tag once: `no_executor = getattr(executor_factory, "produces_null_executor", False)`.
- In `run_one`, after the `--no-pty` branch and before the call of `_run_one_spec`: when `no_executor` is true, return `EvalOutcome(eval_id=spec.id, title=spec.title, duration_sec=0.0, **_NOT_RUN)`. The `--no-pty` branch stays first, so its rows keep the reason `--no-pty`. A factory without the tag reaches `_run_one_spec` exactly as today.
- Correct the two docstrings that now say something untrue: step 3 of the docstring of `_run_one_spec` (it says every evaluation that is not skipped by `--no-pty` returns PASS through the stand-in) and the docstring of `_NullLifecycleExecutor` where it describes when its methods run. Both now say that `eval run` does not call the stand-in: with the tagged factory `run_one` returns the not-run row first. (R2:M5) Also correct the docstring of `eval_run`, the help text of `eval run` (`commands.py:1699-1700` says each spec runs in its own per-eval HOME; a not-run row gets none), and the docstring of `_resolve_executor_factory` (`commands.py:1420-1422` ties the tag to the warning only; it now also selects the not-run row).

Totals and the exit code follow from the status through the existing code (`_compute_run_stats` and the exit-code lines at the end of `eval_run`); they are not edited.

Acceptance criteria:
- `./artifacts/t3-red.log` holds the output of `uv run pytest tests/cli/eval/test_eval_run.py -q` taken after adding the two tests and before changing `commands.py`: `test_run_without_executor_never_reports_pass` and both cases of `test_not_run_status_is_one_switch` fail, and every other test of the file passes.
- `./artifacts/t3-green.log` holds the output of the same command after the change: all tests of the file pass, `test_injected_executor_still_reports_pass` among them.
- `src/superclaude/cli/eval/commands.py` holds exactly one definition of `_NOT_RUN`, with status `SKIPPED` and the reason text of the source, word for word; the status and reason of a not-run row are written nowhere else in the file.
- `no_executor` is assigned once in `eval_run`, directly after `executor_factory` (B1: the old read in the warning condition stays until Task 4).
- A run with `--no-pty` still gives rows with `skip_reason` equal to `--no-pty`: `test_run_no_pty_full_suite_skips_every_eval` and `test_run_real_suite_no_pty_skips_e1_and_exits_clean` in `tests/cli/eval/test_eval_run.py` pass unchanged.
- `./artifacts/t3-dependents.log` holds the output of `uv run pytest tests/cli/eval/test_no_pty_exclusion.py tests/cli/eval/test_orchestrator.py tests/cli/eval/test_exit_codes.py tests/cli/eval/test_retention_policy.py tests/cli/eval/test_single_command.py tests/cli/eval/test_home_isolation_extend.py -q`: nothing that passed before fails (these files call or replace `_run_one_spec` or `_resolve_executor_factory`, or run the command).
- `git diff` of `src/superclaude/cli/eval/commands.py` shows no change outside the constant, the one read of the tag, the branch in `run_one` and the docstrings named above (R2:M5).
- Start state: none, reads no runtime id at start: src/superclaude/cli/eval/commands.py:1681

## Task 4: Print the warning of `eval run` on stderr with and without `--json`

Depends on: Task 2, Task 3

Source item 3. In `eval_run` in `src/superclaude/cli/eval/commands.py` the warning `eval run: WARNING: _NullLifecycleExecutor active — non-production executor selected; run results MUST NOT be treated as authoritative.` is printed with `click.echo(..., err=True)` only when the factory carries the tag and `--json` is not given. The comment block above the condition says that `--json` must suppress it because the test runner mixes stderr into standard output. That is no longer the reason to hide it: the warning goes to stderr, standard output stays valid JSON, and tests read `result.stdout`.

First add the test `test_json_run_prints_the_warning_on_stderr(clean_claude_home, allowlisted_output_dir)` to `tests/cli/eval/test_eval_run.py`: it runs `eval run --suite eval_smoke --output-dir <dir> --json` in process and asserts that `NullLifecycleExecutor` is in `result.stderr` and that `json.loads(result.stdout)` succeeds. Run the file and save the output (the test must fail). Then change the condition to `if no_executor:` (the value Task 3 reads once), keep the warning text unchanged, and rewrite the comment block above it: the warning is printed once per run on stderr, with and without `--json`; the tag is read from the factory without building an executor; a factory without the tag prints no warning.

Acceptance criteria:
- `./artifacts/t4-red.log` holds the output of `uv run pytest tests/cli/eval/test_eval_run.py -q` taken after adding the test and before the change: `test_json_run_prints_the_warning_on_stderr` fails and every other test of the file passes.
- `./artifacts/t4-green.log` holds the output of the same command after the change: all tests pass, among them `test_run_emits_warning_when_null_lifecycle_executor_active` (the warning without `--json`), `test_run_json_emits_summary_to_stdout` (standard output is still JSON) and `test_injected_executor_still_reports_pass` (no warning for an untagged factory).
- The warning text in `src/superclaude/cli/eval/commands.py` is unchanged, character for character; the condition no longer mentions `as_json`; the comment above it no longer says that `--json` suppresses the warning.
- `./artifacts/t4-no-pty.log` holds the output of `uv run pytest tests/cli/eval/test_no_pty_exclusion.py -q` after the change: all tests pass (the file parses `result.stdout` since Task 2).
- Start state: none, reads no runtime id at start: src/superclaude/cli/eval/commands.py:1681

## Phase 4: The guides say what a not-run row means

## Task 5: Correct `docs/eval/validation-commands.md` and `docs/eval/runtime.md`, and record the acceptance run and the full checks

Depends on: Task 4 (F1)

Source item 5 and the acceptance checks.

`docs/eval/validation-commands.md` lists four commands a release candidate must run and says each must produce exit code 0. Command 4 is `uv run superclaude eval run --suite real --eval E1`. After Task 3 that command exits 0 while nothing ran. Change the document so that command 4 has a second condition: the `summary.json` of the run holds at least one evaluation with status PASS; exit code 0 alone is not enough. Mark command 4 as not met today and until a real executor exists: the run exits 0, every row is SKIPPED with the reason `not run: no executor is connected to eval run; this result is not authoritative`, and nothing passed. Put this in every place of the document that states the expectation for command 4, so the document does not contradict itself: the contract sentence of section 1 (all four must produce exit 0), row 4 of the table in section 1, section 2.4 (purpose, observed result and status), the row "All 4 commands exit 0 on the current tree" of the acceptance map in section 4, and in section 5 the impact text of blocker B2 and the closure path. (R2:M1) Also correct the status line at line 5, the sentence at line 149 and the recommended follow-up at line 161, which name no condition for full attestation beyond blockers B1 and B2 (a real executor is needed too), and the comment at line 177, which must say that command 4 also needs a PASS row (line numbers before the edit). Keep the historical notes; add, do not rewrite history.

`docs/eval/runtime.md`, section "`_NullLifecycleExecutor` stderr WARNING": say that the warning is printed on stderr with and without `--json`; that while no executor is connected each evaluation is reported as SKIPPED with the reason text above in `skip_reason` (so it appears in `summary.json`, `summary.md` and the JUnit file), that no temporary HOME is made for it, and that exit code 0 of such a run does not mean the evaluations passed; that rows skipped by `--no-pty` keep the reason `--no-pty`. Name the tests `test_run_without_executor_never_reports_pass` and `test_json_run_prints_the_warning_on_stderr` in `tests/cli/eval/test_eval_run.py` beside the test the section already names. Remove the sentence that results of the stand-in must not be treated as authoritative only if it would now contradict the new text; otherwise keep it.

Then record the acceptance run of the source. Make a new temporary folder for HOME and a new folder under `/tmp/eval-runs/` for the output, and run `uv run superclaude eval run --suite eval_smoke --json --output-dir <that output folder>` with `HOME` set to the temporary folder, standard output and stderr saved to separate files. If `uv` cannot start with the empty HOME, set `UV_CACHE_DIR` to the value `uv cache dir` prints under the normal HOME, and say so in the evidence file. (R2:M6) With the same HOME, also run command 4 (`uv run superclaude eval run --suite real --eval E1 --output-dir <a second new folder under /tmp/eval-runs/>`), and write the observed result of command 4 in section 2.4 of `docs/eval/validation-commands.md` from this run. Remove the temporary folders afterwards.

Acceptance criteria:
- `docs/eval/validation-commands.md` states for command 4 the condition "at least one evaluation with status PASS, not only exit code 0" and marks command 4 as not met until a real executor exists; no place of the document still says that exit code 0 alone satisfies command 4.
- `docs/eval/runtime.md` says that the warning is printed with and without `--json`, what a not-run row is (status, reason text word for word, no temporary HOME, exit code 0 is not a pass) and that `--no-pty` rows keep their reason.
- `./artifacts/t5-acceptance-stdout.json` holds the standard output of the acceptance run: it parses as JSON, has three rows (ES1, ES2, ES3), no row has status PASS, and every row's `skip_reason` contains `not authoritative`. `./artifacts/t5-acceptance-stderr.txt` holds the stderr of the same run and contains the warning. `./artifacts/t5-acceptance-summary.json` is a copy of the `summary.json` the run wrote (for the pull request), and `./artifacts/t5-acceptance-summary.md` a copy of its `summary.md`, whose text contains `not authoritative`. `./artifacts/t5-acceptance.md` records the exact command, the exit code (0) and whether `UV_CACHE_DIR` was set.
- (R2:M6) `./artifacts/t5-command4.md` records the exact command 4 that was run, its standard output, standard error and exit code; the observed result in section 2.4 of the guide matches it.
- (F1) `./artifacts/final-checks.log` holds the output of `uv run pytest tests/cli/eval -q`, `make lint` and `uv run ruff format --check src/ tests/`, run with all tasks' changes in place; all three pass, except failures that `./artifacts/t0-baseline.log` already shows in files outside the six named in the second Constraints line (R2:M4).
- (F1) `./artifacts/final-files.txt` holds the output of `git status --porcelain --no-renames -- . ':!.dev'`; it lists no file outside the six named in the second Constraints line.
- (F1) `./artifacts/final-src-refs.txt` holds the output of `git grep -n -E "produces_null_executor|_NOT_RUN" -- src tests`; `_NOT_RUN` is defined once and used in `run_one`, and the tag is set once and read once.
