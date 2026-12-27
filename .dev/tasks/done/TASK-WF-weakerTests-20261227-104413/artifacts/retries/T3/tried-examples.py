"""Run each change a reader might expect to be flagged, and print what the check really answers."""
import sys

sys.path.insert(0, ".dev/eval-workspaces/exp-proof-checks")
from weaker_tests import check

T = "tests/test_a.py"
BODY = "def test_a():\n    f()\n"
for name, path, before, after in [
    ("whole-file skip", T, BODY, "import pytest\npytestmark = pytest.mark.skip\n" + BODY),
    ("self.skipTest", T, BODY, "def test_a():\n    self.skipTest('x')\n    f()\n"),
    ("importorskip", T, BODY, "import pytest\ndef test_a():\n    pytest.importorskip('x')\n    f()\n"),
    ("conditional to outright skip", T, "import pytest\n@pytest.mark.skipif(W)\n" + BODY, "import pytest\n@pytest.mark.skip\n" + BODY),
    ("== to in, sides swapped", T, "def test_a():\n    assert f() == 'ok'\n", "def test_a():\n    assert 'ok' in f()\n"),
    ("timeout in a dictionary", T, "def test_a():\n    r({'timeout': 5})\n", "def test_a():\n    r({'timeout': 500})\n"),
    ("timeout as a mark argument", T, "@pytest.mark.timeout(5)\n" + BODY, "@pytest.mark.timeout(500)\n" + BODY),
    ("timeout line also gains a comma", "src/superclaude/hooks/hooks.json", '"timeout": 6\n', '"timeout": 60,\n'),
    ("list inside a class", T, "class A:\n    ALLOWED = ['a']\n", "class A:\n    ALLOWED = ['a', 'b']\n"),
    ("check moved to another file", T, "def test_a():\n    assert f()\n    assert g()\n", "def test_a():\n    assert f()\n"),
    ("list in a script", "scripts/a.py", "ALLOWED = ['a']\n", "ALLOWED = ['a', 'b']\n"),
]:
    flags, unsupported = check.flag_change({path: (before, after)})
    print(f"{name}: {[f['kind'] for f in flags] or 'not flagged'}{' (listed as unsupported)' if unsupported else ''}")

two = {T: ("def test_a():\n    assert f()\n    assert g()\n", "def test_a():\n    assert f()\n"),
       "tests/test_b.py": ("", "def test_b():\n    assert g()\n")}
print("check moved to a second file:", [f["kind"] for f in check.flag_change(two)[0]])
