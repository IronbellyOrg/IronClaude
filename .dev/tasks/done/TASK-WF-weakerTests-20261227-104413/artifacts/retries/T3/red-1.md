argv: uv run pytest .dev/eval-workspaces/exp-proof-checks/tests/test_weaker_tests.py -q -p no:cacheprovider -k joined
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=11 of=12 truncated=no
raw: .dev/evidence/TASK-WF-weakerTests-20261227-104413/red-1-20261227T111054Z-6ffaa698.log sha256=6ffaa6987135a2d604abbe19c773933a834725de84498eb7fbe221747494a3eb bytes=827 lines=12 redactions=0
@@ raw 2-12 sha256=e4a86f338d18df385581ba6fdf0951e76303a261baa1568e6bc35fe10b217dfc
=================================== FAILURES ===================================
_________________ test_two_checks_joined_by_and_are_not_a_loss _________________
.dev/eval-workspaces/exp-proof-checks/tests/test_weaker_tests.py:71: in test_two_checks_joined_by_and_are_not_a_loss
    assert kinds(check, "tests/test_a.py", two, "def test_a():\n    assert f() and g()\n") == ([], [])
E   AssertionError: assert (['looser'], []) == ([], [])
E     
E     At index 0 diff: ['looser'] != []
E     Use -v to get more diff
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-proof-checks/tests/test_weaker_tests.py::test_two_checks_joined_by_and_are_not_a_loss
1 failed, 27 deselected in 0.90s
