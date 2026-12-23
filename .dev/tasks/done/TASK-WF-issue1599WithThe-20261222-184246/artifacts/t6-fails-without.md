# T6: the new tests fail without "progress" in FINGERPRINT_FIELDS

Command: uv run pytest tests/coord_watch -q -k "quiet or advancing or progress" (run twice; the entry "progress" removed from the FINGERPRINT_FIELDS tuple in src/superclaude/cli/coord_watch/observation.py for the first run, put back for the second).

Without the entry:
    FAILED tests/coord_watch/test_changes.py::test_a_row_that_goes_quiet_sends_one_wake_and_then_nothing_while_it_stays_quiet
    FAILED tests/coord_watch/test_changes.py::test_a_row_that_returns_to_advancing_after_the_wake_sends_one_change_back
    FAILED tests/coord_watch/test_observation.py::test_diff_fields_reads_a_record_without_progress_as_advancing
    FAILED tests/coord_watch/test_observation.py::test_a_progress_only_difference_is_the_one_changed_field
    =========== 4 failed, 14 passed, 380 deselected, 1 warning in 0.77s ============

With the entry:
    ================ 18 passed, 380 deselected, 1 warning in 0.55s =================

Whole folder with the entry in place (uv run pytest tests/coord_watch -q):
    ======================== 398 passed, 1 warning in 2.95s ========================
