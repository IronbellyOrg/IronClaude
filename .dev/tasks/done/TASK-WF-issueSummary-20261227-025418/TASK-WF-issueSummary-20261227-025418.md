---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261227-025418
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Make the signal-cancellation test wait for the ready file to hold text (issue 1953)

Source: ./source.md
Goal: `test_signal_cancellation_cleans_ordinary_descendants_only` in `tests/hooks/test_launch_job_identity.py` reads the child process number only once the ready file holds text, so it no longer fails with an empty-string conversion error, and the evidence the pull request needs (fault shown first, fix, read audit, 20 runs in a row) is on disk.

## Constraints

- Only `tests/hooks/test_launch_job_identity.py` changes. `src/superclaude/hooks/scripts/launch-job-identity.sh` and every other file stay untouched.
- No test is removed, skipped, loosened or weakened. The three signal cases (SIGTERM, SIGINT, SIGHUP) and the four assertions at lines 500-503 of the test stay as they are.
- No new helper, fixture or dependency: `wait_for` at lines 21-28 of the test file already returns the first truthy result.
- A temporary delay added to the test's shell command to show the fault is removed again before the task that added it ends; it is never part of the delivered diff.
- Build runs use only this test file. The full suite (`make test`) is not run by any task here; it is the regression gate before the commit, and the coordinator is asked before it starts.
- Evidence files are Markdown summaries under `./artifacts/`, written with `superclaude evidence capture --owner TASK-WF-issueSummary-20261227-025418`.
- Tests run on Linux (the file skips other systems).

## Phase 1: Show the fault

## Task 1: Record the test failing when the ready file exists but is still empty

In `tests/hooks/test_launch_job_identity.py`, the test at lines 489-506 starts `sleep 30 & printf '%s' $! > {ready}; wait` (line 493), waits only for the file to exist (line 495) and converts a separate read to an integer (line 496). To make the short gap between the shell creating the file and writing the number long enough to hit every time, temporarily change the command on line 493 to `sleep 30 & : > {ready}; sleep 0.5; printf '%s' $! > {ready}; wait` (the file is created empty, then filled half a second later), run the three signal cases with lines 495-496 unchanged, capture the result, then restore line 493 exactly.

Acceptance criteria:
- `./artifacts/t1-fault.md` is the captured summary of `uv run pytest "tests/hooks/test_launch_job_identity.py::test_signal_cancellation_cleans_ordinary_descendants_only" -p no:cacheprovider` run with the temporary delay and the unfixed read; it shows a non-zero exit code and the error `ValueError: invalid literal for int() with base 10: ''` for the signal cases.
- After the task, `git diff --stat -- tests/hooks/test_launch_job_identity.py` prints nothing: the temporary delay is gone and the file equals HEAD.

## Phase 2: Fix the read

## Task 2: Read the child process number from the wait itself

Depends on: Task 1

Covers: REQ-1953001, REQ-1953003

In `tests/hooks/test_launch_job_identity.py`, replace lines 495-496 (`wait_for(ready.exists)` and `child = int(ready.read_text())`) with one statement that waits until the ready file holds text and converts the text the wait returned: `child = int(wait_for(lambda: ready.exists() and ready.read_text()))`. `wait_for` (lines 21-28) retries on a missing file and on an empty string and returns the non-empty text. Nothing else in the test changes. To show the fix against the same made-up delay as Task 1, temporarily apply that delay to line 493 again, run the three cases, capture the result, and restore line 493 exactly.

Acceptance criteria:
- The test reads the ready file only once it holds text: the two old lines are gone and the one new statement stands in their place; line 493 and the assertions (`process.returncode == 128 + signum`, the child's `/proc` entry gone, the outsider still running, no job records) and the `parametrize` line with the three signals are byte-identical to HEAD.
- `./artifacts/t2-delay-pass.md` is the captured summary of the same three-case command as Task 1, run with the temporary delay and the fixed read; it shows exit code 0 and three passed.
- After the task, `git diff -- tests/hooks/test_launch_job_identity.py` shows only the replacement of the two read lines by the one statement, and `git status --short` lists no changed file outside `tests/hooks/test_launch_job_identity.py` apart from `.dev/`.

## Phase 3: Audit the sibling reads

## Task 3: Write the audit of every number read from a printf-written file

Depends on: Task 2

Covers: REQ-1953001

List, from a search for `printf` in `tests/hooks/test_launch_job_identity.py`, every place where a redirected printf writes a file whose content the test later converts to a number or compares as a status, and name the read that belongs to it. Expected rows, to be confirmed by reading each site: writer line 342 with the read `int(wait_for(lambda: ready.read_text()))` a few lines below; the writer in the signal-cancellation test with the read fixed in Task 2; the writer near line 1370 (two status files) with its two reads that wait for text; the writer near line 1534 (process number and status) with its two reads that wait for text. Also record the two look-alikes that are not in scope and why: the append `printf x >> {marker}` near line 322 (read after both processes ended, not a number) and the `echo $$ > {detached_pid}` writer near line 525 (written before the ready file is touched). Change a read only when it has the same fault as the one fixed in Task 2 (a conversion of a read that does not wait for text); the expected result is that none does. If one does, apply the same one-statement form there, and when lines above line 355 are added or removed, record that `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` line 1558 cites lines 318-355 of this test file, as an exception for the coordinator, without editing that document.

Acceptance criteria:
- `./artifacts/t3-read-audit.md` holds one row per printf writer of a number or status file with: the writer's line, the read's line, the read's text, and "waits for text: yes or no"; every row says yes after Task 2, and the two look-alikes are listed with their reason. The line numbers are the ones in the file after Task 2.
- Every other place in the file that reads a number from a printf-written file waits for text; the artifact names each read so the pull request can quote it.
- `git diff --stat` still lists only `tests/hooks/test_launch_job_identity.py` (outside `.dev/`), and no read that already waited for text was changed.

## Phase 4: Record the stability evidence

## Task 4: Run the whole test file once and the three signal cases 20 times in a row

Depends on: Task 3

Covers: REQ-1953002, REQ-1953003

With the delivered state of `tests/hooks/test_launch_job_identity.py` (no temporary delay), run the whole file once and then the three signal cases 20 times in a row. The repeat plugin is not installed (no `pytest-repeat` in `pyproject.toml` or `uv.lock`), so the 20 runs are a shell loop that stops at the first failure. Capture both. This task changes no file outside `./artifacts/`.

Acceptance criteria:
- `./artifacts/t4-file.md` is the captured summary of `uv run pytest tests/hooks/test_launch_job_identity.py -p no:cacheprovider`; it shows exit code 0 and no failed test.
- `./artifacts/t4-repeat20.md` is the captured summary of a loop of 20 runs of `uv run pytest "tests/hooks/test_launch_job_identity.py::test_signal_cancellation_cleans_ordinary_descendants_only" -p no:cacheprovider -q` that exits non-zero at the first failing run; it shows exit code 0 and 20 runs of three passed each (60 passed cases, 0 failed).
- `./artifacts/t4-changed-files.md` is the captured summary of `git status --short`; outside `.dev/` it lists `tests/hooks/test_launch_job_identity.py` and no other file.
