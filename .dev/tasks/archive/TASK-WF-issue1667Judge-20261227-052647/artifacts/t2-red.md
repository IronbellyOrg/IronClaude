argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_tokens.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=21 of=22 truncated=no
raw: .dev/evidence/TASK-WF-issue1667Judge-20261227-043637/t2-red-20261227T044537Z-5e64475a.log sha256=5e64475acb2632ec845a38790db635dbd08c6240c16a92140f86ec15759bd827 bytes=2012 lines=22 redactions=0
@@ raw 2-22 sha256=08bf58a3a70c9dad1058882c2916c1e1c1487857d2f40e41c85f02d4e956c2d9
=================================== FAILURES ===================================
____________ test_repeated_message_id_counts_once_and_subagents_add ____________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_tokens.py:16: in test_repeated_message_id_counts_once_and_subagents_add
    assert record["steps"][2]["tokens"] == plus(ONE, SUB)
E   AssertionError: assert None == {'input': 11, 'cache_write': 22, 'cache_read': 33, 'output': 44}
E    +  where {'input': 11, 'cache_write': 22, 'cache_read': 33, 'output': 44} = plus({'input': 10, 'cache_write': 20, 'cache_read': 30, 'output': 40}, {'input': 1, 'cache_write': 2, 'cache_read': 3, 'output': 4})
______________ test_no_usage_is_null_with_a_reason_and_never_zero ______________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_tokens.py:23: in test_no_usage_is_null_with_a_reason_and_never_zero
    assert record["tokens"] is None and record["nulls"]["tokens"]
                                        ^^^^^^^^^^^^^^^^^^^^^^^^^
E   KeyError: 'tokens'
_________ test_step_without_session_id_is_null_but_counted_in_the_run __________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_tokens.py:32: in test_step_without_session_id_is_null_but_counted_in_the_run
    assert record["steps"][2]["tokens"] is None and record["nulls"]["tokens:3-build"]
                                                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   KeyError: 'tokens:3-build'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_tokens.py::test_repeated_message_id_counts_once_and_subagents_add
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_tokens.py::test_no_usage_is_null_with_a_reason_and_never_zero
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_tokens.py::test_step_without_session_id_is_null_but_counted_in_the_run
3 failed in 0.10s
