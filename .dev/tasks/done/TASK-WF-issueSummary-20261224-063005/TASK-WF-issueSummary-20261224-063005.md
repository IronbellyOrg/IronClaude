---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261224-063005
version: "1"
priority: Medium
created_date: "2026-12-24"
---

# Warn when a slow test file is missing from the timing record

Source: ./source.md
Goal: The Test Summary job names every test file that ran without an entry in `tests/ci_support/timings.json` with its measured seconds, warns for each one over 60 seconds without failing the run, and the record can be rebuilt from several runs with a documented procedure.

## Constraints

- The new report is advice only. It never adds to the list of problems of a check and never changes an exit code. Every existing failure of the summary check stays as it is.
- Change only `scripts/ci_selection.py`, `tests/ci_support/test_selection_check.py`, `tests/ci_support/test_selection_partition.py` and `docs/developer-guide/test-suite-and-ci.md`. In the script, touch only the timing-record code and the summary phase of `check`. Do not touch `check_compare` (another change edits it at the same time) or any file under `.github/`.
- Do not rewrite `tests/ci_support/timings.json`.
- Spreading long test cases of one file over several processes (the optional item of the source) is out of scope.
- Use `uv run` for every Python command. Add no dependency.

## Phase 1: Read the per-test seconds of one run

## Task 1: Add one reader for the timing files of a run

In `scripts/ci_selection.py`, add one function that returns the `setup`, `call` and `teardown` seconds of every test of one run, and make `build_timings` use it instead of its own reading loop.

