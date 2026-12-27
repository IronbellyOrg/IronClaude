argv: uv run pytest .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py -q
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=11 of=13 truncated=no
raw: .dev/evidence/TASK-WF-part06Source-20261227-110147/t6-red-2-20261227T115811Z-c13664d5.log sha256=c13664d5a86ce423cab6801e6e9008cbc6b21f9780de42abb5eb35312deb8295 bytes=1170 lines=13 redactions=0
@@ raw 3-13 sha256=454762a3fed85eb3d2c269ead17a74dcb63f7507af0f073c53137feaf2b6b931
=================================== FAILURES ===================================
____________ test_a_second_trial_makes_no_call_while_one_is_running ____________
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:733: in test_a_second_trial_makes_no_call_while_one_is_running
    assert run_trial(trial) == 2 and not trial[2]["calls"]
E   AssertionError: assert (0 == 2)
E    +  where 0 = run_trial((PosixPath('/tmp/pytest-of-coder/pytest-4528/test_a_second_trial_makes_no_c0/folder'), PosixPath('/tmp/pytest-of-coder...'P/T1', 'accepted'), ('P/T1', 'failed'), ('P/T2', 'accepted'), ('P/T2', 'failed'), ...], 'miss': set(), 'fail': set()}))
----------------------------- Captured stdout call -----------------------------
full run: grades: 28, misses: 0
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_second_trial_makes_no_call_while_one_is_running
1 failed, 83 passed, 1 skipped in 13.00s
