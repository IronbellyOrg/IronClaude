argv: uv run pytest tests/issue_pipeline tests/hooks/test_launch_level_guard_worker.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=118 of=162 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261226-125605/t2-test-before-20261226T132344Z-fec56c5b.log sha256=fec56c5bcd9661abfcbd1ea78fbfc4c70c32ed4b876b8f4dc3f60e50c4489721 bytes=11922 lines=162 redactions=0
@@ raw 39-139 sha256=a1f8b7eba653176f1c650340ca84d2442cbaeb9dffb2c97f7fa4d8ac4339ded3
=================================== FAILURES ===================================
____________ test_the_cli_refuses_round_4_and_says_a_person_decides ____________
tests/issue_pipeline/test_approval_record.py:1242: in test_the_cli_refuses_round_4_and_says_a_person_decides
    for needed in (*_OPTIONS, pipeline_cli.ROUND_APPROVAL_PHRASE):
                              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'superclaude.cli.issue_pipeline.cli' has no attribute 'ROUND_APPROVAL_PHRASE'
_ test_the_cli_refuses_round_4_without_all_three_options_and_writes_nothing[given0] _
tests/issue_pipeline/test_approval_record.py:1464: in test_the_cli_refuses_round_4_without_all_three_options_and_writes_nothing
    assert lines[0] == "refused:approval-missing" and len(lines) == 2
E   AssertionError: assert ('refused:approval-missing' == 'refused:approval-missing'
E     
E       refused:approval-missing and 1 == 2)
E    +  where 1 = len(['refused:approval-missing'])
_ test_the_cli_refuses_round_4_without_all_three_options_and_writes_nothing[given1] _
tests/issue_pipeline/test_approval_record.py:1462: in test_the_cli_refuses_round_4_without_all_three_options_and_writes_nothing
    assert refused.exit_code == 1
E   assert 2 == 1
E    +  where 2 = <Result SystemExit(2)>.exit_code
_ test_the_cli_refuses_round_4_without_all_three_options_and_writes_nothing[given2] _
tests/issue_pipeline/test_approval_record.py:1462: in test_the_cli_refuses_round_4_without_all_three_options_and_writes_nothing
    assert refused.exit_code == 1
E   assert 2 == 1
E    +  where 2 = <Result SystemExit(2)>.exit_code
_ test_the_cli_refuses_round_4_without_all_three_options_and_writes_nothing[given3] _
tests/issue_pipeline/test_approval_record.py:1462: in test_the_cli_refuses_round_4_without_all_three_options_and_writes_nothing
    assert refused.exit_code == 1
E   assert 2 == 1
E    +  where 2 = <Result SystemExit(2)>.exit_code
_ test_the_cli_refuses_round_4_without_all_three_options_and_writes_nothing[given4] _
tests/issue_pipeline/test_approval_record.py:1462: in test_the_cli_refuses_round_4_without_all_three_options_and_writes_nothing
    assert refused.exit_code == 1
E   assert 2 == 1
E    +  where 2 = <Result SystemExit(2)>.exit_code
_ test_the_cli_refuses_round_4_without_all_three_options_and_writes_nothing[given5] _
tests/issue_pipeline/test_approval_record.py:1462: in test_the_cli_refuses_round_4_without_all_three_options_and_writes_nothing
    assert refused.exit_code == 1
E   assert 2 == 1
E    +  where 2 = <Result SystemExit(2)>.exit_code
_ test_the_cli_refuses_round_4_without_all_three_options_and_writes_nothing[given6] _
tests/issue_pipeline/test_approval_record.py:1462: in test_the_cli_refuses_round_4_without_all_three_options_and_writes_nothing
    assert refused.exit_code == 1
E   assert 2 == 1
E    +  where 2 = <Result SystemExit(2)>.exit_code
_ test_the_cli_refuses_round_4_without_all_three_options_and_writes_nothing[given7] _
tests/issue_pipeline/test_approval_record.py:1462: in test_the_cli_refuses_round_4_without_all_three_options_and_writes_nothing
    assert refused.exit_code == 1
E   assert 2 == 1
E    +  where 2 = <Result SystemExit(2)>.exit_code
_________ test_the_cli_refuses_a_bad_approval_date_and_writes_nothing __________
tests/issue_pipeline/test_approval_record.py:1490: in test_the_cli_refuses_a_bad_approval_date_and_writes_nothing
    assert refused.exit_code == 1
