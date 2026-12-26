argv: uv run pytest .dev/eval-workspaces/exp-cost-recording/ -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=93 of=95 truncated=no
raw: .dev/evidence/TASK-WF-plan01SessionRea-20261226-145800/t5-test-1-20261226T154239Z-9af2affc.log sha256=9af2affcc699175bf01061a850c332a2f650ce96ab750d497643714a78b953b7 bytes=7429 lines=95 redactions=0
@@ raw 3-95 sha256=8bf0458509cbb0b6d9e93ed378f54f8826c4601dbac264e995067a4ff9bf2a50
=================================== FAILURES ===================================
____________ test_helper_file_two_folders_below_subagents_is_found _____________
.dev/eval-workspaces/exp-cost-recording/tests/test_helpers.py:41: in test_helper_file_two_folders_below_subagents_is_found
    files = sessions.helper_files(session)
            ^^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'helper_files'
__________ test_start_call_with_no_helper_file_raises_missing_helper ___________
.dev/eval-workspaces/exp-cost-recording/tests/test_helpers.py:51: in test_start_call_with_no_helper_file_raises_missing_helper
    with pytest.raises(sessions.MissingHelper) as error:
                       ^^^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'MissingHelper'
________________ test_helper_links_keep_ids_and_a_boolean_only _________________
.dev/eval-workspaces/exp-cost-recording/tests/test_helpers.py:58: in test_helper_links_keep_ids_and_a_boolean_only
    links = sessions.helper_links(_package(tmp_path))
            ^^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'helper_links'
_______________ test_helper_started_by_a_helper_names_its_parent _______________
.dev/eval-workspaces/exp-cost-recording/tests/test_helpers.py:67: in test_helper_started_by_a_helper_names_its_parent
    rows = _rows(tmp_path)
           ^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_helpers.py:36: in _rows
    return {row["call_id"]: row for row in sessions.helper_calls(_package(tmp_path))}
                                           ^^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'helper_calls'. Did you mean: 'merge_calls'?
______________ test_one_row_per_helper_with_sums_models_and_time _______________
.dev/eval-workspaces/exp-cost-recording/tests/test_helpers.py:75: in test_one_row_per_helper_with_sums_models_and_time
    rows = _rows(tmp_path)
           ^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_helpers.py:36: in _rows
    return {row["call_id"]: row for row in sessions.helper_calls(_package(tmp_path))}
                                           ^^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'helper_calls'. Did you mean: 'merge_calls'?
_______________ test_helper_file_with_no_start_call_is_unlinked ________________
.dev/eval-workspaces/exp-cost-recording/tests/test_helpers.py:87: in test_helper_file_with_no_start_call_is_unlinked
    row = _rows(tmp_path)["h4"]
          ^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_helpers.py:36: in _rows
    return {row["call_id"]: row for row in sessions.helper_calls(_package(tmp_path))}
                                           ^^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'helper_calls'. Did you mean: 'merge_calls'?
______ test_helper_file_with_no_reply_has_status_no_replies_and_zero_sums ______
.dev/eval-workspaces/exp-cost-recording/tests/test_helpers.py:94: in test_helper_file_with_no_reply_has_status_no_replies_and_zero_sums
    row = _rows(tmp_path)["h5"]
          ^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-cost-recording/tests/test_helpers.py:36: in _rows
    return {row["call_id"]: row for row in sessions.helper_calls(_package(tmp_path))}
                                           ^^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'helper_calls'. Did you mean: 'merge_calls'?
_______________ test_usage_row_has_exactly_the_issue_1674_fields _______________
.dev/eval-workspaces/exp-cost-recording/tests/test_helpers.py:104: in test_usage_row_has_exactly_the_issue_1674_fields
    usage = sessions.as_usage_row(_rows(tmp_path)["h1"])
            ^^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'as_usage_row'
_________________________ test_is_review[start0-True] __________________________
.dev/eval-workspaces/exp-cost-recording/tests/test_helpers.py:123: in test_is_review
    assert sessions.helper_links(session)["h1"]["is_review"] is expected
           ^^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'helper_links'
_________________________ test_is_review[start1-True] __________________________
.dev/eval-workspaces/exp-cost-recording/tests/test_helpers.py:123: in test_is_review
    assert sessions.helper_links(session)["h1"]["is_review"] is expected
           ^^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'helper_links'
_________________________ test_is_review[start2-True] __________________________
.dev/eval-workspaces/exp-cost-recording/tests/test_helpers.py:123: in test_is_review
    assert sessions.helper_links(session)["h1"]["is_review"] is expected
           ^^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'helper_links'
_________________________ test_is_review[start3-False] _________________________
.dev/eval-workspaces/exp-cost-recording/tests/test_helpers.py:123: in test_is_review
    assert sessions.helper_links(session)["h1"]["is_review"] is expected
           ^^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'helper_links'
_________________________ test_is_review[start4-False] _________________________
.dev/eval-workspaces/exp-cost-recording/tests/test_helpers.py:123: in test_is_review
    assert sessions.helper_links(session)["h1"]["is_review"] is expected
           ^^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'expcost.sessions' has no attribute 'helper_links'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_helpers.py::test_helper_file_two_folders_below_subagents_is_found
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_helpers.py::test_start_call_with_no_helper_file_raises_missing_helper
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_helpers.py::test_helper_links_keep_ids_and_a_boolean_only
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_helpers.py::test_helper_started_by_a_helper_names_its_parent
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_helpers.py::test_one_row_per_helper_with_sums_models_and_time
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_helpers.py::test_helper_file_with_no_start_call_is_unlinked
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_helpers.py::test_helper_file_with_no_reply_has_status_no_replies_and_zero_sums
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_helpers.py::test_usage_row_has_exactly_the_issue_1674_fields
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_helpers.py::test_is_review[start0-True]
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_helpers.py::test_is_review[start1-True]
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_helpers.py::test_is_review[start2-True]
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_helpers.py::test_is_review[start3-False]
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_helpers.py::test_is_review[start4-False]
13 failed, 88 passed in 0.31s
