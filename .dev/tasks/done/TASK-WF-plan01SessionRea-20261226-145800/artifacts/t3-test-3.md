argv: uv run pytest .dev/eval-workspaces/exp-cost-recording/ -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=30 of=31 truncated=no
raw: .dev/evidence/TASK-WF-plan01SessionRea-20261226-145800/t3-test-3-20261226T152559Z-28a38683.log sha256=28a38683e2e1ea2b77d54577c31e923900460dca126363d466226c928b10b50c bytes=2439 lines=31 redactions=0
@@ raw 2-31 sha256=60d2528690e3335468557010ac773b805acd839f7d6ae3fcd5c7e0be24f0a4de
=================================== FAILURES ===================================
____________ test_blank_line_and_bytes_that_are_not_utf8_raise[\n] _____________
.dev/eval-workspaces/exp-cost-recording/tests/test_replies.py:103: in test_blank_line_and_bytes_that_are_not_utf8_raise
    with pytest.raises(sessions.UsageError, match=r"s1\.jsonl:2: line is not valid JSON"):
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   Failed: DID NOT RAISE UsageError
___________ test_blank_line_and_bytes_that_are_not_utf8_raise[   \n] ___________
.dev/eval-workspaces/exp-cost-recording/tests/test_replies.py:103: in test_blank_line_and_bytes_that_are_not_utf8_raise
    with pytest.raises(sessions.UsageError, match=r"s1\.jsonl:2: line is not valid JSON"):
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   Failed: DID NOT RAISE UsageError
_ test_blank_line_and_bytes_that_are_not_utf8_raise[{"type": "mode", "x": "\xff\xfe"}\n] _
.dev/eval-workspaces/exp-cost-recording/tests/test_replies.py:104: in test_blank_line_and_bytes_that_are_not_utf8_raise
    list(sessions.records(path))
.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:37: in records
    for number, line in enumerate(handle, 1):
                        ^^^^^^^^^^^^^^^^^^^^
<frozen codecs>:322: in decode
    ???
E   UnicodeDecodeError: 'utf-8' codec can't decode byte 0xff in position 40: invalid start byte
___________________ test_blank_line_counts_as_not_valid_json ___________________
.dev/eval-workspaces/exp-cost-recording/tests/test_survey.py:93: in test_blank_line_counts_as_not_valid_json
    assert survey.survey([session])["bad_json_lines"] == 1
E   assert 0 == 1
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_replies.py::test_blank_line_and_bytes_that_are_not_utf8_raise[\n]
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_replies.py::test_blank_line_and_bytes_that_are_not_utf8_raise[   \n]
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_replies.py::test_blank_line_and_bytes_that_are_not_utf8_raise[{"type": "mode", "x": "\xff\xfe"}\n]
FAILED .dev/eval-workspaces/exp-cost-recording/tests/test_survey.py::test_blank_line_counts_as_not_valid_json
4 failed, 37 passed in 0.17s
