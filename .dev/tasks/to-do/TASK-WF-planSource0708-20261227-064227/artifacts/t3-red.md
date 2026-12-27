argv: uv run pytest .dev/eval-workspaces/exp-finding-followups/test_score.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=28 of=29 truncated=no
raw: .dev/evidence/TASK-WF-planSource0708-20261227-025559/t3-red-20261227T042353Z-096eb54d.log sha256=096eb54d760795c10267266fb3bea7645ebcb494e4a227182327875ad1d2f7cb bytes=2628 lines=29 redactions=0
@@ raw 2-29 sha256=b6437375e1c0d2fd12888d20676b189a679e6de29611c7943b8627dfb5998571
=================================== FAILURES ===================================
______________________ test_only_a_complete_run_can_pass _______________________
.dev/eval-workspaces/exp-finding-followups/test_score.py:406: in test_only_a_complete_run_can_pass
    assert second and (got["verdict"], got["status"], got["label"], got["left_out"]) == ("FAIL", "incomplete", "", second)
E   AssertionError: assert ([['pB', 'stage 1 incomplete']] and ('FAIL', 'incomplete', '', []) == ('FAIL', 'inc...incomplete']])
E     
E     At index 3 diff: [] != [['pB', 'stage 1 incomplete']]
E     Use -v to get more diff)
____________ test_a_second_call_never_removes_an_earlier_result_set ____________
.dev/eval-workspaces/exp-finding-followups/test_score.py:669: in test_a_second_call_never_removes_an_earlier_result_set
    with pytest.raises(RuntimeError, match=re.escape(str(tmp_path))):
E   AssertionError: Regex pattern did not match.
E     Expected regex: '/tmp/pytest\\-of\\-coder/pytest\\-3586/test_a_second_call_never_remov0'
E     Actual message: 'comment scan: 1 hit (token)'
_ test_voided_runs_are_the_last_block_and_the_verdict_stays_last[voided0-- void-1: scored] _
.dev/eval-workspaces/exp-finding-followups/test_score.py:679: in test_voided_runs_are_the_last_block_and_the_verdict_stays_last
    score.write_result(tmp_path, got, answers, ratings, [], [], findings, cases, RULE, scan=fine, voided=voided)
E   TypeError: write_result() got an unexpected keyword argument 'voided'
_ test_voided_runs_are_the_last_block_and_the_verdict_stays_last[voided1-- voided runs: none] _
.dev/eval-workspaces/exp-finding-followups/test_score.py:679: in test_voided_runs_are_the_last_block_and_the_verdict_stays_last
    score.write_result(tmp_path, got, answers, ratings, [], [], findings, cases, RULE, scan=fine, voided=voided)
E   TypeError: write_result() got an unexpected keyword argument 'voided'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-finding-followups/test_score.py::test_only_a_complete_run_can_pass
FAILED .dev/eval-workspaces/exp-finding-followups/test_score.py::test_a_second_call_never_removes_an_earlier_result_set
FAILED .dev/eval-workspaces/exp-finding-followups/test_score.py::test_voided_runs_are_the_last_block_and_the_verdict_stays_last[voided0-- void-1: scored]
FAILED .dev/eval-workspaces/exp-finding-followups/test_score.py::test_voided_runs_are_the_last_block_and_the_verdict_stays_last[voided1-- voided runs: none]
4 failed, 36 passed in 100.39s (0:01:40)
