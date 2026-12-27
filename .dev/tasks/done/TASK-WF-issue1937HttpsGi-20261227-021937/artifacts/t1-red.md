argv: uv run pytest tests/skills/test_workflow_remediation.py -q -p no:cacheprovider -k medium_ids
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=58 of=65 truncated=no
raw: .dev/evidence/TASK-WF-issue1937HttpsGi-20261227-021937/t1-red-20261227T024610Z-4655d588.log sha256=4655d588a6b3b1980234cb2dac6b964a99182493067911fb23f233ad12ca5c9e bytes=4792 lines=65 redactions=0
@@ raw 2-49 sha256=295f483c96c660415e70e8a5893bd3b8f9b78308f317ca02cae8a43a2cbdf43d
=================================== FAILURES ===================================
_____ test_medium_ids_reads_all_ten_medium_findings_of_a_full_panel_report _____
tests/skills/test_workflow_remediation.py:2554: in test_medium_ids_reads_all_ten_medium_findings_of_a_full_panel_report
    assert out["ids"] == [f"R1:{i}" for i in _PANEL_IDS]
E   AssertionError: assert ['R1:N3', 'R1... 'R1:N8', ...] == ['R1:N3', 'R1... 'R1:N8', ...]
E     
E     Right contains one more item: 'R1:N12'
E     Use -v to get more diff
_________ test_medium_ids_reads_the_full_panel_report_that_place_saved _________
tests/skills/test_workflow_remediation.py:2568: in test_medium_ids_reads_the_full_panel_report_that_place_saved
    assert out["ids"] == [f"R2:{i}" for i in _PANEL_IDS]
E   AssertionError: assert ['R2:N3', 'R2... 'R2:N8', ...] == ['R2:N3', 'R2... 'R2:N8', ...]
E     
E     Right contains one more item: 'R2:N12'
E     Use -v to get more diff
_ test_medium_ids_one_anchor_and_category_with_different_claims_are_two_findings _
tests/skills/test_workflow_remediation.py:2588: in test_medium_ids_one_anchor_and_category_with_different_claims_are_two_findings
    assert out["ids"] == ["R1:F1", "R1:F2"] and out["medium"] == 2
E   AssertionError: assert (['R1:F1'] == ['R1:F1', 'R1:F2']
E     
E     Right contains one more item: 'R1:F2'
E     Use -v to get more diff)
__ test_medium_ids_an_older_row_with_another_claim_stays_with_its_own_number ___
tests/skills/test_workflow_remediation.py:2605: in test_medium_ids_an_older_row_with_another_claim_stays_with_its_own_number
    assert out["ids"] == ["R1:F1", "R2:F9"] and out["medium"] == 2
E   AssertionError: assert (['R1:F1'] == ['R1:F1', 'R2:F9']
E     
E     Right contains one more item: 'R2:F9'
E     Use -v to get more diff)
___ test_medium_ids_one_id_on_two_different_rows_is_printed_once_and_counted ___
tests/skills/test_workflow_remediation.py:2621: in test_medium_ids_one_id_on_two_different_rows_is_printed_once_and_counted
    assert out["ids"] == ["R1:F1"]
E   AssertionError: assert ['R1:F1', 'R1:F1'] == ['R1:F1']
E     
E     Left contains one more item: 'R1:F1'
E     Use -v to get more diff
_______ test_medium_ids_a_report_without_a_block_given_twice_counts_once _______
tests/skills/test_workflow_remediation.py:2629: in test_medium_ids_a_report_without_a_block_given_twice_counts_once
    assert out["unreadable"] == 2 and out["medium"] == 2 and out["ids"] == []
E   assert (4 == 2)
_________ test_medium_ids_a_saved_copy_of_the_given_report_counts_once _________
tests/skills/test_workflow_remediation.py:2642: in test_medium_ids_a_saved_copy_of_the_given_report_counts_once
    assert out["unreadable"] == 2 and out["medium"] == 2 and out["ids"] == []
E   assert (4 == 2)
____ test_medium_ids_identical_copies_use_the_first_stated_count_among_them ____
tests/skills/test_workflow_remediation.py:2654: in test_medium_ids_identical_copies_use_the_first_stated_count_among_them
    assert out["unreadable"] == 2 and out["medium"] == 2 and out["ids"] == []
E   assert (3 == 2)
@@ raw 56-65 sha256=7c747074430012ae9ce643b2aa685fd843f6693662b093f5fb1ba22b555b471b
=========================== short test summary info ============================
FAILED tests/skills/test_workflow_remediation.py::test_medium_ids_reads_all_ten_medium_findings_of_a_full_panel_report
FAILED tests/skills/test_workflow_remediation.py::test_medium_ids_reads_the_full_panel_report_that_place_saved
FAILED tests/skills/test_workflow_remediation.py::test_medium_ids_one_anchor_and_category_with_different_claims_are_two_findings
FAILED tests/skills/test_workflow_remediation.py::test_medium_ids_an_older_row_with_another_claim_stays_with_its_own_number
FAILED tests/skills/test_workflow_remediation.py::test_medium_ids_one_id_on_two_different_rows_is_printed_once_and_counted
FAILED tests/skills/test_workflow_remediation.py::test_medium_ids_a_report_without_a_block_given_twice_counts_once
FAILED tests/skills/test_workflow_remediation.py::test_medium_ids_a_saved_copy_of_the_given_report_counts_once
FAILED tests/skills/test_workflow_remediation.py::test_medium_ids_identical_copies_use_the_first_stated_count_among_them
8 failed, 16 passed, 340 deselected, 1 warning in 3.84s
