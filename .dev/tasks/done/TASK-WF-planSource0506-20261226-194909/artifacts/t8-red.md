argv: uv run pytest .dev/eval-workspaces/exp-finding-followups/ -q
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=102 of=107 truncated=no
raw: .dev/evidence/TASK-WF-planSource0506-20261226-194909/t8-red-20261226T213918Z-922e9f48.log sha256=922e9f488de88295948d6febd90fe03e557f15b5bf225f656c514505c6a37437 bytes=8818 lines=107 redactions=0
@@ raw 6-107 sha256=5176c555ed57baff078936a5deb53997a90e17707b67f33a45d766bb58c2da9a
=================================== FAILURES ===================================
_____________________ test_result_files_of_a_complete_run ______________________
.dev/eval-workspaces/exp-finding-followups/test_score.py:474: in test_result_files_of_a_complete_run
    text, data, got = result(tmp_path, answers, ratings, cases)
                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_score.py:460: in result
    score.write_result(out, got, answers, ratings, list(usage), list(draft_rows), findings, cases, rule, scan=scan)
    ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'write_result'
__________________ test_result_files_of_runs_that_cannot_pass __________________
.dev/eval-workspaces/exp-finding-followups/test_score.py:498: in test_result_files_of_runs_that_cannot_pass
    text, data, got = result(tmp_path / "stopped", answers, real_only(ratings, key(1)), cases)
                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_score.py:460: in result
    score.write_result(out, got, answers, ratings, list(usage), list(draft_rows), findings, cases, rule, scan=scan)
    ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'write_result'
_______________________ test_grades_are_information_only _______________________
.dev/eval-workspaces/exp-finding-followups/test_score.py:526: in test_grades_are_information_only
    text, _, got = result(tmp_path / word, answers, ratings, cases, findings=findings)
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_score.py:460: in result
    score.write_result(out, got, answers, ratings, list(usage), list(draft_rows), findings, cases, rule, scan=scan)
    ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'write_result'
_______________________ test_the_counts_beside_the_lines _______________________
.dev/eval-workspaces/exp-finding-followups/test_score.py:547: in test_the_counts_beside_the_lines
    text, _, got = result(tmp_path, answers, ratings, cases, findings=findings)
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_score.py:460: in result
    score.write_result(out, got, answers, ratings, list(usage), list(draft_rows), findings, cases, rule, scan=scan)
    ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'write_result'
______________________ test_the_warning_of_unparsed_lines ______________________
.dev/eval-workspaces/exp-finding-followups/test_score.py:581: in test_the_warning_of_unparsed_lines
    text, _, got = result(tmp_path / folder, answers, ratings, cases, rule=rule)
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_score.py:460: in result
    score.write_result(out, got, answers, ratings, list(usage), list(draft_rows), findings, cases, rule, scan=scan)
    ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'write_result'
______________ test_missing_usage_counts_are_printed_and_left_out ______________
.dev/eval-workspaces/exp-finding-followups/test_score.py:595: in test_missing_usage_counts_are_printed_and_left_out
    text, _, got = result(tmp_path / "numbers", answers, ratings, cases, usage=rows)
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_score.py:460: in result
    score.write_result(out, got, answers, ratings, list(usage), list(draft_rows), findings, cases, rule, scan=scan)
    ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'write_result'
________________________ test_cleared_marks_stand_first ________________________
.dev/eval-workspaces/exp-finding-followups/test_score.py:615: in test_cleared_marks_stand_first
    text, _, got = result(tmp_path, answers, marked, cases)
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_score.py:460: in result
    score.write_result(out, got, answers, ratings, list(usage), list(draft_rows), findings, cases, rule, scan=scan)
    ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'write_result'
________ test_a_joined_draft_counts_to_the_package_of_its_first_source _________
.dev/eval-workspaces/exp-finding-followups/test_score.py:625: in test_a_joined_draft_counts_to_the_package_of_its_first_source
    text, _, _ = result(tmp_path, answers, ratings + both(key(80)), cases_for(answers))
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.dev/eval-workspaces/exp-finding-followups/test_score.py:460: in result
    score.write_result(out, got, answers, ratings, list(usage), list(draft_rows), findings, cases, rule, scan=scan)
    ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'write_result'
____________________ test_row_files_are_masked_and_scanned _____________________
.dev/eval-workspaces/exp-finding-followups/test_score.py:633: in test_row_files_are_masked_and_scanned
    assert score.write_rows(path, "answer", rows, scan=fine) == path and names(tmp_path) == ["answers.csv"]
           ^^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'write_rows'
__________________ test_result_files_are_all_written_or_none ___________________
.dev/eval-workspaces/exp-finding-followups/test_score.py:655: in test_result_files_are_all_written_or_none
    score.write_result(tmp_path, got, answers, ratings, [], [], [], cases, RULE, scan=scan)
    ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'write_result'
__________________________ test_score_has_one_writer ___________________________
.dev/eval-workspaces/exp-finding-followups/test_score.py:665: in test_score_has_one_writer
    assert text.count(".write_text(") == 1 and ".write_bytes(" not in text and "open(" not in text
E   assert (0 == 1)
E    +  where 0 = <built-in method count of str object at 0x5e53de86d0b0>('.write_text(')
E    +    where <built-in method count of str object at 0x5e53de86d0b0> = '"""Scorer of the finding follow-ups experiment (issue 1674, part 6).\n\nCounts the five pass lines and decides the ve...        "arm_a": arm_a(answers, ratings, rule, stages), "controls": controls(answers, ratings, rule, stages),\n    }\n'.count
_____________________ test_the_file_of_drafts_worth_filing _____________________
.dev/eval-workspaces/exp-finding-followups/test_score.py:672: in test_the_file_of_drafts_worth_filing
    result(tmp_path, answers, ratings, cases, draft_rows=rows)
.dev/eval-workspaces/exp-finding-followups/test_score.py:460: in result
    score.write_result(out, got, answers, ratings, list(usage), list(draft_rows), findings, cases, rule, scan=scan)
    ^^^^^^^^^^^^^^^^^^
E   AttributeError: module 'score' has no attribute 'write_result'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-finding-followups/test_score.py::test_result_files_of_a_complete_run
FAILED .dev/eval-workspaces/exp-finding-followups/test_score.py::test_result_files_of_runs_that_cannot_pass
FAILED .dev/eval-workspaces/exp-finding-followups/test_score.py::test_grades_are_information_only
FAILED .dev/eval-workspaces/exp-finding-followups/test_score.py::test_the_counts_beside_the_lines
FAILED .dev/eval-workspaces/exp-finding-followups/test_score.py::test_the_warning_of_unparsed_lines
FAILED .dev/eval-workspaces/exp-finding-followups/test_score.py::test_missing_usage_counts_are_printed_and_left_out
FAILED .dev/eval-workspaces/exp-finding-followups/test_score.py::test_cleared_marks_stand_first
FAILED .dev/eval-workspaces/exp-finding-followups/test_score.py::test_a_joined_draft_counts_to_the_package_of_its_first_source
FAILED .dev/eval-workspaces/exp-finding-followups/test_score.py::test_row_files_are_masked_and_scanned
FAILED .dev/eval-workspaces/exp-finding-followups/test_score.py::test_result_files_are_all_written_or_none
FAILED .dev/eval-workspaces/exp-finding-followups/test_score.py::test_score_has_one_writer
FAILED .dev/eval-workspaces/exp-finding-followups/test_score.py::test_the_file_of_drafts_worth_filing
12 failed, 290 passed in 13.83s
