argv: uv run pytest .dev/eval-workspaces/exp-finding-followups/test_readers.py .dev/eval-workspaces/exp-finding-followups/test_answer.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=20 of=22 truncated=no
raw: .dev/evidence/TASK-WF-planSource0708-20261227-064227/t8-red-20261227T074115Z-d6ed76d0.log sha256=d6ed76d0dc79f68860815d7741c782486565dc7b5a50433530428a074238843c bytes=1515 lines=22 redactions=0
@@ raw 3-22 sha256=aa18c8a1167a953d69c45914c78a878e4297aa47eb4f7c63a1c9dc2e5ee309a2
=================================== FAILURES ===================================
________________________ test_reply_values_become_text _________________________
.dev/eval-workspaces/exp-finding-followups/test_readers.py:396: in test_reply_values_become_text
    assert [rate(one, entry(serious=said))[0]["serious"] for said in ("no", " N/A ")] == ["none", "none"]
E   AssertionError: assert ['no', 'n/a'] == ['none', 'none']
E     
E     At index 0 diff: 'no' != 'none'
E     Use -v to get more diff
_____________ test_issue_number_is_kept_only_with_a_checked_quote ______________
.dev/eval-workspaces/exp-finding-followups/test_answer.py:686: in test_issue_number_is_kept_only_with_a_checked_quote
    assert named("#7", IN_ISSUE_7) == ("7", IN_ISSUE_7, "put off")  # the form the readers' replies also allow
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   AssertionError: assert ('', '', 'put off') == ('7', 'body 7...y', 'put off')
E     
E     At index 0 diff: '' != '7'
E     Use -v to get more diff
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-finding-followups/test_readers.py::test_reply_values_become_text
FAILED .dev/eval-workspaces/exp-finding-followups/test_answer.py::test_issue_number_is_kept_only_with_a_checked_quote
2 failed, 85 passed in 12.70s
