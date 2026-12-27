---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261227-064739
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Run the local full test suite in parallel

Source: ./source.md
Goal: `make test` runs the suite with parallel workers, runs the not-parallel-safe files in a separate serial step, collects the same tests as before, and one measured parallel run is reported beside a serial run of the same code.

## Constraints

- Exclude, skip or weaken no test to get a pass. The only file left out of the parallel step is one that the serial step runs.
- Do not change which tests the hosted checks run. The install and run lines of `.github/workflows/test.yml` and `.github/workflows/ci-trial.yml` stay as they are.
- Do not edit `CLAUDE.md` or `docs/developer-guide/technical-architecture.md`: their `make test` lines stay true and their text is hash-pinned.
- Ask the coordinator before each full run of the suite (`make test` or a bare `pytest`); at most two full runs at a time on this machine.
- File no follow-up issue.

## Phase 1: The parallel runner is a development dependency

## Task 1: Add pytest-xdist to the dev extra

Add `pytest-xdist>=3.5,<4` to the `dev` extra in `pyproject.toml`, regenerate `uv.lock` with `uv lock`, and add `execnet`, `pytest-xdist` and `py-cpuinfo2` (F1) to `scripts/dependency_baseline.txt` (the allow-list read by `scripts/verify_deps.py`), in the file's existing order. Three texts then become false and are corrected: the install-step comment in `.github/workflows/test.yml` (about line 79) and its twin in `.github/workflows/ci-trial.yml` (about line 46) that say xdist is not in the dev extra, and the module docstring of `tests/ci_support/test_record_xdist.py` (lines 6-7).

Acceptance criteria:
- Copy `uv.lock` aside before editing `pyproject.toml` (git ignores it, `.gitignore:231`, so there is no committed base; never force-add it). `uv lock --check` passes, and compared with that copy the lock adds only pytest-xdist and its own requirement execnet (no other package changes version) (F3).
- After `uv run --extra dev`, `make verify-deps` passes with `py-cpuinfo2` on the allow-list (F1).
- `uv run --extra dev pytest tests/identity/test_ci_trial_workflow.py tests/identity/test_workflow_aggregators.py tests/identity/test_split_graph_wired.py tests/ci_support/test_record_xdist.py` passes.
- Only comments change in the two workflow files.

## Phase 2: `make test` runs in parallel

## Task 2: Split the test target into a parallel step and a serial step

Depends on: Task 1

In `Makefile`, add a variable `SERIAL_TESTS := tests/cli/test_verify_sync_hooks.py` and make the `test` target run two steps with `uv run --extra dev pytest` (the extra guarantees xdist in a fresh checkout): first `-n auto --dist worksteal` with one `--ignore=` for each `SERIAL_TESTS` entry, then `pytest $(SERIAL_TESTS)` without `-n`. The second step runs even when the first fails, and the target exits non-zero when either fails.

Add `tests/ci_support/test_local_test_target.py`. It runs `make test` with a stand-in `uv` first on `PATH` that records its arguments and returns a chosen exit code (clear `MAKEFLAGS`, `MFLAGS` and `MAKELEVEL` in the child), so no real suite runs. Also update the comment and message about who runs the file serially in `tests/cli/test_verify_sync_hooks.py` (about lines 46-53) to name `make test` too.

Covers: REQ-1969001

Acceptance criteria:
- The new test shows: exactly two runs, in order; the paths ignored by the parallel run equal the paths run by the serial run; those paths include every `serial-only` entry of `tests/ci_support/lanes.yaml`; the serial run has no `-n`; a failing first run still starts the second; a failure in either run makes the target fail; both succeeding makes it succeed.
- The node ids of `pytest --collect-only -q` for the old command equal the union of the ids of the two new steps, with no id in both; both sides are collected on the same tree after the dev extra is installed (F6). The counts are written to `./artifacts/t2-collection.md`.
- `make ci-check` passes with the new test file.
- `uv run --extra dev pytest tests/ci_support/test_local_test_target.py tests/ci_support/test_serial_guard.py tests/docs/test_test_suite_and_ci_page.py` passes.
- Start state: none, reads no runtime id at start: Makefile:14

## Phase 3: The documents say what the target does

## Task 3: Correct the statements about `make test`

Depends on: Task 2

`make test` is no longer the same as a bare `uv run pytest`. Correct that statement in `docs/developer-guide/testing-debugging.md` (about line 347) and in `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md` (about lines 305, 442 and 1050), and in `PROJECT_INDEX.md` (about line 107, F5). In `docs/developer-guide/test-suite-and-ci.md`, in the recording section (about lines 79-81), say that `make test` runs a parallel step and then the serial files, that neither records anything without `--ci-record`, and that the worker count can be lowered with xdist's `PYTEST_XDIST_AUTO_NUM_WORKERS` environment variable.

Acceptance criteria:
- No line in the four files (F5) says that `make test` runs the same command as `uv run pytest`.
- `uv run --extra dev pytest tests/docs/test_test_suite_and_ci_page.py` passes.
- Start state: none, reads no runtime id at start: docs/developer-guide/test-suite-and-ci.md:79

## Phase 4: The measured comparison

## Task 4: Report one parallel run beside one serial run

Depends on: Task 3

With the code in its final state, run `make sync-dev`, then, each after the coordinator agrees, one `make test` and one serial `uv run --extra dev pytest` on the same commit and working tree. Run the two one after the other, with no other full run in this tree during either (F2). Write `./artifacts/t4-runs.md`: the commit, a hash of the uncommitted diff, the processor count, and for each run the exact command, the elapsed wall-clock time (for `make test`, both steps together), and the passed, failed, skipped and error counts, with every test whose result differs between the two named.

Covers: REQ-1969002

Acceptance criteria:
- `./artifacts/t4-runs.md` holds both runs with times and results from the same code state.
- A test file that fails only under parallel workers is either made isolated or added to `SERIAL_TESTS`, and named with its reason in `./artifacts/t4-runs.md`; a resulting code change means repeating the affected checks and both runs (F4).
- Every failure is shown to happen also without this change, or is fixed; none is hidden by an exclusion.
- The pull request body carries the two times and results.
