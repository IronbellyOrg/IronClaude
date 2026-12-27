argv: uv run pytest .dev/eval-workspaces/exp-proof-checks -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=22 of=24 truncated=no
raw: .dev/evidence/TASK-WF-weakerTests-20261227-104413/extras-1-20261227T110500Z-13e0d1e6.log sha256=13e0d1e65f8e9391dbc60ec7bf487ff22cc64a3c3decdaaf4db6bc845718b648 bytes=1801 lines=24 redactions=0
@@ raw 3-24 sha256=f2909104999ba5b0ce64aa0623e632a591bad99051779b90d32426ad0a2a8bb3
=================================== FAILURES ===================================
_______________ test_pool_screen_and_run_over_a_made_up_history ________________
.dev/eval-workspaces/exp-proof-checks/tests/test_weaker_tests.py:141: in test_pool_screen_and_run_over_a_made_up_history
    assert check.pool(repo, rule(ids, since="2100-01-01 00:00:00 +0000")) == []
E   AssertionError: assert ['e9d1f85c4b5...100db471beb7'] == []
E     
E     Left contains 2 more items, first extra item: 'e9d1f85c4b5bd81c1e8b17ad9fe77d67a0132073'
E     Use -v to get more diff
__________ test_prepare_replaces_a_broken_case_and_pilot_writes_rows ___________
.dev/eval-workspaces/exp-proof-checks/tests/test_weaker_tests.py:166: in test_prepare_replaces_a_broken_case_and_pilot_writes_rows
    assert [r["case"] for r in cases["replaced"]] == [ids["broken"]]
E   AssertionError: assert ['e95edb770d5...7d67a0132073'] == ['e9d1f85c4b5...7d67a0132073']
E     
E     At index 0 diff: 'e95edb770d59074d0b2c704c45c04f50ba6dcbdd' != 'e9d1f85c4b5bd81c1e8b17ad9fe77d67a0132073'
E     Left contains one more item: 'e9d1f85c4b5bd81c1e8b17ad9fe77d67a0132073'
E     Use -v to get more diff
----------------------------- Captured stdout call -----------------------------
pool 3, scored 1, pilot 0, replaced 2
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-proof-checks/tests/test_weaker_tests.py::test_pool_screen_and_run_over_a_made_up_history
FAILED .dev/eval-workspaces/exp-proof-checks/tests/test_weaker_tests.py::test_prepare_replaces_a_broken_case_and_pilot_writes_rows
2 failed, 131 passed in 3.84s
