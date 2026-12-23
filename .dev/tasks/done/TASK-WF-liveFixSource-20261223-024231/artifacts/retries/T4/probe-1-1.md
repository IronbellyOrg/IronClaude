fd29f252075375a9c817605957d8858d861a3f69
family: test-earlier-page-rows-not-asserted
defect form: a paging test that asserts an effect of the last page's row only, so dropping the earlier pages' rows would still pass
command: grep -n -E "assert data\[\"runs\"\]\[0\]|live_worktree_ids" tests/run_ledger/test_build.py
before: tests/run_ledger/test_build.py:102, :130 (both assert only reasons)
coupled sites: tests/run_ledger/test_build.py:90-102 (the existing page-shaped test, unchanged by this task; its earlier rows are not asserted either, outside this task's scope)
after: live_worktree_ids of all three pages asserted by test_worker_list_pagination_of_a_concise_reply
