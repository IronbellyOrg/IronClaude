argv: uv run pytest /tmp/sc1672/old.vmqgxp/test_testdiff.py --rootdir /tmp/sc1672/old.vmqgxp -c /dev/null -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=65 of=66 truncated=no
raw: .dev/evidence/TASK-WF-proofBase-20261227-045543/red-5-20261227T062852Z-b51838f1.log sha256=b51838f18b5532fa81c78aae9f91678ff4c1261fc45811f5234d2f0a36ca426b bytes=4304 lines=66 redactions=0
@@ raw 2-66 sha256=68ae707e5cb4d41d506966555944c55cbf975cf062ba48baaa36ed01ac0216cb
=================================== FAILURES ===================================
_ test_an_untouched_repeated_test_is_not_reported[def test_c():\n    assert 1\n-def test_c():\n    assert 2\ndef test_c():\n    assert 1\n-1] _

before = 'def test_c():\n    assert 1\n'
after = 'def test_c():\n    assert 2\ndef test_c():\n    assert 1\n', added = 1

    @pytest.mark.parametrize("before, after, added", [(ONE, TWO + ONE, 1), (TWO + ONE, ONE, 0), (ONE, "@skip\n" + ONE + ONE, 1)])
    def test_an_untouched_repeated_test_is_not_reported(before, after, added):
        result = testdiff.changed_tests(before, after)
>       assert ([t["before"] for t in result["tests"]], result["helper_changed"]) == ([None] * added, False)
E       assert ([<ast.Functi... None], False) == ([None], False)
E         
E         At index 0 diff: [<ast.FunctionDef object at 0x77b315f3b290>, None] != [None]
E         Use -v to get more diff

/tmp/sc1672/old.vmqgxp/test_testdiff.py:83: AssertionError
_ test_an_untouched_repeated_test_is_not_reported[def test_c():\n    assert 2\ndef test_c():\n    assert 1\n-def test_c():\n    assert 1\n-0] _

before = 'def test_c():\n    assert 2\ndef test_c():\n    assert 1\n'
after = 'def test_c():\n    assert 1\n', added = 0

    @pytest.mark.parametrize("before, after, added", [(ONE, TWO + ONE, 1), (TWO + ONE, ONE, 0), (ONE, "@skip\n" + ONE + ONE, 1)])
    def test_an_untouched_repeated_test_is_not_reported(before, after, added):
        result = testdiff.changed_tests(before, after)
>       assert ([t["before"] for t in result["tests"]], result["helper_changed"]) == ([None] * added, False)
E       assert ([<ast.Functi...ac10>], False) == ([], False)
E         
E         At index 0 diff: [<ast.FunctionDef object at 0x77b315faac10>] != []
E         Use -v to get more diff

/tmp/sc1672/old.vmqgxp/test_testdiff.py:83: AssertionError
_ test_an_untouched_repeated_test_is_not_reported[def test_c():\n    assert 1\n-@skip\ndef test_c():\n    assert 1\ndef test_c():\n    assert 1\n-1] _

before = 'def test_c():\n    assert 1\n'
after = '@skip\ndef test_c():\n    assert 1\ndef test_c():\n    assert 1\n'
added = 1

    @pytest.mark.parametrize("before, after, added", [(ONE, TWO + ONE, 1), (TWO + ONE, ONE, 0), (ONE, "@skip\n" + ONE + ONE, 1)])
    def test_an_untouched_repeated_test_is_not_reported(before, after, added):
        result = testdiff.changed_tests(before, after)
>       assert ([t["before"] for t in result["tests"]], result["helper_changed"]) == ([None] * added, False)
E       assert ([<ast.Functi... None], False) == ([None], False)
E         
E         At index 0 diff: [<ast.FunctionDef object at 0x77b315e44b90>, None] != [None]
E         Use -v to get more diff

/tmp/sc1672/old.vmqgxp/test_testdiff.py:83: AssertionError
__________ test_a_class_added_under_a_used_name_changes_no_class_line __________

    def test_a_class_added_under_a_used_name_changes_no_class_line():
        before = "class T:\n    def test_a(self):\n        pass\n"
        after = "@skip\nclass T:\n    def test_b(self):\n        pass\n" + before
>       assert names_and_flag(before, after) == (["T.test_b"], False)
E       AssertionError: assert (['T.test_b'], True) == (['T.test_b'], False)
E         
E         At index 1 diff: True != False
E         Use -v to get more diff

/tmp/sc1672/old.vmqgxp/test_testdiff.py:89: AssertionError
=========================== short test summary info ============================
FAILED ../../../../../../tmp/sc1672/old.vmqgxp/test_testdiff.py::test_an_untouched_repeated_test_is_not_reported[def test_c():\n    assert 1\n-def test_c():\n    assert 2\ndef test_c():\n    assert 1\n-1]
FAILED ../../../../../../tmp/sc1672/old.vmqgxp/test_testdiff.py::test_an_untouched_repeated_test_is_not_reported[def test_c():\n    assert 2\ndef test_c():\n    assert 1\n-def test_c():\n    assert 1\n-0]
FAILED ../../../../../../tmp/sc1672/old.vmqgxp/test_testdiff.py::test_an_untouched_repeated_test_is_not_reported[def test_c():\n    assert 1\n-@skip\ndef test_c():\n    assert 1\ndef test_c():\n    assert 1\n-1]
FAILED ../../../../../../tmp/sc1672/old.vmqgxp/test_testdiff.py::test_a_class_added_under_a_used_name_changes_no_class_line
4 failed, 26 passed in 7.06s
