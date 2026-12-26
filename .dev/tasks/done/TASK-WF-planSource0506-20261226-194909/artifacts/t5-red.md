argv: uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=73 of=77 truncated=no
raw: .dev/evidence/TASK-WF-planSource0506-20261226-194909/t5-red-20261226T203508Z-6428d721.log sha256=6428d721ffa3e634fe519b590d69a742004d2ac019c39dfefcb4c9c2db618264 bytes=5985 lines=77 redactions=0
@@ raw 5-77 sha256=e495b1ce9efb03fdae243c758cd3568322785ee336ef55f88b5f4faf0c0bb9bf
=================================== FAILURES ===================================
_________ test_a_real_quote_is_kept_only_when_the_named_file_holds_it __________
.dev/eval-workspaces/exp-finding-followups/test_readers.py:374: in test_a_real_quote_is_kept_only_when_the_named_file_holds_it
    row, = rate(one, entry(real="yes", real_path=path, real_quote=quote, minutes=5))
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_readers.py:361: in rate
    return readers.rating_rows({"ratings": list(entries)}, sections, "1", reader, repo, pool, ISSUES)
           ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'readers' has no attribute 'rating_rows'
____________ test_a_repeat_is_kept_only_with_a_quote_of_that_issue _____________
.dev/eval-workspaces/exp-finding-followups/test_readers.py:382: in test_a_repeat_is_kept_only_with_a_quote_of_that_issue
    row, = rate(one, entry(repeats_issue=number, repeats_quote=IN_ISSUE))
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_readers.py:361: in rate
    return readers.rating_rows({"ratings": list(entries)}, sections, "1", reader, repo, pool, ISSUES)
           ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'readers' has no attribute 'rating_rows'
________________________ test_reply_values_become_text _________________________
.dev/eval-workspaces/exp-finding-followups/test_readers.py:390: in test_reply_values_become_text
    assert rate(one, entry(item=99), "a text", ["a list"], None) == []
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_readers.py:361: in rate
    return readers.rating_rows({"ratings": list(entries)}, sections, "1", reader, repo, pool, ISSUES)
           ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'readers' has no attribute 'rating_rows'
______________ test_a_single_serious_mark_gets_exactly_one_check _______________
.dev/eval-workspaces/exp-finding-followups/test_readers.py:415: in test_a_single_serious_mark_gets_exactly_one_check
    calm = rate(one, entry(), reader="reader-2")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_readers.py:361: in rate
    return readers.rating_rows({"ratings": list(entries)}, sections, "1", reader, repo, pool, ISSUES)
           ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'readers' has no attribute 'rating_rows'
___________________ test_every_kind_of_item_can_get_a_check ____________________
.dev/eval-workspaces/exp-finding-followups/test_readers.py:449: in test_every_kind_of_item_can_get_a_check
    marks = readers.rating_rows({"ratings": [entry(n, serious="crash", concern="c") for n in (1, 2, 3)]},
            ^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'readers' has no attribute 'rating_rows'
___________ test_a_check_row_keeps_a_quote_only_from_the_named_file ____________
.dev/eval-workspaces/exp-finding-followups/test_readers.py:461: in test_a_check_row_keeps_a_quote_only_from_the_named_file
    row = check(one, whole)
          ^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_readers.py:366: in check
    return readers.check_row(reply, sections[item_id], item_id, "1", reader, repo, pool)
           ^^^^^^^^^^^^^^^^^
E   AttributeError: module 'readers' has no attribute 'check_row'
__________ test_a_draft_without_a_cited_path_is_cleared_the_same_way ___________
.dev/eval-workspaces/exp-finding-followups/test_readers.py:482: in test_a_draft_without_a_cited_path_is_cleared_the_same_way
    row = check((world, sections, items[0]["item_id"]), {"checks": [reply]})
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_readers.py:366: in check
    return readers.check_row(reply, sections[item_id], item_id, "1", reader, repo, pool)
           ^^^^^^^^^^^^^^^^^
E   AttributeError: module 'readers' has no attribute 'check_row'
_____________________ test_scan_rows_of_the_blocked_drafts _____________________
.dev/eval-workspaces/exp-finding-followups/test_readers.py:493: in test_scan_rows_of_the_blocked_drafts
    assert readers.scan_rows(made, items, "1") == [
           ^^^^^^^^^^^^^^^^^
E   AttributeError: module 'readers' has no attribute 'scan_rows'
----------------------------- Captured stdout call -----------------------------
D-f6f1f399a752: comment scan: secret-like text (assignment)
D-cba80cb1c1ff: comment scan: secret-like text (assignment)
D-cba80cb1c1ff: comment scan: secret-like text (assignment)
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-finding-followups/test_readers.py::test_a_real_quote_is_kept_only_when_the_named_file_holds_it
FAILED .dev/eval-workspaces/exp-finding-followups/test_readers.py::test_a_repeat_is_kept_only_with_a_quote_of_that_issue
FAILED .dev/eval-workspaces/exp-finding-followups/test_readers.py::test_reply_values_become_text
FAILED .dev/eval-workspaces/exp-finding-followups/test_readers.py::test_a_single_serious_mark_gets_exactly_one_check
FAILED .dev/eval-workspaces/exp-finding-followups/test_readers.py::test_every_kind_of_item_can_get_a_check
FAILED .dev/eval-workspaces/exp-finding-followups/test_readers.py::test_a_check_row_keeps_a_quote_only_from_the_named_file
FAILED .dev/eval-workspaces/exp-finding-followups/test_readers.py::test_a_draft_without_a_cited_path_is_cleared_the_same_way
FAILED .dev/eval-workspaces/exp-finding-followups/test_readers.py::test_scan_rows_of_the_blocked_drafts
8 failed, 257 passed in 16.14s