The folder it takes holds either `timing-*.json` files (the layout `tests/ci_support/record.py` writes) or one sub-folder per lane artifact that holds them (the layout of a run's downloaded `ci-record-*` artifacts, as the `test-summary` job of `.github/workflows/test.yml` sees them). Read both: the folder itself and its direct sub-folders.

Two lanes of one run can run the same test (the swarm lanes and the shard lanes do). Count such a test once, taking the reading with the larger total. A test id in two files of one folder stays an input error, as today.

A timing file that cannot be read or parsed, or an entry without numeric `setup`, `call` and `teardown`, raises `InputError` naming the file. Negative or non-finite numbers are refused the same way. No timing file at all stays the input error it is today.

Acceptance criteria:
- `timings --from DIR` on a flat folder writes the same `files` and `slow_items` as before this change.
- `timings --from DIR` also works on a folder of per-artifact sub-folders, and a test present in two sub-folders is counted once with its larger total.
- A test id in two timing files of the same folder still exits 2.
- A malformed timing file or entry exits 2 with a message that names the file, not a traceback.
- The existing tests in `tests/ci_support/test_selection_partition.py`, including the two direct calls of `build_timings`, pass; new tests there cover the sub-folder layout, the two-lane case and a malformed entry. Run `uv run pytest tests/ci_support/test_selection_partition.py`.
- Start state: none, reads no runtime id at start: scripts/ci_selection.py:548

## Phase 2: Report unrecorded files in the run summary

## Task 2: Name unrecorded test files and warn for the slow ones

Depends on: Task 1

Covers: REQ-1713001, REQ-1713002, REQ-1713003

In `scripts/ci_selection.py`, extend the summary phase of `check` (`_cmd_check`, the branch that calls `check_summary`). Read the run's per-test seconds from the `--records` folder with the reader of Task 1, total them per test file (the part of the test id before the first `::`), and keep the files that have no usable entry in the timing record. "No usable entry" is the same condition `file_seconds` uses: the path is not under `files`, or its entry has no `seconds`. The record is read with `load_timings(args.timings)`; update the help text of `--timings` to say the summary phase uses it too.

Output, only for those files, slowest first, all of them (no cap):
- in the notes the command already prints: one count line, then one line per file with its seconds;
- for each file over 60.0 seconds, a GitHub warning line that starts at the beginning of the line (`::warning file=<path>,title=...::<message>`), naming the file, its seconds and the developer guide;
- when the environment variable `GITHUB_STEP_SUMMARY` is set, a Markdown table of the same files and seconds appended to that file, with a mark on the files over 60 seconds, so they are named on the run's summary page.

When every file that ran is recorded, print one note saying so and write nothing to the step summary.

Test paths come from the pull request under test, so treat them as untrusted: escape `%`, carriage return and line feed in every printed path (and `:` and `,` inside the `file=` property), and use the script's `_cell` helper for table cells.

Anything that goes wrong while building or writing this report (no timing files, a malformed timing file, an unreadable timing record, a step summary that cannot be written) becomes one note that says the report was skipped and why. It never changes the result of the check. `--baseline` returns early as today and prints no report.

Acceptance criteria:
- A test file that ran and has no entry in the timing record is named with its total seconds in the command output and in the step summary file.
- A file over 60 seconds without an entry prints one `::warning` line and the command still exits 0 when nothing else is wrong. A file of exactly 60 seconds, a shorter unrecorded file and a slow recorded file print no warning.
- Seconds of one file that ran on two workers or two shards are added up; a test run by two lanes is counted once.
- A run with a failing check (for example a missing lane record) still exits 1, and a malformed timing file does not turn a passing run red.
- New tests in `tests/ci_support/test_selection_check.py` call the command through `cli.main` with small synthetic lane records (built with `_records` / `_write_lane` plus timing files) and a temporary timing record, and cover: a short unrecorded file listed without a warning, a slow one with a warning and exit 0, the 60-second boundary, a recorded slow file, an escaped hostile path, and the skipped-report note. Every such test sets or removes `GITHUB_STEP_SUMMARY` itself, so a test run in CI never writes to the real summary page.
- The existing tests of that file pass. Run `uv run pytest tests/ci_support/test_selection_check.py`.
- Start state: none, launch path unchanged: .github/workflows/test.yml:421

## Phase 3: Rebuild the record from several runs

## Task 3: Take the median of each test over several runs

Depends on: Task 1

In `scripts/ci_selection.py`, let `timings --from` take one folder per run, several times or several folders after one flag (`nargs="+"`, `action="extend"`). Each folder is read on its own with the reader of Task 1, so duplicates are judged within one run only.

For each test, the recorded seconds are the median of its per-run totals, over the runs that have the test. A file's seconds are the sum of those medians over its tests. A `slow_items` entry is a test whose median total is at least one second; it stores the median of each phase. With one run the result equals today's.

When `--commit` is not given, read the commit from the first folder's `record.json`, or from the first `record.json` in its sub-folders in sorted order. The printed line also says from how many runs the record was built. Keep the `ci-timings/1` shape.

Acceptance criteria:
- `timings --from A B C` and `timings --from A --from B --from C` write the same record.
- With three synthetic runs where one holds an outlier for a test, the record holds that test's median, not its mean or sum, and the file's seconds are the sum of the per-test medians.
- A test missing from one run takes the median of the runs that have it.
- One folder gives the same record as before; the existing tests pass, and new tests in `tests/ci_support/test_selection_partition.py` cover the cases above. Run `uv run pytest tests/ci_support/test_selection_partition.py`.
- Start state: none, reads no runtime id at start: scripts/ci_selection.py:548

## Phase 4: Document when and how to rebuild

## Task 4: Describe the warning and the rebuild in the developer guide

Depends on: Task 2
Depends on: Task 3

Covers: REQ-1713004

In `docs/developer-guide/test-suite-and-ci.md`, correct the `timings --from` bullet under "The command line tool" and add a short subsection about the timing record next to it. State:

- what the Test Summary job now reports: every test file that ran without a timing entry with its seconds, and a warning above 60 seconds that does not fail the run; a `--baseline` run reports nothing;
- when to rebuild: when that warning appears, or when a change makes a recorded file much faster or slower; the existing freeze during a matched measurement still applies;
- from how many runs: at least three full runs of one commit, median per test. Separate runs are needed, because a re-run of one run replaces its artifacts. A push run plus two manual starts of the `Tests` workflow is one way;
- the commands: download each run with `gh run download <run-id> --repo IronbellyOrg/IronClaude --pattern 'ci-record-*' --dir <folder>/<run-id>`, then run `uv run python scripts/ci_selection.py timings --from <folder>/<run-1> <folder>/<run-2> <folder>/<run-3> --source-run "<the run ids>"` and commit the new `tests/ci_support/timings.json`.

Acceptance criteria:
- The guide states when the record is rebuilt and that it takes at least three runs with the median per test.
- Every option and behaviour the guide names matches `scripts/ci_selection.py` after Tasks 2 and 3.
- No other section of the guide changes, except a sentence in the aggregation section if it helps the reader find the report.
