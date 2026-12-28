argv: uv run pytest .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py -q
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=49 of=50 truncated=no
raw: .dev/evidence/TASK-WF-part06Source-20261227-110147/t1-red-2-20261227T111508Z-dd9a5b4e.log sha256=dd9a5b4ea86309b9e52fdcad5c073c4a2c6631ad236d421e6394de0aebb05687 bytes=4343 lines=50 redactions=0
@@ raw 2-50 sha256=e7fb7192ede3464c792641b37eb46e36780633fad8d95c32df0fae0cc3571cb0
=================================== FAILURES ===================================
_ test_a_host_read_write_or_delete_through_a_link_is_refused_and_changes_nothing[a linked test file] _
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:106: in test_a_host_read_write_or_delete_through_a_link_is_refused_and_changes_nothing
    call()
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:104: in <lambda>
    for call in (lambda: score.take(root, rel), lambda: score.place(root, rel, b"new"), lambda: score.drop(root, rel)):
                         ^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'take'
_ test_a_host_read_write_or_delete_through_a_link_is_refused_and_changes_nothing[a linked parent] _
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:106: in test_a_host_read_write_or_delete_through_a_link_is_refused_and_changes_nothing
    call()
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:104: in <lambda>
    for call in (lambda: score.take(root, rel), lambda: score.place(root, rel, b"new"), lambda: score.drop(root, rel)):
                         ^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'take'
_ test_a_host_read_write_or_delete_through_a_link_is_refused_and_changes_nothing[a step out] _
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:106: in test_a_host_read_write_or_delete_through_a_link_is_refused_and_changes_nothing
    call()
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:104: in <lambda>
    for call in (lambda: score.take(root, rel), lambda: score.place(root, rel, b"new"), lambda: score.drop(root, rel)):
                         ^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'take'
_ test_a_host_read_write_or_delete_through_a_link_is_refused_and_changes_nothing[a link loop] _
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:106: in test_a_host_read_write_or_delete_through_a_link_is_refused_and_changes_nothing
    call()
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:104: in <lambda>
    for call in (lambda: score.take(root, rel), lambda: score.place(root, rel, b"new"), lambda: score.drop(root, rel)):
                         ^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'take'
_ test_a_host_read_write_or_delete_through_a_link_is_refused_and_changes_nothing[an absolute path] _
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:106: in test_a_host_read_write_or_delete_through_a_link_is_refused_and_changes_nothing
    call()
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:104: in <lambda>
    for call in (lambda: score.take(root, rel), lambda: score.place(root, rel, b"new"), lambda: score.drop(root, rel)):
                         ^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'take'
____ test_the_host_writes_nothing_in_a_copy_after_untrusted_code_ran_in_it _____
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:115: in test_the_host_writes_nothing_in_a_copy_after_untrusted_code_ran_in_it
    score.place(tmp_path, "tests/test_a.py", b"x")
    ^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'place'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_host_read_write_or_delete_through_a_link_is_refused_and_changes_nothing[a linked test file]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_host_read_write_or_delete_through_a_link_is_refused_and_changes_nothing[a linked parent]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_host_read_write_or_delete_through_a_link_is_refused_and_changes_nothing[a step out]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_host_read_write_or_delete_through_a_link_is_refused_and_changes_nothing[a link loop]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_host_read_write_or_delete_through_a_link_is_refused_and_changes_nothing[an absolute path]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_the_host_writes_nothing_in_a_copy_after_untrusted_code_ran_in_it
6 failed, 11 passed, 1 skipped in 6.09s
