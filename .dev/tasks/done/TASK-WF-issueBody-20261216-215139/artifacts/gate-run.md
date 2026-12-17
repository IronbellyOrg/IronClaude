# Gate run (Task 8)

- make lint: passed. make sync-dev: done. make verify-sync: "All components in sync."
- uv run pytest -q (full suite, 2859 s): 5 failed, 40910 passed, 111 skipped, 8 xfailed.
  - tests/skills/test_release_testing_baselines.py::test_every_gh_line_is_repo_scoped_or_in_the_baseline:
    caused by this change (six baseline entries of file-tests.sh moved by +3 lines); fixed by new numbers in
    docs/testing/release/a6-baseline.md; the file now passes (32 passed).
  - tests/cli/eval/test_claude_process_adapter.py (2 tests) and
    tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified:
    fail the same way on a clean clone of origin/integration at 34ce1fded (3 failed there too). Not caused by this change.
  - tests/swarm/test_imm3_parallel.py::test_imm3_parallel_wall_clock_under_sequential_budget:
    a wall-clock test; passed on the clean clone and passes again here alone (timing under load while the suite ran).
- The three release-testing test files after the last edit: tests/skills/test_release_testing_step_files.py 94 passed with tests/swarm/test_imm3_parallel.py; test_release_testing_baselines.py 32 passed; test_release_testing_record.py, test_release_testing_file_tests.py and test_release_testing_protocol.py 730 passed together after Task 5 and were part of the full suite afterwards (no failure listed in them).
