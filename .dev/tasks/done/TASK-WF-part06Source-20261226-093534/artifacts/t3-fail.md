argv: uv run pytest -p no:cacheprovider -q -rA tests/swarm/test_reduce.py -k did_not_succeed
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=53 of=60 truncated=no
raw: .dev/evidence/TASK-WF-part06Source-20261226-084437/t3-fail-20261226T095246Z-a1643087.log sha256=a1643087007febddccf3736e5f1fa222ecb700f0878e131c38583f074f18ae6e bytes=3134 lines=60 redactions=0
@@ raw 2-48 sha256=81a2accc85bb0bb8ef1b55902720a14f87c174174b284c50ec8060dcc3a1ceba
=================================== FAILURES ===================================
___ test_merged_file_leaves_out_text_of_worker_that_did_not_succeed[timeout] ___
tests/swarm/test_reduce.py:628: in test_merged_file_leaves_out_text_of_worker_that_did_not_succeed
    assert "OLD-REVIEW-TEXT" not in merged
E   AssertionError: assert 'OLD-REVIEW-TEXT' not in '## From stu...n\nfresh-2\n'
E     
E     'OLD-REVIEW-TEXT' is contained here:
E        (100ms)
E       
E       OLD-REVIEW-TEXT
E       
E       ## From stub-model (100ms)
E       
E       fresh-2
_ test_merged_file_leaves_out_text_of_worker_that_did_not_succeed[parse_error] _
tests/swarm/test_reduce.py:628: in test_merged_file_leaves_out_text_of_worker_that_did_not_succeed
    assert "OLD-REVIEW-TEXT" not in merged
E   AssertionError: assert 'OLD-REVIEW-TEXT' not in '## From stu...n\nfresh-2\n'
E     
E     'OLD-REVIEW-TEXT' is contained here:
E        (100ms)
E       
E       OLD-REVIEW-TEXT
E       
E       ## From stub-model (100ms)
E       
E       fresh-2
_ test_merged_file_leaves_out_text_of_worker_that_did_not_succeed[proxy_error] _
tests/swarm/test_reduce.py:628: in test_merged_file_leaves_out_text_of_worker_that_did_not_succeed
    assert "OLD-REVIEW-TEXT" not in merged
E   AssertionError: assert 'OLD-REVIEW-TEXT' not in '## From stu...n\nfresh-2\n'
E     
E     'OLD-REVIEW-TEXT' is contained here:
E        (100ms)
E       
E       OLD-REVIEW-TEXT
E       
E       ## From stub-model (100ms)
E       
E       fresh-2
_____ test_injected_merge_gets_empty_path_for_worker_that_did_not_succeed ______
tests/swarm/test_reduce.py:647: in test_injected_merge_gets_empty_path_for_worker_that_did_not_succeed
    assert [w.final_path for w in calls[0]] == [
E   AssertionError: assert ['worker-00.f...-02.final.md'] == ['worker-00.f...-02.final.md']
E     
E     At index 1 diff: 'worker-01.final.md' != ''
E     Use -v to get more diff
@@ raw 55-60 sha256=dd9ffed42397bf09429340aebb2375e01e5035f6363a9f9a3fbaa7afeb02664a
=========================== short test summary info ============================
FAILED tests/swarm/test_reduce.py::test_merged_file_leaves_out_text_of_worker_that_did_not_succeed[timeout]
FAILED tests/swarm/test_reduce.py::test_merged_file_leaves_out_text_of_worker_that_did_not_succeed[parse_error]
FAILED tests/swarm/test_reduce.py::test_merged_file_leaves_out_text_of_worker_that_did_not_succeed[proxy_error]
FAILED tests/swarm/test_reduce.py::test_injected_merge_gets_empty_path_for_worker_that_did_not_succeed
4 failed, 69 deselected, 1 warning in 1.68s
