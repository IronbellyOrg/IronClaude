argv: uv run pytest .dev/eval-workspaces/exp-proof-checks/tests/test_weaker_tests.py -q -p no:cacheprovider -k more_shapes
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=19 of=20 truncated=no
raw: .dev/evidence/TASK-WF-weakerTests-20261227-104413/final-red-20261227T113121Z-f29f8de3.log sha256=f29f8de34a67c5c85fbcad39f76a760ec80a9101c9bd4f9718fbeb9a7ce31852 bytes=1478 lines=20 redactions=0
@@ raw 2-20 sha256=93b74d374c919a8d253dd0a0bd153911c443b82f51f7f37d7a36dae822b4613c
=================================== FAILURES ===================================
_ test_more_shapes[tests/test_a.py--win = pytest.mark.xfail(WIN)\n@win\ndef test_a():\n    f()\n-expected9] _
.dev/eval-workspaces/exp-proof-checks/tests/test_weaker_tests.py:54: in test_more_shapes
    assert kinds(check, path, before, after)[0] == expected
E   AssertionError: assert ['skip'] == []
E     
E     Left contains one more item: 'skip'
E     Use -v to get more diff
_ test_more_shapes[tests/test_a.py--win = pytest.mark.xfail(condition=WIN)\n@win\nclass TestN:\n    def test_a(self):\n        f()\n-expected10] _
.dev/eval-workspaces/exp-proof-checks/tests/test_weaker_tests.py:54: in test_more_shapes
    assert kinds(check, path, before, after)[0] == expected
E   AssertionError: assert ['skip'] == []
E     
E     Left contains one more item: 'skip'
E     Use -v to get more diff
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-proof-checks/tests/test_weaker_tests.py::test_more_shapes[tests/test_a.py--win = pytest.mark.xfail(WIN)\n@win\ndef test_a():\n    f()\n-expected9]
FAILED .dev/eval-workspaces/exp-proof-checks/tests/test_weaker_tests.py::test_more_shapes[tests/test_a.py--win = pytest.mark.xfail(condition=WIN)\n@win\nclass TestN:\n    def test_a(self):\n        f()\n-expected10]
2 failed, 12 passed, 17 deselected in 1.02s
