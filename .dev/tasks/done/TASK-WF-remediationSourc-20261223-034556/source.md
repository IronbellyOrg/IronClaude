# Remediation: make test_no_answer_of_decide_reads_the_worker_list independent of the clock

## Summary
tests/cli/test_coordinator_standing_owned.py::test_no_answer_of_decide_reads_the_worker_list fails now and then. `_decide_cases` (line 318) writes the saved conversation `old.jsonl` (line 346) without setting its file time and the test builds the cases twice (lines 380 and 398); `decide` prints that time to the second as `last_activity` (src/superclaude/cli/coord_standing/evidence.py:145, decide.py:267), so a second boundary between the two writes makes the answers differ. Reproduced with a 1.1 s pause; CI run 51235188687 shows 03:14:52Z vs 03:14:53Z.

## Files
- tests/cli/test_coordinator_standing_owned.py only: add `import os`; after line 346 set a fixed modification time on old.jsonl with `os.utime(projects / "old.jsonl", (1_700_000_000, 1_700_000_000))`, as tests/cli/test_coordinator_standing_decide_idle.py:40 does.

## Acceptance
- A test that fails without the fix and needs no sleep: two builds of `_decide_cases` give old.jsonl the same modification time.
- `uv run pytest tests/cli/test_coordinator_standing_owned.py` passes.
- The reproduction script .dev/troubleshoot/test-flaky-standing-decide-20261223033547/repro_flaky.py with a 1.1 s pause reports no differing answers.
- No product code and no output schema changes; the whole-answer comparison and the check that the worker list is never read stay.

## Out of scope
- Any change under src/.

## Constraints
- Test-only change on branch ironbelly/issue-1626 (pull request 1662); it goes into one push together with the round limit commit.

## References
- .dev/troubleshoot/test-flaky-standing-decide-20261223033547/REPORT.md
- .dev/troubleshoot/test-flaky-standing-decide-20261223033547/impact/impact.md

## Pipeline Hardening
Not applicable: test setup data only.
