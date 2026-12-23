# Task 4: the concise paging tests before the change to `_fetch_workers`

Run with `src/superclaude/cli/sweep/ledger.py::_fetch_workers` unchanged (it follows a next page only while `result.page.hasMore` is true).

Command: `PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/run_ledger/test_build.py -k concise -p no:cacheprovider -q`

Result: `3 failed, 19 deselected`. The run was repeated with the final test text against `ledger.py` as it was at this task's start, with the same three failures.

- `tests/run_ledger/test_build.py::test_worker_list_pagination_of_a_concise_reply` FAILS (`assert 1 == 3`): the fake answers `{workers, nextCursor}` with no `page` object and the ledger builder makes one `worker-list` call, so the rows of pages 2 and 3 never reach the build.
- `tests/run_ledger/test_build.py::test_repeated_cursor_of_a_concise_reply_fails` FAILS (`DID NOT RAISE OrcaFailure`): the repeated cursor is never read.
- `tests/run_ledger/test_build.py::test_page_cap_of_a_concise_reply_fails` FAILS (`DID NOT RAISE OrcaFailure`): the 50-page cap is never reached.

The last two pin that the existing cursor, repeated-cursor and page-cap rules also apply to the concise form; they are not asked for by name in the plan acceptance criteria.
