"""The purity rule of the arm A modules, and the rule that no changed file names a model family (issue 1671, part 02)."""

import ast
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
PURE = ["ftd/numbered_diff.py", "ftd/arm_a_prompt.py", "ftd/reply.py", "ftd/grade.py"]
CHANGED = [*PURE, "ftd/difflines.py", "prompts/arm_a.txt", "LEFT-OUT-RULES.md", "README.md"]
CHANGED += [f"tests/test_{name}.py" for name in ("numbered_diff", "arm_a_prompt", "reply", "grade", "arm_a_purity")]
# Each name is built from two pieces, so that this file does not hold a name it searches for.
PIECES = (("op", "us"), ("son", "net"), ("hai", "ku"), ("gl", "m"), ("fla", "sh"), ("emb", "er"), ("lu", "na"))
NAMES = [first + second for first, second in PIECES]
ALLOWED = ("re", "typing", "ftd")


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def impure(source):
    """What breaks the purity rule in a module's source: an import outside `re`, `typing` and `ftd`, a call of `open`."""
    found = []
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Import):
            found += [alias.name for alias in node.names if alias.name.split(".")[0] not in ALLOWED]
        elif isinstance(node, ast.ImportFrom) and not node.level and node.module.split(".")[0] not in ALLOWED:
            found.append(node.module)  # `from . import x` (a level above 0) stays inside the package
        elif isinstance(node, ast.Call) and "open" in (getattr(node.func, "id", None), getattr(node.func, "attr", None)):
            found.append("open()")
    return found


def named(text):
    """The model-family names that stand in a text as a whole word, in either case."""
    return sorted({word.lower() for word in re.findall(rf"\b(?:{'|'.join(NAMES)})\b", text, re.I)})


@pytest.mark.parametrize("path", PURE)
def test_an_arm_a_module_imports_only_re_typing_and_its_package_and_opens_no_file(path):
    assert impure(read(path)) == []
    assert impure(read(path) + "\nimport os\n") == ["os"]
    assert impure(read(path) + "\nfrom pathlib import Path\nopen('x')\nPath('x').open()\n") == ["pathlib", "open()", "open()"]


def test_no_file_of_this_part_names_a_model_family():
    assert len(CHANGED) == 13 and len(NAMES) >= 6
    assert {path: named(read(path)) for path in CHANGED} == dict.fromkeys(CHANGED, [])
    assert named(read("ftd/grade.py") + f"\n# {NAMES[1].upper()}\n") == [NAMES[1]]
    assert named(read("ftd/grade.py") + f"\n# a m{NAMES[5]} of the panel, a {NAMES[4]}light\n") == []
