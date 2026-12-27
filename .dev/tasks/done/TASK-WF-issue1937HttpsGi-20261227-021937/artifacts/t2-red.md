argv: uv run pytest tests/skills/test_workflow_remediation.py -q -p no:cacheprovider -k medium_ids
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=19 of=26 truncated=no
raw: .dev/evidence/TASK-WF-issue1937HttpsGi-20261227-021937/t2-red-20261227T025606Z-6df4b2a5.log sha256=6df4b2a5fac2061fe92de03d1589f2c76c5b92b0e16fec56e629dbbf7c255c25 bytes=2209 lines=26 redactions=0
@@ raw 2-15 sha256=4102a14bd28c6ec746727fd36cec918b58bac48be681970c3e406088dbb03df7
=================================== FAILURES ===================================
_____ test_medium_ids_a_malformed_row_inside_the_stated_count_counts_once ______
tests/skills/test_workflow_remediation.py:2813: in test_medium_ids_a_malformed_row_inside_the_stated_count_counts_once
    assert len(out["ids"]) == 8 and out["unreadable"] == 1 and out["medium"] == 9
E   AssertionError: assert (8 == 8 and 2 == 1)
E    +  where 8 = len(['R1:F1', 'R1:F2', 'R1:F3', 'R1:F4', 'R1:F5', 'R1:F6', ...])
_ test_medium_ids_a_malformed_row_beyond_the_stated_count_is_not_a_medium_finding _
tests/skills/test_workflow_remediation.py:2824: in test_medium_ids_a_malformed_row_beyond_the_stated_count_is_not_a_medium_finding
    assert out["unreadable"] == 0 and out["medium"] == 2
E   assert (1 == 0)
__________ test_medium_ids_reads_a_stated_count_written_in_block_form __________
tests/skills/test_workflow_remediation.py:2835: in test_medium_ids_reads_a_stated_count_written_in_block_form
    assert out["unreadable"] == 1 and out["medium"] == 3
E   assert (0 == 1)
@@ raw 22-26 sha256=00fbf54302fd8f5100f0a89ad5a99a5cf3f7ff7207b81adfde09237c9f702176
=========================== short test summary info ============================
FAILED tests/skills/test_workflow_remediation.py::test_medium_ids_a_malformed_row_inside_the_stated_count_counts_once
FAILED tests/skills/test_workflow_remediation.py::test_medium_ids_a_malformed_row_beyond_the_stated_count_is_not_a_medium_finding
FAILED tests/skills/test_workflow_remediation.py::test_medium_ids_reads_a_stated_count_written_in_block_form
3 failed, 26 passed, 340 deselected, 1 warning in 5.83s
