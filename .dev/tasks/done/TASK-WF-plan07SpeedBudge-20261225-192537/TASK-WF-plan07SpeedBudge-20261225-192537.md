---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-plan07SpeedBudge-20261225-192537
version: "1"
priority: Medium
created_date: "2026-12-25"
---

# The speed budget test can fail, and the review-panel test is in its right folder

Source: ./source.md
Goal: The home-setup speed test of the evaluation harness fails with an assertion error when its budget is exceeded, instead of reporting an expected failure, and the review-panel test file sits in `tests/cli/reflect/` with its timing entry renamed and in sorted place.

## Constraints

- Only these files change: `tests/cli/eval/test_perf_home_setup.py`, `tests/cli/eval/test_panel_slots.py` (moved away), `tests/cli/reflect/test_panel_slots.py` (the moved file), `tests/ci_support/timings.json`. Evidence goes under `./artifacts/`.
- No file under `src/` changes. `BUDGET_SEC`, `N_PARALLEL` and `N_ITERATIONS` in `tests/cli/eval/test_perf_home_setup.py` keep their values (2.0, 15, 30).
- The moved file's content is not edited: the move is a pure rename.
- In `tests/ci_support/timings.json` only the one entry of the moved file changes (its key and its position); no number in the file changes and no other entry moves.
- No real evaluation run and no model call.
- The machine is busy: while building, run only the test files a task names (`uv run pytest <file> -q`). The full `uv run pytest tests/cli/eval -q`, `make lint` and `uv run ruff format --check src/ tests/` run once, before the commit.
- Use `uv` for every Python command.

## Phase 1: The speed budget decides

## Task 1: Remove the `pytest.xfail` call from `tests/cli/eval/test_perf_home_setup.py` and add a test that an exceeded budget is a failure

Audit finding C-1048. `test_home_setup_p50_p95_under_15_parallel(tmp_path)` in `tests/cli/eval/test_perf_home_setup.py` measures the median time of `HomeIsolation.setup` and writes a report. Just before its final `assert p50 <= BUDGET_SEC`, an `if p50 > BUDGET_SEC:` block calls `pytest.xfail(...)`, so an exceeded budget is reported as an expected failure and the assertion can never fail. The function reads the module constants `BUDGET_SEC` and `N_ITERATIONS` when it runs, so a test can replace them with `monkeypatch.setattr` on the module.

First add the test `test_exceeded_budget_is_a_failure(tmp_path, monkeypatch)` to the same file, run the file and save the output. The test sets the module's `BUDGET_SEC` to a value below zero (for example `-1.0`) and `N_ITERATIONS` to `1`, removes the environment variable `T02_15_PERF_REPORT` with `monkeypatch.delenv(..., raising=False)` so the report goes to `tmp_path`, and calls `test_home_setup_p50_p95_under_15_parallel(tmp_path)` directly. It asserts that the call raises `AssertionError` whose message contains `NFR-PERF1 budget breached`. An expected-failure signal is not an `AssertionError`: `pytest.xfail` raises `pytest.xfail.Exception`, which would pass through `pytest.raises(AssertionError)` and make this new test report itself as an expected failure. So the test catches `pytest.xfail.Exception` around the call and turns it into a failure with `pytest.fail(...)`.

