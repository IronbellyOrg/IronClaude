argv: uv run pytest .dev/eval-workspaces/exp-find-then-disprove/ -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=8 of=22 truncated=no
raw: .dev/evidence/TASK-WF-part04Request-20261227-104709/t3-green-20261227T110327Z-6d96e52b.log sha256=6d96e52b2f7627c4a6947399400cd3faf8c84e85c14d0e3d1a883f3dd73d93d9 bytes=1767 lines=22 redactions=0
@@ raw 15-22 sha256=99f8f94025ba6d3b4cd5483db91f6c28d890878fe069ec0113a192e4c288d63a
=================================== FAILURES ===================================
____ test_a_timed_out_call_takes_the_largest_valid_call_of_its_arm_and_step ____
.dev/eval-workspaces/exp-find-then-disprove/tests/test_counts.py:224: in test_a_timed_out_call_takes_the_largest_valid_call_of_its_arm_and_step
    assert counted["numbers"]["TA"] == 50 + 50
E   assert 70 == (50 + 50)
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_counts.py::test_a_timed_out_call_takes_the_largest_valid_call_of_its_arm_and_step
1 failed, 947 passed in 105.99s (0:01:45)
