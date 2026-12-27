import pytest
import testdiff

BEFORE = """
LIMIT = 1

def helper():
    return 1

def test_a():
    assert helper() == LIMIT

class TestB:
    def test_b(self):
        assert True
"""


def diff(old, new):
    result = testdiff.changed_tests(BEFORE, BEFORE.replace(old, new))
    return [t["name"] for t in result["tests"]], result["helper_changed"]


@pytest.mark.parametrize("old, new, names", [
    ("== LIMIT", "<= LIMIT", ["test_a"]),
    ("        assert True", "        assert 1", ["TestB.test_b"]),
    ("def test_a", "@slow\ndef test_a", ["test_a"]),
    ("class TestB:", "def test_c():\n    pass\n\nclass TestB:", ["test_c"]),
    ("class TestB:", "class Cases(Base):\n    def test_d(self):\n        pass\n\nclass TestB:", ["Cases.test_d"]),
])
def test_edited_and_added_tests(old, new, names):
    assert diff(old, new) == (names, False)


def test_an_added_test_has_no_earlier_node():
    (added,) = testdiff.changed_tests("", "def test_c():\n    pass")["tests"]
    assert added["before"] is None and added["after"].name == "test_c"


def test_comments_and_formatting_change_nothing():
    assert diff("    return 1", "    return (1)  # same\n") == ([], False)


@pytest.mark.parametrize("old, new", [
    ("return 1", "return 2"),
    ("LIMIT = 1", "LIMIT = 2"),
    ("def helper", "@fixture\ndef helper"),
    ("class TestB:", "@skip\nclass TestB:"),
    ("LIMIT = 1", "LIMIT = 2\nLIMIT = 1"),
])
def test_a_changed_helper_is_reported_without_unedited_tests(old, new):
    assert diff(old, new) == ([], True)


def names_and_flag(before, after):
    result = testdiff.changed_tests(before, after)
    return [t["name"] for t in result["tests"]], result["helper_changed"]


@pytest.mark.parametrize("head, tail", [
    ("if A:", ""), ("with ctx():", ""), ("try:", "except E:\n    pass\n"),
    ("for x in y:", ""), ("while A:", ""), ("match x:\n    case 1:", ""),
])
def test_a_test_inside_a_block_is_found(head, tail):
    before = f"{head}\n        def test_c():\n            assert 1\n{tail}"
    assert names_and_flag(before, before.replace("assert 1", "assert 2")) == (["test_c"], False)


TWICE = "if A:\n    def test_c():\n        assert 1\nelse:\n    def test_c():\n        assert 2\n"


@pytest.mark.parametrize("old, new, n", [("1", "3", 1), ("12", "21", 2)])  # one branch edited, then both swapped
def test_each_branch_of_a_repeated_test_is_compared(old, new, n):
    assert names_and_flag(TWICE, TWICE.translate(str.maketrans(old, new))) == (["test_c"] * n, False)


ONE, TWO = "def test_c():\n    assert 1\n", "def test_c():\n    assert 2\n"


@pytest.mark.parametrize("before, after, added", [(ONE, TWO + ONE, 1), (TWO + ONE, ONE, 0), (ONE, "@skip\n" + ONE + ONE, 1)])
def test_an_untouched_repeated_test_is_not_reported(before, after, added):
    result = testdiff.changed_tests(before, after)
    assert ([t["before"] for t in result["tests"]], result["helper_changed"]) == ([None] * added, False)


def test_a_class_added_under_a_used_name_changes_no_class_line():
    before = "class T:\n    def test_a(self):\n        pass\n"
    after = "@skip\nclass T:\n    def test_b(self):\n        pass\n" + before
    assert names_and_flag(before, after) == (["T.test_b"], False)


@pytest.mark.parametrize("before, old, new", [
    (TWICE, "if A:", "if B:"),
    ("@skip\nclass T:\n    pass\nclass T:\n    pass\n", "@skip\n", ""), ("class T(x):\n    pass\n", "class T(x):", "@x\nclass T:"), ("@s\nclass T:\n 1\nclass T:\n 1\n", "@s\nclass T:\n 1\nclass T:\n 1\n", "class T:\n 1\n@s\nclass T:\n 1\n"),
    ("try:\n    pass\nexcept E as e:\n    pass\n", "as e", "as f"), ("match x:\n case 1:\n  def test_a(): 1\n case 2:\n  def test_b(): 2\n", "1:\n  def test_a(): 1\n case 2:\n  def test_b(): 2", "2:\n  def test_b(): 2\n case 1:\n  def test_a(): 1"),
    pytest.param("class T[A]:\n    pass\n", "[A]", "[B]", marks=pytest.mark.skipif("sys.version_info < (3, 12)", reason="3.12")),
])
def test_a_moved_condition_or_a_repeated_class_line_is_reported(before, old, new):
    assert names_and_flag(before, before.replace(old, new)) == ([], True)


@pytest.mark.parametrize("old, new, side", [("def (", BEFORE, "earlier"), (BEFORE, "def (", "later")])
def test_a_file_that_does_not_parse_names_its_side(old, new, side):
    with pytest.raises(ValueError, match=side):
        testdiff.changed_tests(old, new)
