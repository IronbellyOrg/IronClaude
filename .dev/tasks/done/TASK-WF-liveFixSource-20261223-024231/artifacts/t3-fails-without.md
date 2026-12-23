# Task 3: the concise paging tests before the change to `_all_worker_pages`

Run with `src/superclaude/cli/sweep/probes.py::_all_worker_pages` unchanged (it follows a next page only while `page.hasMore` is true).

Command: `PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/sweep/test_probes_allowlist.py -k concise_worker_list -p no:cacheprovider -q`

Result: `2 failed, 521 deselected`.

- `tests/sweep/test_probes_allowlist.py::test_a_concise_worker_list_reply_is_followed_to_its_next_page` FAILS at the first assertion (`assert {o.dispatch for o in inp.orca_rows} == set(ids)`): only the three rows of the first page (`ctx_3709c9676cf2`, `ctx_a30f28c51a52`, `ctx_ba5b603a7377`) are read; `ctx_000000000001` and `ctx_000000000002` of page 2 are missing. The first page has `result.nextCursor` and no `page` object, so no second page is requested and no gap is recorded.
- `tests/sweep/test_probes_allowlist.py::test_a_concise_worker_list_page_that_repeats_the_cursor_ends_in_a_gap` also FAILS before the change (`assert inp.truncated is True` gets False): nothing follows the cursor, so the repeated cursor is never seen. The plan asks only that this test passes after the change; it fails first as well.
