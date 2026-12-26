argv: uv run pytest tests/issue_pipeline -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=230 of=269 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261226-125605/t1-test-before-20261226T131609Z-cd57d36c.log sha256=cd57d36c527738e861c6eaa53596f6b5246fba29f5f33b55d86727e164e7411d bytes=21407 lines=269 redactions=0
@@ raw 34-235 sha256=9273ea098dfd63f64470f6ae3b8ced0f4949ba0db1b844999918ef6baa4f774f
=================================== FAILURES ===================================
___________ test_round_5_is_refused_again_after_an_approved_round_4 ____________
tests/issue_pipeline/test_approval_record.py:1216: in test_round_5_is_refused_again_after_an_approved_round_4
    made = ar.adopt_create(adir, 5, "plan", T, round=ar.MAX_ROUNDS + 1, **_YES)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   TypeError: adopt_create() got an unexpected keyword argument 'approval_words'
____________ test_the_cli_refuses_round_4_and_says_a_person_decides ____________
tests/issue_pipeline/test_approval_record.py:1240: in test_the_cli_refuses_round_4_and_says_a_person_decides
    opened = ar.adopt_create(adir, 5, "plan", T, round=4, **_YES)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   TypeError: adopt_create() got an unexpected keyword argument 'approval_words'
_ test_a_round_above_the_limit_without_all_three_values_is_approval_missing[changes0] _
tests/issue_pipeline/test_approval_record.py:1265: in test_a_round_above_the_limit_without_all_three_values_is_approval_missing
    assert _reason(
tests/issue_pipeline/test_approval_record.py:825: in _reason
    call()
tests/issue_pipeline/test_approval_record.py:1266: in <lambda>
    lambda: ar.adopt_create(adir, 5, "plan", T, round=ar.MAX_ROUNDS + 1, **given)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   TypeError: adopt_create() got an unexpected keyword argument 'approval_words'
_ test_a_round_above_the_limit_without_all_three_values_is_approval_missing[changes1] _
tests/issue_pipeline/test_approval_record.py:1265: in test_a_round_above_the_limit_without_all_three_values_is_approval_missing
    assert _reason(
tests/issue_pipeline/test_approval_record.py:825: in _reason
    call()
tests/issue_pipeline/test_approval_record.py:1266: in <lambda>
    lambda: ar.adopt_create(adir, 5, "plan", T, round=ar.MAX_ROUNDS + 1, **given)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   TypeError: adopt_create() got an unexpected keyword argument 'approval_words'
_ test_a_round_above_the_limit_without_all_three_values_is_approval_missing[changes2] _
tests/issue_pipeline/test_approval_record.py:1265: in test_a_round_above_the_limit_without_all_three_values_is_approval_missing
    assert _reason(
tests/issue_pipeline/test_approval_record.py:825: in _reason
    call()
tests/issue_pipeline/test_approval_record.py:1266: in <lambda>
    lambda: ar.adopt_create(adir, 5, "plan", T, round=ar.MAX_ROUNDS + 1, **given)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   TypeError: adopt_create() got an unexpected keyword argument 'approval_words'
_ test_a_round_above_the_limit_without_all_three_values_is_approval_missing[changes3] _
tests/issue_pipeline/test_approval_record.py:1265: in test_a_round_above_the_limit_without_all_three_values_is_approval_missing
    assert _reason(
tests/issue_pipeline/test_approval_record.py:825: in _reason
    call()
tests/issue_pipeline/test_approval_record.py:1266: in <lambda>
    lambda: ar.adopt_create(adir, 5, "plan", T, round=ar.MAX_ROUNDS + 1, **given)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   TypeError: adopt_create() got an unexpected keyword argument 'approval_words'
_ test_a_round_above_the_limit_without_all_three_values_is_approval_missing[changes4] _
tests/issue_pipeline/test_approval_record.py:1265: in test_a_round_above_the_limit_without_all_three_values_is_approval_missing
    assert _reason(
tests/issue_pipeline/test_approval_record.py:825: in _reason
    call()
tests/issue_pipeline/test_approval_record.py:1266: in <lambda>
    lambda: ar.adopt_create(adir, 5, "plan", T, round=ar.MAX_ROUNDS + 1, **given)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   TypeError: adopt_create() got an unexpected keyword argument 'approval_words'
_ test_a_round_above_the_limit_without_all_three_values_is_approval_missing[changes5] _
tests/issue_pipeline/test_approval_record.py:1265: in test_a_round_above_the_limit_without_all_three_values_is_approval_missing
    assert _reason(
tests/issue_pipeline/test_approval_record.py:825: in _reason
    call()
tests/issue_pipeline/test_approval_record.py:1266: in <lambda>
    lambda: ar.adopt_create(adir, 5, "plan", T, round=ar.MAX_ROUNDS + 1, **given)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   TypeError: adopt_create() got an unexpected keyword argument 'approval_words'
_ test_a_round_above_the_limit_without_all_three_values_is_approval_missing[changes6] _
tests/issue_pipeline/test_approval_record.py:1265: in test_a_round_above_the_limit_without_all_three_values_is_approval_missing
    assert _reason(
tests/issue_pipeline/test_approval_record.py:825: in _reason
    call()
tests/issue_pipeline/test_approval_record.py:1266: in <lambda>
    lambda: ar.adopt_create(adir, 5, "plan", T, round=ar.MAX_ROUNDS + 1, **given)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   TypeError: adopt_create() got an unexpected keyword argument 'approval_words'
_ test_a_round_above_the_limit_without_all_three_values_is_approval_missing[changes7] _
tests/issue_pipeline/test_approval_record.py:1265: in test_a_round_above_the_limit_without_all_three_values_is_approval_missing
    assert _reason(
tests/issue_pipeline/test_approval_record.py:825: in _reason
    call()
tests/issue_pipeline/test_approval_record.py:1266: in <lambda>
    lambda: ar.adopt_create(adir, 5, "plan", T, round=ar.MAX_ROUNDS + 1, **given)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   TypeError: adopt_create() got an unexpected keyword argument 'approval_words'
_ test_a_round_above_the_limit_without_all_three_values_is_approval_missing[changes8] _
tests/issue_pipeline/test_approval_record.py:1265: in test_a_round_above_the_limit_without_all_three_values_is_approval_missing
    assert _reason(
tests/issue_pipeline/test_approval_record.py:825: in _reason
    call()
tests/issue_pipeline/test_approval_record.py:1266: in <lambda>
    lambda: ar.adopt_create(adir, 5, "plan", T, round=ar.MAX_ROUNDS + 1, **given)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   TypeError: adopt_create() got an unexpected keyword argument 'approval_words'
_ test_a_round_above_the_limit_without_all_three_values_is_approval_missing[changes9] _
tests/issue_pipeline/test_approval_record.py:1265: in test_a_round_above_the_limit_without_all_three_values_is_approval_missing
    assert _reason(
tests/issue_pipeline/test_approval_record.py:825: in _reason
    call()
tests/issue_pipeline/test_approval_record.py:1266: in <lambda>
    lambda: ar.adopt_create(adir, 5, "plan", T, round=ar.MAX_ROUNDS + 1, **given)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   TypeError: adopt_create() got an unexpected keyword argument 'approval_words'
_ test_a_round_above_the_limit_without_all_three_values_is_approval_missing[changes10] _
tests/issue_pipeline/test_approval_record.py:1265: in test_a_round_above_the_limit_without_all_three_values_is_approval_missing
    assert _reason(
tests/issue_pipeline/test_approval_record.py:825: in _reason
    call()
tests/issue_pipeline/test_approval_record.py:1266: in <lambda>
    lambda: ar.adopt_create(adir, 5, "plan", T, round=ar.MAX_ROUNDS + 1, **given)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   TypeError: adopt_create() got an unexpected keyword argument 'approval_words'
_ test_a_round_above_the_limit_without_all_three_values_is_approval_missing[changes11] _
tests/issue_pipeline/test_approval_record.py:1265: in test_a_round_above_the_limit_without_all_three_values_is_approval_missing
    assert _reason(
tests/issue_pipeline/test_approval_record.py:825: in _reason
    call()
tests/issue_pipeline/test_approval_record.py:1266: in <lambda>
    lambda: ar.adopt_create(adir, 5, "plan", T, round=ar.MAX_ROUNDS + 1, **given)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   TypeError: adopt_create() got an unexpected keyword argument 'approval_words'
_ test_a_round_above_the_limit_without_all_three_values_is_approval_missing[changes12] _
tests/issue_pipeline/test_approval_record.py:1265: in test_a_round_above_the_limit_without_all_three_values_is_approval_missing
    assert _reason(
tests/issue_pipeline/test_approval_record.py:825: in _reason
    call()
tests/issue_pipeline/test_approval_record.py:1266: in <lambda>
    lambda: ar.adopt_create(adir, 5, "plan", T, round=ar.MAX_ROUNDS + 1, **given)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   TypeError: adopt_create() got an unexpected keyword argument 'approval_words'
__ test_a_round_above_the_limit_with_no_approval_argument_is_approval_missing __
tests/issue_pipeline/test_approval_record.py:1276: in test_a_round_above_the_limit_with_no_approval_argument_is_approval_missing
    assert _reason(lambda: ar.adopt_create(adir, 5, "plan", T, round=4)) == (
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/issue_pipeline/test_approval_record.py:824: in _reason
    with pytest.raises(ar.ApprovalError) as err:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   Failed: DID NOT RAISE ApprovalError
_ test_a_malformed_approval_value_is_bad_approval_and_writes_nothing[changes0] _
tests/issue_pipeline/test_approval_record.py:1297: in test_a_malformed_approval_value_is_bad_approval_and_writes_nothing
    assert _reason(lambda: ar.adopt_create(adir, 5, "plan", T, round=4, **given)) == (
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/issue_pipeline/test_approval_record.py:825: in _reason
    call()
tests/issue_pipeline/test_approval_record.py:1297: in <lambda>
    assert _reason(lambda: ar.adopt_create(adir, 5, "plan", T, round=4, **given)) == (
                           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   TypeError: adopt_create() got an unexpected keyword argument 'approval_words'
_ test_a_malformed_approval_value_is_bad_approval_and_writes_nothing[changes1] _
tests/issue_pipeline/test_approval_record.py:1297: in test_a_malformed_approval_value_is_bad_approval_and_writes_nothing
    assert _reason(lambda: ar.adopt_create(adir, 5, "plan", T, round=4, **given)) == (
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/issue_pipeline/test_approval_record.py:825: in _reason
    call()
tests/issue_pipeline/test_approval_record.py:1297: in <lambda>
    assert _reason(lambda: ar.adopt_create(adir, 5, "plan", T, round=4, **given)) == (
                           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   TypeError: adopt_create() got an unexpected keyword argument 'approval_words'
_ test_a_malformed_approval_value_is_bad_approval_and_writes_nothing[changes2] _
tests/issue_pipeline/test_approval_record.py:1297: in test_a_malformed_approval_value_is_bad_approval_and_writes_nothing
    assert _reason(lambda: ar.adopt_create(adir, 5, "plan", T, round=4, **given)) == (
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/issue_pipeline/test_approval_record.py:825: in _reason
    call()
tests/issue_pipeline/test_approval_record.py:1297: in <lambda>
    assert _reason(lambda: ar.adopt_create(adir, 5, "plan", T, round=4, **given)) == (
                           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   TypeError: adopt_create() got an unexpected keyword argument 'approval_words'
_ test_a_malformed_approval_value_is_bad_approval_and_writes_nothing[changes3] _
tests/issue_pipeline/test_approval_record.py:1297: in test_a_malformed_approval_value_is_bad_approval_and_writes_nothing
    assert _reason(lambda: ar.adopt_create(adir, 5, "plan", T, round=4, **given)) == (
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/issue_pipeline/test_approval_record.py:825: in _reason
    call()
tests/issue_pipeline/test_approval_record.py:1297: in <lambda>
    assert _reason(lambda: ar.adopt_create(adir, 5, "plan", T, round=4, **given)) == (
                           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   TypeError: adopt_create() got an unexpected keyword argument 'approval_words'
__ test_round_4_with_all_three_values_stores_them_and_they_survive_the_marks ___
tests/issue_pipeline/test_approval_record.py:1307: in test_round_4_with_all_three_values_stores_them_and_they_survive_the_marks
    made = ar.adopt_create(adir, 5, "plan", T, round=4, **_YES)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   TypeError: adopt_create() got an unexpected keyword argument 'approval_words'
_ test_free_text_words_are_stored_and_read_back_unchanged_and_the_ends_are_stripped _
tests/issue_pipeline/test_approval_record.py:1325: in test_free_text_words_are_stored_and_read_back_unchanged_and_the_ends_are_stripped
    ar.adopt_create(
E   TypeError: adopt_create() got an unexpected keyword argument 'approval_words'
_________ test_after_an_approved_round_4_round_5_needs_its_own_values __________
tests/issue_pipeline/test_approval_record.py:1344: in test_after_an_approved_round_4_round_5_needs_its_own_values
    ar.adopt_create(adir, 5, "plan", T, round=4, **_YES)
E   TypeError: adopt_create() got an unexpected keyword argument 'approval_words'
_ test_rounds_1_to_3_write_the_legacy_rows_with_or_without_the_values[False-given1] _
tests/issue_pipeline/test_approval_record.py:1365: in test_rounds_1_to_3_write_the_legacy_rows_with_or_without_the_values
    made = ar.adopt_create(
E   TypeError: adopt_create() got an unexpected keyword argument 'approval_words'
_ test_rounds_1_to_3_write_the_legacy_rows_with_or_without_the_values[True-given1] _
tests/issue_pipeline/test_approval_record.py:1365: in test_rounds_1_to_3_write_the_legacy_rows_with_or_without_the_values
    made = ar.adopt_create(
E   TypeError: adopt_create() got an unexpected keyword argument 'approval_words'
________ test_an_older_round_4_row_without_the_approval_stays_readable _________
tests/issue_pipeline/test_approval_record.py:1383: in test_an_older_round_4_row_without_the_approval_stays_readable
    assert ar.adopt_create(adir, 5, "plan", T, round=5, **_YES)["round"] == 5
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   TypeError: adopt_create() got an unexpected keyword argument 'approval_words'
@@ raw 242-269 sha256=8a720ae47f7e51aff1b845b99174c7979408eeba89bc68c65526c462337aeeae
=========================== short test summary info ============================
FAILED tests/issue_pipeline/test_approval_record.py::test_round_5_is_refused_again_after_an_approved_round_4
FAILED tests/issue_pipeline/test_approval_record.py::test_the_cli_refuses_round_4_and_says_a_person_decides
FAILED tests/issue_pipeline/test_approval_record.py::test_a_round_above_the_limit_without_all_three_values_is_approval_missing[changes0]
FAILED tests/issue_pipeline/test_approval_record.py::test_a_round_above_the_limit_without_all_three_values_is_approval_missing[changes1]
FAILED tests/issue_pipeline/test_approval_record.py::test_a_round_above_the_limit_without_all_three_values_is_approval_missing[changes2]
FAILED tests/issue_pipeline/test_approval_record.py::test_a_round_above_the_limit_without_all_three_values_is_approval_missing[changes3]
FAILED tests/issue_pipeline/test_approval_record.py::test_a_round_above_the_limit_without_all_three_values_is_approval_missing[changes4]
FAILED tests/issue_pipeline/test_approval_record.py::test_a_round_above_the_limit_without_all_three_values_is_approval_missing[changes5]
FAILED tests/issue_pipeline/test_approval_record.py::test_a_round_above_the_limit_without_all_three_values_is_approval_missing[changes6]
FAILED tests/issue_pipeline/test_approval_record.py::test_a_round_above_the_limit_without_all_three_values_is_approval_missing[changes7]
FAILED tests/issue_pipeline/test_approval_record.py::test_a_round_above_the_limit_without_all_three_values_is_approval_missing[changes8]
FAILED tests/issue_pipeline/test_approval_record.py::test_a_round_above_the_limit_without_all_three_values_is_approval_missing[changes9]
FAILED tests/issue_pipeline/test_approval_record.py::test_a_round_above_the_limit_without_all_three_values_is_approval_missing[changes10]
FAILED tests/issue_pipeline/test_approval_record.py::test_a_round_above_the_limit_without_all_three_values_is_approval_missing[changes11]
FAILED tests/issue_pipeline/test_approval_record.py::test_a_round_above_the_limit_without_all_three_values_is_approval_missing[changes12]
FAILED tests/issue_pipeline/test_approval_record.py::test_a_round_above_the_limit_with_no_approval_argument_is_approval_missing
FAILED tests/issue_pipeline/test_approval_record.py::test_a_malformed_approval_value_is_bad_approval_and_writes_nothing[changes0]
FAILED tests/issue_pipeline/test_approval_record.py::test_a_malformed_approval_value_is_bad_approval_and_writes_nothing[changes1]
FAILED tests/issue_pipeline/test_approval_record.py::test_a_malformed_approval_value_is_bad_approval_and_writes_nothing[changes2]
FAILED tests/issue_pipeline/test_approval_record.py::test_a_malformed_approval_value_is_bad_approval_and_writes_nothing[changes3]
FAILED tests/issue_pipeline/test_approval_record.py::test_round_4_with_all_three_values_stores_them_and_they_survive_the_marks
FAILED tests/issue_pipeline/test_approval_record.py::test_free_text_words_are_stored_and_read_back_unchanged_and_the_ends_are_stripped
FAILED tests/issue_pipeline/test_approval_record.py::test_after_an_approved_round_4_round_5_needs_its_own_values
FAILED tests/issue_pipeline/test_approval_record.py::test_rounds_1_to_3_write_the_legacy_rows_with_or_without_the_values[False-given1]
FAILED tests/issue_pipeline/test_approval_record.py::test_rounds_1_to_3_write_the_legacy_rows_with_or_without_the_values[True-given1]
FAILED tests/issue_pipeline/test_approval_record.py::test_an_older_round_4_row_without_the_approval_stays_readable
26 failed, 2293 passed, 1 warning in 21.54s
