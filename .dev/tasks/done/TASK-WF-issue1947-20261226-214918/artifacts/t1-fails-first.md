argv: uv run pytest .dev/eval-workspaces/exp-cost-recording/ -q -p no:cacheprovider -k mixed_quot
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=39 of=40 truncated=no
raw: .dev/evidence/TASK-WF-issue1947-20261226-214918/t1-fails-first-20261226T215642Z-69e1b2c3.log sha256=69e1b2c343b4a838d7d14a3abf9486dfa5ad28e1a271f71762d833010e8ffdbb bytes=4064 lines=40 redactions=0
@@ raw 2-40 sha256=2af8ccd4ff7e860487867eb33a81dd796d64d257cd729a08ea0eb8023ce88679
=================================== FAILURES ===================================
_ test_a_script_stored_behind_a_mixed_quoted_tag_and_run_later_rejects_the_package _
.dev/eval-workspaces/exp-cost-recording/tests/test_rows.py:255: in test_a_script_stored_behind_a_mixed_quoted_tag_and_run_later_rejects_the_package
    with pytest.raises(record.UnmatchedRecord):
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   Failed: DID NOT RAISE UnmatchedRecord
_ test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted[cat > /tmp/w.sh-<<'E'OF] _
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:449: in test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted
    assert call["record_path"] is None and call["record_lines"] == []
E   AssertionError: assert ('/x/pkg-a/progress.md' is None)
_ test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted[cat > /tmp/w.sh-<<"E"OF] _
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:449: in test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted
    assert call["record_path"] is None and call["record_lines"] == []
E   AssertionError: assert ('/x/pkg-a/progress.md' is None)
_ test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted[cat > /tmp/w.sh-<<E'OF'] _
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:449: in test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted
    assert call["record_path"] is None and call["record_lines"] == []
E   AssertionError: assert ('/x/pkg-a/progress.md' is None)
_ test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted[bash-<<'E'OF] _
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:449: in test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted
    assert call["record_path"] is None and call["record_lines"] == []
E   AssertionError: assert ('/x/pkg-a/progress.md' is None)
_ test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted[bash-<<"E"OF] _
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:449: in test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted
    assert call["record_path"] is None and call["record_lines"] == []
E   AssertionError: assert ('/x/pkg-a/progress.md' is None)
_ test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted[bash-<<E'OF'] _
.dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py:449: in test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted
    assert call["record_path"] is None and call["record_lines"] == []
E   AssertionError: assert ('/x/pkg-a/progress.md' is None)
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_rows.py::test_a_script_stored_behind_a_mixed_quoted_tag_and_run_later_rejects_the_package
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted[cat > /tmp/w.sh-<<'E'OF]
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted[cat > /tmp/w.sh-<<"E"OF]
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted[cat > /tmp/w.sh-<<E'OF']
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted[bash-<<'E'OF]
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted[bash-<<"E"OF]
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py::test_a_tag_with_mixed_quoting_is_unreadable_and_its_body_is_never_counted[bash-<<E'OF']
7 failed, 240 deselected in 1.48s
