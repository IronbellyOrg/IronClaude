argv: uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=263 of=265 truncated=no
raw: .dev/evidence/TASK-WF-issue1674Parts03-20261226-113222/t4-red-20261226T124749Z-0f8819bc.log sha256=0f8819bc230e75397ca4fbf99afdbf475943655c1249f395268fb33378fb1f10 bytes=21844 lines=265 redactions=0
@@ raw 3-265 sha256=ea4e79a1c95f5c2cdf2b0931f976807b0b050ffb550c0578efc0aa44d3188d24
=================================== FAILURES ===================================
________________ test_changed_lines_that_are_not_utf8_are_named ________________
.dev/eval-workspaces/exp-finding-followups/test_answer.py:303: in test_changed_lines_that_are_not_utf8_are_named
    assert "(not readable as UTF-8 text at the pool commit)" in text and "(not present" not in text
E   AssertionError: assert ('(not readable as UTF-8 text at the pool commit)' in 'BEGIN DATA finding pA/T1:2\n| src/a.py:1 a thing\nEND DATA finding pA/T1:2\nCited path: src/a.py, lines 1\nCode at th...ue 7 for pA/T1:2\nIssue #2 (OPEN)\nBEGIN DATA issue 2 for pA/T1:2\n| title 2\n| body 2\nEND DATA issue 2 for pA/T1:2\n')
__________________ test_every_finding_gets_exactly_one_result __________________
.dev/eval-workspaces/exp-finding-followups/test_answer.py:502: in test_every_finding_gets_exactly_one_result
    found = check(
.dev/eval-workspaces/exp-finding-followups/test_answer.py:488: in check
    return answer.check_reply(repo, pool, rows, {"answers": list(items)}, ISSUES, "1")
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'answer' has no attribute 'check_reply'
_________________ test_a_finding_answered_twice_is_unanswered __________________
.dev/eval-workspaces/exp-finding-followups/test_answer.py:528: in test_a_finding_answered_twice_is_unanswered
    row, other = check(asked, first, second)[0], check(asked, second, first)[0]
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_answer.py:488: in check
    return answer.check_reply(repo, pool, rows, {"answers": list(items)}, ISSUES, "1")
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'answer' has no attribute 'check_reply'
_________________ test_a_reply_of_any_shape_never_raises[None] _________________
.dev/eval-workspaces/exp-finding-followups/test_answer.py:541: in test_a_reply_of_any_shape_never_raises
    found = answer.check_reply(repo, fix, rows, reply, ISSUES, "2")
            ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'answer' has no attribute 'check_reply'
_________________ test_a_reply_of_any_shape_never_raises[text] _________________
.dev/eval-workspaces/exp-finding-followups/test_answer.py:541: in test_a_reply_of_any_shape_never_raises
    found = answer.check_reply(repo, fix, rows, reply, ISSUES, "2")
            ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'answer' has no attribute 'check_reply'
________________ test_a_reply_of_any_shape_never_raises[reply2] ________________
.dev/eval-workspaces/exp-finding-followups/test_answer.py:541: in test_a_reply_of_any_shape_never_raises
    found = answer.check_reply(repo, fix, rows, reply, ISSUES, "2")
            ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'answer' has no attribute 'check_reply'
________________ test_a_reply_of_any_shape_never_raises[reply3] ________________
.dev/eval-workspaces/exp-finding-followups/test_answer.py:541: in test_a_reply_of_any_shape_never_raises
    found = answer.check_reply(repo, fix, rows, reply, ISSUES, "2")
            ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'answer' has no attribute 'check_reply'
________________ test_a_reply_of_any_shape_never_raises[reply4] ________________
.dev/eval-workspaces/exp-finding-followups/test_answer.py:541: in test_a_reply_of_any_shape_never_raises
    found = answer.check_reply(repo, fix, rows, reply, ISSUES, "2")
            ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'answer' has no attribute 'check_reply'
________________ test_a_reply_of_any_shape_never_raises[reply5] ________________
.dev/eval-workspaces/exp-finding-followups/test_answer.py:541: in test_a_reply_of_any_shape_never_raises
    found = answer.check_reply(repo, fix, rows, reply, ISSUES, "2")
            ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'answer' has no attribute 'check_reply'
________________ test_a_reply_of_any_shape_never_raises[reply6] ________________
.dev/eval-workspaces/exp-finding-followups/test_answer.py:541: in test_a_reply_of_any_shape_never_raises
    found = answer.check_reply(repo, fix, rows, reply, ISSUES, "2")
            ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'answer' has no attribute 'check_reply'
____________ test_serious_is_true_only_for_the_text_true[True-yes] _____________
.dev/eval-workspaces/exp-finding-followups/test_answer.py:549: in test_serious_is_true_only_for_the_text_true
    assert one(asked, 3, "needs a decision", serious=sent)["serious_model"] == kept
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_answer.py:493: in one
    return check(world, item(world[2][number], word, **more))[number]
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_answer.py:488: in check
    return answer.check_reply(repo, pool, rows, {"answers": list(items)}, ISSUES, "1")
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'answer' has no attribute 'check_reply'
____________ test_serious_is_true_only_for_the_text_true[true-yes] _____________
.dev/eval-workspaces/exp-finding-followups/test_answer.py:549: in test_serious_is_true_only_for_the_text_true
    assert one(asked, 3, "needs a decision", serious=sent)["serious_model"] == kept
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_answer.py:493: in one
    return check(world, item(world[2][number], word, **more))[number]
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_answer.py:488: in check
    return answer.check_reply(repo, pool, rows, {"answers": list(items)}, ISSUES, "1")
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'answer' has no attribute 'check_reply'
____________ test_serious_is_true_only_for_the_text_true[TRUE-yes] _____________
.dev/eval-workspaces/exp-finding-followups/test_answer.py:549: in test_serious_is_true_only_for_the_text_true
    assert one(asked, 3, "needs a decision", serious=sent)["serious_model"] == kept
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_answer.py:493: in one
    return check(world, item(world[2][number], word, **more))[number]
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_answer.py:488: in check
    return answer.check_reply(repo, pool, rows, {"answers": list(items)}, ISSUES, "1")
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'answer' has no attribute 'check_reply'
_____________ test_serious_is_true_only_for_the_text_true[False-] ______________
.dev/eval-workspaces/exp-finding-followups/test_answer.py:549: in test_serious_is_true_only_for_the_text_true
    assert one(asked, 3, "needs a decision", serious=sent)["serious_model"] == kept
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_answer.py:493: in one
    return check(world, item(world[2][number], word, **more))[number]
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_answer.py:488: in check
    return answer.check_reply(repo, pool, rows, {"answers": list(items)}, ISSUES, "1")
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'answer' has no attribute 'check_reply'
______________ test_serious_is_true_only_for_the_text_true[yes-] _______________
.dev/eval-workspaces/exp-finding-followups/test_answer.py:549: in test_serious_is_true_only_for_the_text_true
    assert one(asked, 3, "needs a decision", serious=sent)["serious_model"] == kept
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_answer.py:493: in one
    return check(world, item(world[2][number], word, **more))[number]
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_answer.py:488: in check
    return answer.check_reply(repo, pool, rows, {"answers": list(items)}, ISSUES, "1")
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'answer' has no attribute 'check_reply'
______________ test_serious_is_true_only_for_the_text_true[None-] ______________
.dev/eval-workspaces/exp-finding-followups/test_answer.py:549: in test_serious_is_true_only_for_the_text_true
    assert one(asked, 3, "needs a decision", serious=sent)["serious_model"] == kept
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_answer.py:493: in one
    return check(world, item(world[2][number], word, **more))[number]
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_answer.py:488: in check
    return answer.check_reply(repo, pool, rows, {"answers": list(items)}, ISSUES, "1")
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'answer' has no attribute 'check_reply'
_______________ test_serious_is_true_only_for_the_text_true[1-] ________________
.dev/eval-workspaces/exp-finding-followups/test_answer.py:549: in test_serious_is_true_only_for_the_text_true
    assert one(asked, 3, "needs a decision", serious=sent)["serious_model"] == kept
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_answer.py:493: in one
    return check(world, item(world[2][number], word, **more))[number]
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_answer.py:488: in check
    return answer.check_reply(repo, pool, rows, {"answers": list(items)}, ISSUES, "1")
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'answer' has no attribute 'check_reply'
_____________ test_serious_is_true_only_for_the_text_true[sent7-] ______________
.dev/eval-workspaces/exp-finding-followups/test_answer.py:549: in test_serious_is_true_only_for_the_text_true
    assert one(asked, 3, "needs a decision", serious=sent)["serious_model"] == kept
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_answer.py:493: in one
    return check(world, item(world[2][number], word, **more))[number]
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_answer.py:488: in check
    return answer.check_reply(repo, pool, rows, {"answers": list(items)}, ISSUES, "1")
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'answer' has no attribute 'check_reply'
_________________ test_refuted_needs_a_reason_word_and_a_quote _________________
.dev/eval-workspaces/exp-finding-followups/test_answer.py:559: in test_refuted_needs_a_reason_word_and_a_quote
    good = refuted("not-true: the guard is there", GUARD)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_answer.py:557: in refuted
    return one(asked, 1, "refuted", reason=reason, quote_path=path, quote=quote)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_answer.py:493: in one
    return check(world, item(world[2][number], word, **more))[number]
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_answer.py:488: in check
    return answer.check_reply(repo, pool, rows, {"answers": list(items)}, ISSUES, "1")
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'answer' has no attribute 'check_reply'
__________________________ test_put_off_needs_a_quote __________________________
.dev/eval-workspaces/exp-finding-followups/test_answer.py:579: in test_put_off_needs_a_quote
    assert (put_off("later", GOOD)["final_answer"], put_off("later", GOOD)["proof"]) == ("put off", "passed")
            ^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_answer.py:577: in put_off
    return one(asked, 2, "put off", reason=reason, quote_path=path, quote=quote)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_answer.py:493: in one
    return check(world, item(world[2][number], word, **more))[number]
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_answer.py:488: in check
    return answer.check_reply(repo, pool, rows, {"answers": list(items)}, ISSUES, "1")
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'answer' has no attribute 'check_reply'
_____________ test_a_quote_path_that_is_not_utf8_text_never_raises _____________
.dev/eval-workspaces/exp-finding-followups/test_answer.py:602: in test_a_quote_path_that_is_not_utf8_text_never_raises
    assert failed(answer.check_reply(repo, pool, rows, reply, ISSUES, "1")[2])
                  ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'answer' has no attribute 'check_reply'
__ test_a_quote_path_that_is_a_link_to_another_repository_never_raises[False] __
.dev/eval-workspaces/exp-finding-followups/test_answer.py:616: in test_a_quote_path_that_is_a_link_to_another_repository_never_raises
    assert "vendor/mod" in answer.notes._tree(repo, pool) and answer._file(repo, pool, "vendor/mod") is None
                                                              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/answer.py:29: in _file
    return notes._git(repo, "show", f"{commit}:{path}")
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/notes.py:88: in _git
    done = subprocess.run(
/home/coder/.local/share/uv/python/cpython-3.11.15-linux-x86_64-gnu/lib/python3.11/subprocess.py:571: in run
    raise CalledProcessError(retcode, process.args,
E   subprocess.CalledProcessError: Command '['git', '-C', '/tmp/pytest-of-coder/pytest-2746/test_a_quote_path_that_is_a_li0/h0/repo', '-c', 'core.quotePath=false', 'show', '8abfe56be0acd4467bc3c255988b62979a2c7fa8:vendor/mod']' returned non-zero exit status 128.
__ test_a_quote_path_that_is_a_link_to_another_repository_never_raises[True] ___
.dev/eval-workspaces/exp-finding-followups/test_answer.py:616: in test_a_quote_path_that_is_a_link_to_another_repository_never_raises
    assert "vendor/mod" in answer.notes._tree(repo, pool) and answer._file(repo, pool, "vendor/mod") is None
E   AssertionError: assert ('vendor/mod' in ('src/a.py', 'vendor/mod') and 'commit a4f9253968b1ebbdd740a25ba1b3faacac13ce55\nAuthor: t <t@example.invalid>\nDate:   Tue Nov 14 22:13:21 2023 +000...n():\n-    return broken_call_with_wrong_value()\n+    return repaired_call_with_right_value()\n \n \n def helper():\n' is None)
E    +  where ('src/a.py', 'vendor/mod') = <functools._lru_cache_wrapper object at 0x745b0a01cbf0>(PosixPath('/tmp/pytest-of-coder/pytest-2746/test_a_quote_path_that_is_a_li1/h0/repo'), '06953560d3b96c2566152d653a13ea6ac44204f6')
E    +    where <functools._lru_cache_wrapper object at 0x745b0a01cbf0> = <module 'notes' from '/home/coder/workspaces/worktrees/IronClaude/issue-1674/.dev/eval-workspaces/exp-finding-followups/notes.py'>._tree
E    +      where <module 'notes' from '/home/coder/workspaces/worktrees/IronClaude/issue-1674/.dev/eval-workspaces/exp-finding-followups/notes.py'> = answer.notes
E    +  and   'commit a4f9253968b1ebbdd740a25ba1b3faacac13ce55\nAuthor: t <t@example.invalid>\nDate:   Tue Nov 14 22:13:21 2023 +000...n():\n-    return broken_call_with_wrong_value()\n+    return repaired_call_with_right_value()\n \n \n def helper():\n' = <function _file at 0x745b0a02a480>(PosixPath('/tmp/pytest-of-coder/pytest-2746/test_a_quote_path_that_is_a_li1/h0/repo'), '06953560d3b96c2566152d653a13ea6ac44204f6', 'vendor/mod')
E    +    where <function _file at 0x745b0a02a480> = answer._file
________________ test_fix_kind_is_kept_only_for_a_passed_fixed _________________
.dev/eval-workspaces/exp-finding-followups/test_answer.py:627: in test_fix_kind_is_kept_only_for_a_passed_fixed
    good = one(asked, 0, "fixed", fix_kind="after-landing", commit=fix, quote=GOOD, how=HOW)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_answer.py:493: in one
    return check(world, item(world[2][number], word, **more))[number]
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_answer.py:488: in check
    return answer.check_reply(repo, pool, rows, {"answers": list(items)}, ISSUES, "1")
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'answer' has no attribute 'check_reply'
_____________ test_issue_number_is_kept_only_with_a_checked_quote ______________
.dev/eval-workspaces/exp-finding-followups/test_answer.py:645: in test_issue_number_is_kept_only_with_a_checked_quote
    assert named(7, IN_ISSUE_7) == ("7", IN_ISSUE_7, "put off")
           ^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_answer.py:640: in named
    row = one(
.dev/eval-workspaces/exp-finding-followups/test_answer.py:493: in one
    return check(world, item(world[2][number], word, **more))[number]
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_answer.py:488: in check
    return answer.check_reply(repo, pool, rows, {"answers": list(items)}, ISSUES, "1")
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'answer' has no attribute 'check_reply'
_________ test_same_as_is_kept_only_for_another_finding_of_the_package _________
.dev/eval-workspaces/exp-finding-followups/test_answer.py:662: in test_same_as_is_kept_only_for_another_finding_of_the_package
    assert same(rows[1]["id"]) == rows[1]["id"]
           ^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_answer.py:660: in same
    return answer.check_reply(repo, fix, [*rows, far], reply, ISSUES, "1")[3]["same_as"]
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'answer' has no attribute 'check_reply'
______________ test_the_text_of_a_finding_is_never_an_instruction ______________
.dev/eval-workspaces/exp-finding-followups/test_answer.py:670: in test_the_text_of_a_finding_is_never_an_instruction
    row = answer.check_reply(repo, fix, [told], {"answers": [item(told, "fixed", **more)]}, ISSUES, "1")[0]
          ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'answer' has no attribute 'check_reply'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-finding-followups/test_answer.py::test_changed_lines_that_are_not_utf8_are_named
FAILED .dev/eval-workspaces/exp-finding-followups/test_answer.py::test_every_finding_gets_exactly_one_result
FAILED .dev/eval-workspaces/exp-finding-followups/test_answer.py::test_a_finding_answered_twice_is_unanswered
FAILED .dev/eval-workspaces/exp-finding-followups/test_answer.py::test_a_reply_of_any_shape_never_raises[None]
FAILED .dev/eval-workspaces/exp-finding-followups/test_answer.py::test_a_reply_of_any_shape_never_raises[text]
FAILED .dev/eval-workspaces/exp-finding-followups/test_answer.py::test_a_reply_of_any_shape_never_raises[reply2]
FAILED .dev/eval-workspaces/exp-finding-followups/test_answer.py::test_a_reply_of_any_shape_never_raises[reply3]
FAILED .dev/eval-workspaces/exp-finding-followups/test_answer.py::test_a_reply_of_any_shape_never_raises[reply4]
FAILED .dev/eval-workspaces/exp-finding-followups/test_answer.py::test_a_reply_of_any_shape_never_raises[reply5]
FAILED .dev/eval-workspaces/exp-finding-followups/test_answer.py::test_a_reply_of_any_shape_never_raises[reply6]
FAILED .dev/eval-workspaces/exp-finding-followups/test_answer.py::test_serious_is_true_only_for_the_text_true[True-yes]
FAILED .dev/eval-workspaces/exp-finding-followups/test_answer.py::test_serious_is_true_only_for_the_text_true[true-yes]
FAILED .dev/eval-workspaces/exp-finding-followups/test_answer.py::test_serious_is_true_only_for_the_text_true[TRUE-yes]
FAILED .dev/eval-workspaces/exp-finding-followups/test_answer.py::test_serious_is_true_only_for_the_text_true[False-]
FAILED .dev/eval-workspaces/exp-finding-followups/test_answer.py::test_serious_is_true_only_for_the_text_true[yes-]
FAILED .dev/eval-workspaces/exp-finding-followups/test_answer.py::test_serious_is_true_only_for_the_text_true[None-]
FAILED .dev/eval-workspaces/exp-finding-followups/test_answer.py::test_serious_is_true_only_for_the_text_true[1-]
FAILED .dev/eval-workspaces/exp-finding-followups/test_answer.py::test_serious_is_true_only_for_the_text_true[sent7-]
FAILED .dev/eval-workspaces/exp-finding-followups/test_answer.py::test_refuted_needs_a_reason_word_and_a_quote
FAILED .dev/eval-workspaces/exp-finding-followups/test_answer.py::test_put_off_needs_a_quote
FAILED .dev/eval-workspaces/exp-finding-followups/test_answer.py::test_a_quote_path_that_is_not_utf8_text_never_raises
FAILED .dev/eval-workspaces/exp-finding-followups/test_answer.py::test_a_quote_path_that_is_a_link_to_another_repository_never_raises[False]
FAILED .dev/eval-workspaces/exp-finding-followups/test_answer.py::test_a_quote_path_that_is_a_link_to_another_repository_never_raises[True]
FAILED .dev/eval-workspaces/exp-finding-followups/test_answer.py::test_fix_kind_is_kept_only_for_a_passed_fixed
FAILED .dev/eval-workspaces/exp-finding-followups/test_answer.py::test_issue_number_is_kept_only_with_a_checked_quote
FAILED .dev/eval-workspaces/exp-finding-followups/test_answer.py::test_same_as_is_kept_only_for_another_finding_of_the_package
FAILED .dev/eval-workspaces/exp-finding-followups/test_answer.py::test_the_text_of_a_finding_is_never_an_instruction
27 failed, 108 passed in 19.65s