E   assert 2 == 1
E    +  where 2 = <Result SystemExit(2)>.exit_code
___ test_the_cli_opens_round_4_with_all_three_options_and_the_row_holds_them ___
tests/issue_pipeline/test_approval_record.py:1501: in test_the_cli_opens_round_4_with_all_three_options_and_the_row_holds_them
    opened = _cli_json(
tests/issue_pipeline/test_approval_record.py:1577: in _cli_json
    assert result.exit_code == 0, result.output
E   AssertionError: Usage: issue-pipeline adopt-create [OPTIONS] APPROVALS_DIR
E     Try 'issue-pipeline adopt-create --help' for help.
E     
E     Error: No such option '--approval-words'.
E     
E   assert 2 == 0
E    +  where 2 = <Result SystemExit(2)>.exit_code
____ test_the_adopt_create_help_names_the_three_options_and_adopt_mark_none ____
tests/issue_pipeline/test_approval_record.py:1516: in test_the_adopt_create_help_names_the_three_options_and_adopt_mark_none
    pipeline_cli.ROUND_APPROVAL_PHRASE,
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'superclaude.cli.issue_pipeline.cli' has no attribute 'ROUND_APPROVAL_PHRASE'
____________ test_the_help_and_the_refusal_texts_use_the_same_words ____________
tests/issue_pipeline/test_approval_record.py:1527: in test_the_help_and_the_refusal_texts_use_the_same_words
    assert pipeline_cli.ROUND_APPROVAL_PHRASE == (
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'superclaude.cli.issue_pipeline.cli' has no attribute 'ROUND_APPROVAL_PHRASE'
____ test_the_cli_prints_no_round_approval_for_rounds_1_to_3[False-given1] _____
tests/issue_pipeline/test_approval_record.py:1556: in test_the_cli_prints_no_round_approval_for_rounds_1_to_3
    made = _cli_json("adopt-create", *base, *named, *given)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/issue_pipeline/test_approval_record.py:1577: in _cli_json
    assert result.exit_code == 0, result.output
E   AssertionError: Usage: issue-pipeline adopt-create [OPTIONS] APPROVALS_DIR
E     Try 'issue-pipeline adopt-create --help' for help.
E     
E     Error: No such option '--approval-words'.
E     
E   assert 2 == 0
E    +  where 2 = <Result SystemExit(2)>.exit_code
_____ test_the_cli_prints_no_round_approval_for_rounds_1_to_3[True-given1] _____
tests/issue_pipeline/test_approval_record.py:1556: in test_the_cli_prints_no_round_approval_for_rounds_1_to_3
    made = _cli_json("adopt-create", *base, *named, *given)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/issue_pipeline/test_approval_record.py:1577: in _cli_json
    assert result.exit_code == 0, result.output
E   AssertionError: Usage: issue-pipeline adopt-create [OPTIONS] APPROVALS_DIR
E     Try 'issue-pipeline adopt-create --help' for help.
E     
E     Error: No such option '--approval-words'.
E     
E   assert 2 == 0
E    +  where 2 = <Result SystemExit(2)>.exit_code
@@ raw 146-162 sha256=868b08636b87e9bdf19ded3e868859fc2e561893ae7df790c8c768067e525572
=========================== short test summary info ============================
FAILED tests/issue_pipeline/test_approval_record.py::test_the_cli_refuses_round_4_and_says_a_person_decides
FAILED tests/issue_pipeline/test_approval_record.py::test_the_cli_refuses_round_4_without_all_three_options_and_writes_nothing[given0]
FAILED tests/issue_pipeline/test_approval_record.py::test_the_cli_refuses_round_4_without_all_three_options_and_writes_nothing[given1]
FAILED tests/issue_pipeline/test_approval_record.py::test_the_cli_refuses_round_4_without_all_three_options_and_writes_nothing[given2]
FAILED tests/issue_pipeline/test_approval_record.py::test_the_cli_refuses_round_4_without_all_three_options_and_writes_nothing[given3]
FAILED tests/issue_pipeline/test_approval_record.py::test_the_cli_refuses_round_4_without_all_three_options_and_writes_nothing[given4]
FAILED tests/issue_pipeline/test_approval_record.py::test_the_cli_refuses_round_4_without_all_three_options_and_writes_nothing[given5]
FAILED tests/issue_pipeline/test_approval_record.py::test_the_cli_refuses_round_4_without_all_three_options_and_writes_nothing[given6]
FAILED tests/issue_pipeline/test_approval_record.py::test_the_cli_refuses_round_4_without_all_three_options_and_writes_nothing[given7]
FAILED tests/issue_pipeline/test_approval_record.py::test_the_cli_refuses_a_bad_approval_date_and_writes_nothing
FAILED tests/issue_pipeline/test_approval_record.py::test_the_cli_opens_round_4_with_all_three_options_and_the_row_holds_them
FAILED tests/issue_pipeline/test_approval_record.py::test_the_adopt_create_help_names_the_three_options_and_adopt_mark_none
FAILED tests/issue_pipeline/test_approval_record.py::test_the_help_and_the_refusal_texts_use_the_same_words
FAILED tests/issue_pipeline/test_approval_record.py::test_the_cli_prints_no_round_approval_for_rounds_1_to_3[False-given1]
FAILED tests/issue_pipeline/test_approval_record.py::test_the_cli_prints_no_round_approval_for_rounds_1_to_3[True-given1]
15 failed, 2688 passed, 1 warning in 34.07s
