# Task 1: search of tests/sweep and tests/asks for folder listings and os patches

Search: `iterdir`, `listdir`, `.glob(`, `commands.os` in `tests/sweep` and `tests/asks` (before the change; none in `tests/asks`).

Tests that pinned the old folder contents and were migrated:
- `tests/sweep/test_readonly.py` lines 432 to 446 (`test_sweep_run_adds_exactly_one_report_and_changes_nothing_else`, exact allowed set now holds `latest.json`), lines 457 to 463 (`test_no_temp_file_and_no_second_name_remain_after_exit_0`, folder listing now holds the report, its pair and `latest.json`) and the stray-write test (allowed set holds `latest.json`).
- `tests/sweep/test_cli_contract.py` `_jsons` helper (line 1644, now leaves out `latest.json`); it fixes the asserts of the five tests that use it (the pair test, the failing json publish test, the mismatched pair test, the taken json name test, the temp-file-cannot-be-removed test).

Hits that needed no change (they ran and pass): `test_cli_contract.py` lines 213, 219 (`_reports`, `_temp_files`), 695 to 710 and 1582 (symlinked folder checks: nothing is written through a link), 1412 to 1491 and 1553 to 1623 (`commands.os` link, unlink, makedirs patches; the swap uses `os.replace` and the trim runs after the pair step, so the `os.unlink` counter near line 1750 still sees its second call as the pair's temp file), 1517 (a failing run that never reaches the swap).
