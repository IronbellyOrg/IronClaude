argv: uv run pytest .dev/eval-workspaces/exp-find-then-disprove/tests/test_calls.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=19 of=20 truncated=no
raw: .dev/evidence/TASK-WF-part10Request-20261227-163514/t1-red-2-20261227T170204Z-44e58af1.log sha256=44e58af1aa584510344966c302977689c1f261bcea54a5e75f1693eb0f23c0a3 bytes=1395 lines=20 redactions=0
@@ raw 2-20 sha256=98e01d2c5fd5b3ce3142abf81c48958e80416eb6d1171c04ba5113ccd16c6b0a
=================================== FAILURES ===================================
___ test_a_blank_identifier_or_served_name_is_null_and_the_row_is_written[] ____
.dev/eval-workspaces/exp-find-then-disprove/tests/test_calls.py:98: in test_a_blank_identifier_or_served_name_is_null_and_the_row_is_written
    assert (found["reply_id"], found["served_model"]) == (None, None)
E   AssertionError: assert ('', '') == (None, None)
E     
E     At index 0 diff: '' != None
E     Use -v to get more diff
__ test_a_blank_identifier_or_served_name_is_null_and_the_row_is_written[  ] ___
.dev/eval-workspaces/exp-find-then-disprove/tests/test_calls.py:98: in test_a_blank_identifier_or_served_name_is_null_and_the_row_is_written
    assert (found["reply_id"], found["served_model"]) == (None, None)
E   AssertionError: assert ('  ', '') == (None, None)
E     
E     At index 0 diff: '  ' != None
E     Use -v to get more diff
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_calls.py::test_a_blank_identifier_or_served_name_is_null_and_the_row_is_written[]
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_calls.py::test_a_blank_identifier_or_served_name_is_null_and_the_row_is_written[  ]
2 failed, 15 passed in 0.74s