Then change the benchmark: delete the comment block and the `if p50 > BUDGET_SEC: pytest.xfail(...)` block that stand between the two sanity assertions and the final `assert p50 <= BUDGET_SEC`, and replace the comment with one that says the assertion decides. Keep the report being written before the assertion. Put the facts the deleted reason text carried (the p95 value, the sample count and the report path) into the message of the final assertion, so a failure still tells where the report is. Correct the texts that describe the old behaviour: the "Budget assertion" section of the module docstring (it says the test xfails on a slow host) and step 5 of the docstring of `test_home_setup_p50_p95_under_15_parallel` (it says the test xfails and mentions an unused wrapper). Both now say that an exceeded budget fails the test and that the report is written first. `pytest` stays imported (the file's other tests use `pytest.MonkeyPatch`).

Acceptance criteria:
- `./artifacts/t1-red.log` holds the output of `uv run pytest tests/cli/eval/test_perf_home_setup.py -q` taken after adding the new test and before changing the benchmark; it shows `test_exceeded_budget_is_a_failure` failing (not xfailed) and the three existing tests passing.
- `./artifacts/t1-green.log` holds the output of the same command after the change: 4 passed, none xfailed.
- `tests/cli/eval/test_perf_home_setup.py` holds no call of `pytest.xfail(` in `test_home_setup_p50_p95_under_15_parallel`; the only mention of `pytest.xfail` left in the file is the `pytest.xfail.Exception` catch in the new test.
- The module docstring and the docstring of `test_home_setup_p50_p95_under_15_parallel` no longer say that the test xfails on a slow host; they say an exceeded budget fails.
- `BUDGET_SEC`, `N_PARALLEL` and `N_ITERATIONS` are unchanged, and the report is still written before the budget assertion.
- The failure message of the budget assertion names p50, the budget, p95, the sample count and the report path.

## Phase 2: The review-panel test is in its folder

## Task 2: Move `tests/cli/eval/test_panel_slots.py` to `tests/cli/reflect/test_panel_slots.py` with `git mv` and rename its entry in `tests/ci_support/timings.json`

Audit finding C-1537. `tests/cli/eval/test_panel_slots.py` tests `superclaude.cli.review.panel` (the review panel), not the evaluation harness. Its only reference outside `.dev` is its entry in `tests/ci_support/timings.json` (the record of test durations that `scripts/ci_selection.py` uses to spread test files over the test shards). The file computes the repository root as `Path(__file__).resolve().parents[3]`; `tests/cli/reflect/` is at the same depth as `tests/cli/eval/`, so the value is the same after the move and the file needs no edit.

Before the move, save the output of `git grep -n -F 'test_panel_slots' -- . ':!.dev' ':!.claude-audit'` to `./artifacts/t2-grep-before.txt` and the output of `uv run pytest tests/cli/eval/test_panel_slots.py -q` to `./artifacts/t2-before.log` (31 tests pass today). Then run `git mv tests/cli/eval/test_panel_slots.py tests/cli/reflect/test_panel_slots.py`. In `tests/ci_support/timings.json`, remove the entry with the key `tests/cli/eval/test_panel_slots.py` from its place between `tests/cli/eval/test_orchestrator.py` and `tests/cli/eval/test_parallel_15.py`, and insert it with the key `tests/cli/reflect/test_panel_slots.py` and the same two values (`items` 31, `seconds` 0.176) between `tests/cli/reflect/test_panel_engine.py` and `tests/cli/reflect/test_preflight_phase_complete.py`, in the file's existing indentation. Update every other hit the saved search shows, if there is one (today the timing entry is the only hit).

Depends on: Task 1 (F1)

Acceptance criteria:
- `./artifacts/t2-grep-before.txt` holds the search output taken before the move; every path it lists is updated.
- `tests/cli/eval/test_panel_slots.py` no longer exists and `tests/cli/reflect/test_panel_slots.py` does; `git status` shows the change as a rename and `git diff --cached -M --stat` (after staging) shows no content change in the moved file.
- `./artifacts/t2-after.log` holds the output of `uv run pytest tests/cli/reflect/test_panel_slots.py -q`: the same number of tests passes as in `./artifacts/t2-before.log` (31).
- `./artifacts/t2-grep-after.txt` holds the output of the same search after the change: its only hit is the entry `tests/cli/reflect/test_panel_slots.py` in `tests/ci_support/timings.json`.
- `tests/ci_support/timings.json` still parses as JSON, has the same number of entries as before, its keys are in the same sorted order rule as before (the new key sits between `tests/cli/reflect/test_panel_engine.py` and `tests/cli/reflect/test_preflight_phase_complete.py`), and its diff shows only the removal of the old four lines and the insertion of the four new ones.
- `uv run pytest tests/ci_support/test_selection_partition.py tests/ci_support/test_selection_check.py tests/docs/test_test_suite_and_ci_page.py -q` passes (the tests that read the timing record and the page that names it); output in `./artifacts/t2-ci-support.log`.
- (F1) With both tasks' changes in place and before the commit, `./artifacts/final-checks.log` holds the output of `uv run pytest tests/cli/eval -q`, `make lint` and `uv run ruff format --check src/ tests/`; all three pass.
- (F1) `./artifacts/final-files.txt` holds the output of `git status --porcelain --no-renames -- . ':!.dev'`; it lists no file outside the four named in the first Constraints line.
