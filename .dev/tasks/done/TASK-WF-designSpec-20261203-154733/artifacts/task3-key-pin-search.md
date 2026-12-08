# Task 3: search of tests/ for exact key-set assertions on a sweep row, `detail` or `source`

Searched `tests/` for `_DETAIL_SOURCE`, `"source": {`, `["detail"]` and `"detail":`. Hits that pin the sweep JSON `detail` shape, all migrated in this task:
- `tests/sweep/test_report.py` `test_detail_of_a_row_with_a_worktree_is_complete` (whole `detail`, including the `source` dict): now holds `recommendation` and its `derived` tag.
- `tests/sweep/test_report.py` `test_a_row_without_a_worktree_has_null_path_branch_origin_and_issue` (`set(detail["source"])`): six tags plus `recommendation`; and the recommendation of a row with no worktree.
- `tests/sweep/test_cli_contract.py` golden `_ROW["detail"]` (`_misfits` exact key set per object): `recommendation: str` and the `source` tag.
- `tests/sweep/test_report.py` guard (`ROW_KEYS`, `DIMENSION_KEYS`, `dimension_guard_violations`): checks only the row keys and `dimensions`; no change needed, and it still passes.

Hits that are not pins: `tests/asks/test_asks.py:577` reads only `detail.links`; the other hits (`tests/cli/test_install_user_setup.py`, `tests/estimate/*`, `tests/unit/test_ccsession_tiers.py`) are unrelated `"source"` or `"detail"` keys of other tools.
