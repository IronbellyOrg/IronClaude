argv: uv run pytest -p no:cacheprovider -q -rA tests/swarm/test_reduce.py -k did_not_succeed
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=38 of=45 truncated=no
raw: .dev/evidence/TASK-WF-part06Source-20261226-084437/t3-fail-20261226T095226Z-4cdc080b.log sha256=4cdc080b230018d028f601f5d3308cb8bc0137633d1c72b9fc49324edd79a0ad bytes=3119 lines=45 redactions=0
@@ raw 2-33 sha256=d182235eb9c728693a26a780e374463830b9cc40efba67609e27132becf7b9ad
=================================== FAILURES ===================================
___ test_merged_file_leaves_out_text_of_worker_that_did_not_succeed[timeout] ___
tests/swarm/test_reduce.py:615: in test_merged_file_leaves_out_text_of_worker_that_did_not_succeed
    _file_worker(tmp_path, 0, "fresh-0"),
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/swarm/test_reduce.py:606: in _file_worker
    return dataclasses.replace(_worker(index, status=status), final_path=str(final))
           ^^^^^^^^^^^
E   NameError: name 'dataclasses' is not defined
_ test_merged_file_leaves_out_text_of_worker_that_did_not_succeed[parse_error] _
tests/swarm/test_reduce.py:615: in test_merged_file_leaves_out_text_of_worker_that_did_not_succeed
    _file_worker(tmp_path, 0, "fresh-0"),
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/swarm/test_reduce.py:606: in _file_worker
    return dataclasses.replace(_worker(index, status=status), final_path=str(final))
           ^^^^^^^^^^^
E   NameError: name 'dataclasses' is not defined
_ test_merged_file_leaves_out_text_of_worker_that_did_not_succeed[proxy_error] _
tests/swarm/test_reduce.py:615: in test_merged_file_leaves_out_text_of_worker_that_did_not_succeed
    _file_worker(tmp_path, 0, "fresh-0"),
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
tests/swarm/test_reduce.py:606: in _file_worker
    return dataclasses.replace(_worker(index, status=status), final_path=str(final))
           ^^^^^^^^^^^
E   NameError: name 'dataclasses' is not defined
_____ test_injected_merge_gets_empty_path_for_worker_that_did_not_succeed ______
tests/swarm/test_reduce.py:646: in test_injected_merge_gets_empty_path_for_worker_that_did_not_succeed
    assert [w.final_path for w in calls[0]] == [
E   AssertionError: assert ['worker-00.f...-02.final.md'] == ['worker-00.f...-02.final.md']
E     
E     At index 1 diff: 'worker-01.final.md' != ''
E     Use -v to get more diff
@@ raw 40-45 sha256=adfb831e1e89147dd4167b302ff4ecf451df1f551410a59bc5bbd01c0519ca59
=========================== short test summary info ============================
FAILED tests/swarm/test_reduce.py::test_merged_file_leaves_out_text_of_worker_that_did_not_succeed[timeout]
FAILED tests/swarm/test_reduce.py::test_merged_file_leaves_out_text_of_worker_that_did_not_succeed[parse_error]
FAILED tests/swarm/test_reduce.py::test_merged_file_leaves_out_text_of_worker_that_did_not_succeed[proxy_error]
FAILED tests/swarm/test_reduce.py::test_injected_merge_gets_empty_path_for_worker_that_did_not_succeed
4 failed, 69 deselected, 1 warning in 1.89s
