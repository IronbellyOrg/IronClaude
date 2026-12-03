# Task 2: search before the change

Search of `src/` and `tests/observe` for `20261108-120000-sweep`, `-sweep.json`, `SWEEP_NAME`, `NAME`, `scandir`, `_newest`, `SWEEP_DIR_`, `too-many` (the `put(tmp_path, NAME, ...)` calls of `test_sweepfile.py` are one group).

Hits and what was done:
- `src/superclaude/cli/observe/sweepfile.py`: `SWEEP_DIR_MAX_ENTRIES`, `SWEEP_DIR_YEARLY_FILES`, `_NAME`, `_newest`, `too-many`, the `read_sweep` use of `_newest`: removed; `LATEST_NAME` added; direct read.
- `src/superclaude/cli/observe/collector.py` lines 34 and 260: the `_newest` import and call replaced by an `os.stat` of `latest.json` (inode, mtime and size in the cache key).
- `src/superclaude/cli/observe/fixtures/sweeps/20261108-120000-sweep.json`: moved with `git mv` to `latest.json`.
- `tests/observe/test_sweepfile.py`: `NAME` (line 27, about 40 uses and line 396) is now `latest.json`; `SWEEP_DIR_MAX_ENTRIES` import, `test_newest_by_mtime_and_numeric_suffix`, `test_symlink_swapped_in_after_scan_is_refused` (merged into the symlink test), `test_too_many_entries`, `test_dir_unreadable` (now `test_file_unreadable`, patches `os.open`) and `test_dir_limit_covers_a_year_of_two_files_per_run` replaced; `test_folder_given_is_a_file`, `test_symlink_is_not_read` and `test_directory_named_like_a_report_is_not_read` (now `test_directory_named_latest_json_is_not_read`) moved to the new reasons.
- `tests/observe/test_collector.py` lines 721, 846 and 870: `SWEEP_NAME` is `latest.json`; the newest-file test became the swap test; the `endswith` assertion is `== "latest.json"`.
- `tests/observe/test_commands.py` lines 925 to 946: the `os.scandir` spy now spies `os.open` and `os.stat`.
- `tests/observe/test_sweep_labels.py` lines 33, 151 and 200: `latest.json`.
- `tests/observe/test_golden_contract.py`, `test_session.py`, `test_view.py`, `test_snapshot_schema.py`, `test_question_cap.py`: matches of the word "newest" in names of unrelated tests (no change).
