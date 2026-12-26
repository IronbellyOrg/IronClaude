argv: uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=235 of=237 truncated=no
raw: .dev/evidence/TASK-WF-issue1674Parts03-20261226-113222/t4-red-20261226T122836Z-86b96d11.log sha256=86b96d11c495e7072928c677c4363c70af95d5c6c8b78c793047cb71f44755fd bytes=17958 lines=237 redactions=0
@@ raw 3-237 sha256=419089278fd743c6222512c200f28d02c41b1ee7794b2b8a455d91ecf4caf910
=================================== FAILURES ===================================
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
.dev/eval-workspaces/exp-finding-followups/test_answer.py:577: in test_put_off_needs_a_quote
    assert (put_off("later", GOOD)["final_answer"], put_off("later", GOOD)["proof"]) == ("put off", "passed")
            ^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_answer.py:575: in put_off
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
.dev/eval-workspaces/exp-finding-followups/test_answer.py:597: in test_a_quote_path_that_is_not_utf8_text_never_raises
    assert failed(answer.check_reply(repo, pool, rows, reply, ISSUES, "1")[2])
                  ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'answer' has no attribute 'check_reply'
________________ test_fix_kind_is_kept_only_for_a_passed_fixed _________________
.dev/eval-workspaces/exp-finding-followups/test_answer.py:602: in test_fix_kind_is_kept_only_for_a_passed_fixed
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
.dev/eval-workspaces/exp-finding-followups/test_answer.py:620: in test_issue_number_is_kept_only_with_a_checked_quote
    assert named(7, IN_ISSUE_7) == ("7", IN_ISSUE_7, "put off")
           ^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_answer.py:615: in named
    row = one(
.dev/eval-workspaces/exp-finding-followups/test_answer.py:493: in one
    return check(world, item(world[2][number], word, **more))[number]
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_answer.py:488: in check
    return answer.check_reply(repo, pool, rows, {"answers": list(items)}, ISSUES, "1")
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'answer' has no attribute 'check_reply'
_________ test_same_as_is_kept_only_for_another_finding_of_the_package _________
.dev/eval-workspaces/exp-finding-followups/test_answer.py:637: in test_same_as_is_kept_only_for_another_finding_of_the_package
    assert same(rows[1]["id"]) == rows[1]["id"]
           ^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_answer.py:635: in same
    return answer.check_reply(repo, fix, [*rows, far], reply, ISSUES, "1")[3]["same_as"]
           ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'answer' has no attribute 'check_reply'
______________ test_the_text_of_a_finding_is_never_an_instruction ______________
.dev/eval-workspaces/exp-finding-followups/test_answer.py:645: in test_the_text_of_a_finding_is_never_an_instruction
    row = answer.check_reply(repo, fix, [told], {"answers": [item(told, "fixed", **more)]}, ISSUES, "1")[0]
          ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'answer' has no attribute 'check_reply'
=========================== short test summary info ============================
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
FAILED .dev/eval-workspaces/exp-finding-followups/test_answer.py::test_fix_kind_is_kept_only_for_a_passed_fixed
FAILED .dev/eval-workspaces/exp-finding-followups/test_answer.py::test_issue_number_is_kept_only_with_a_checked_quote
FAILED .dev/eval-workspaces/exp-finding-followups/test_answer.py::test_same_as_is_kept_only_for_another_finding_of_the_package
FAILED .dev/eval-workspaces/exp-finding-followups/test_answer.py::test_the_text_of_a_finding_is_never_an_instruction
24 failed, 109 passed in 10.83s
