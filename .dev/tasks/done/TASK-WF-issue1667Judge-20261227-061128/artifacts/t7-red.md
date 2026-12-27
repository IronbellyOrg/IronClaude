argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_examples.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=9 of=10 truncated=no
raw: .dev/evidence/TASK-WF-issue1667Judge-20261227-061128/t7-red-20261227T061451Z-ec7c6fd1.log sha256=ec7c6fd1a4e9d940f578398fc54f76fd370cb84a8c39140f361e4bc38de4729e bytes=760 lines=10 redactions=0
@@ raw 2-10 sha256=06492e6fbb75f7e7c830e8fc762a9448cc24bdc6ebb98f2c186ad32b0ae5178f
=================================== FAILURES ===================================
_____________ test_a_reason_outside_the_list_makes_the_judge_raise _____________
.dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_examples.py:44: in test_a_reason_outside_the_list_makes_the_judge_raise
    with pytest.raises(ValueError, match="stall"):
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   Failed: DID NOT RAISE ValueError
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-autonomy-suite/tests/test_judge_examples.py::test_a_reason_outside_the_list_makes_the_judge_raise
1 failed, 22 passed in 96.74s (0:01:36)
