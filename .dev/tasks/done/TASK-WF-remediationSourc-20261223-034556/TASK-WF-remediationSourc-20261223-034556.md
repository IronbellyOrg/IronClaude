---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-remediationSourc-20261223-034556
version: "1"
priority: Medium
created_date: "2026-12-23"
---

# Make the coordinator-standing worker-list test independent of the clock

Source: ./source.md
Goal: test_no_answer_of_decide_reads_the_worker_list gives the same result whenever its two builds of the example setups fall in different seconds.

## Constraints

- Change tests/cli/test_coordinator_standing_owned.py only; no file under src/ and no output schema changes.
- Keep the whole-answer comparison and the check that the worker list is never read.

## Phase 1: Pin the fixture file time

## Task 1: Give old.jsonl a fixed modification time in _decide_cases

In tests/cli/test_coordinator_standing_owned.py, the helper `_decide_cases` writes the saved conversation `projects / "old.jsonl"` for the `ambiguous` case without setting its file time, and `test_no_answer_of_decide_reads_the_worker_list` calls the helper twice and compares the answers of `decide`, which prints that time to the second as `last_activity`. Add `import os` with the other standard-library imports and, directly after the write, call `os.utime(projects / "old.jsonl", (1_700_000_000, 1_700_000_000))`, as tests/cli/test_coordinator_standing_decide_idle.py:40 does for its conversation files. First add a test in the same file that calls `_decide_cases` on two different temporary folders and asserts that both `old.jsonl` files (at `<tmp>/ambiguous/projects/<FOLDER>/old.jsonl`, `FOLDER` being the module constant) have `st_mtime_ns == 1_700_000_000 * 10**9`. Before the change the times are the real write times, so the test fails without any sleep.

Acceptance criteria:
- The new test fails before the `os.utime` line is added and passes after it, with no sleep and no clock patching.
- `uv run pytest tests/cli/test_coordinator_standing_owned.py -q` passes, including `test_no_answer_of_decide_reads_the_worker_list` with its unchanged comparison and worker-list check.
- `uv run python -I .dev/troubleshoot/test-flaky-standing-decide-20261223033547/repro_flaky.py <repo root> 1.1` prints `differing answers: []`.
- No file under src/ changes.
- Red and green logs ./artifacts/t1-red.log and ./artifacts/t1-green.log exist.
