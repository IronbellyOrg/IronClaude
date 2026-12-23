# Task 5: the concise worker-row test before the change to `_live_ids`

Run with `src/superclaude/cli/sweep/ledger.py::_live_ids` unchanged (it reads only `resource.worktreeId`).

Command: `PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/run_ledger/test_rules.py -k concise_worker_row -p no:cacheprovider -q`

Result: `1 failed, 23 deselected`.

- `tests/run_ledger/test_rules.py::test_live_worktree_of_a_concise_worker_row` FAILS at `assert entry["reasons"] == ["live_worktree"]` with `TypeError: 'NoneType' object is not subscriptable`: `decide` returns no entry for the Run at all, because the row `{"dispatchId": ..., "workspace": "<id>::<path>"}` has no `resource`, so the Run gets no `live_worktree` reason.
