"""The purity rule of the arm B modules, and the model-name rule over the files of issue 1671, part 03."""

import ast

import pytest
from test_arm_a_purity import NAMES, named, read

PURE = ["ftd/find_prompt.py", "ftd/protect.py", "ftd/hunks.py", "ftd/disprove.py", "ftd/reply.py"]
ADDED = [*PURE[:-1], "prompts/find.txt", "prompts/disprove.txt", "wordlist.txt"]
ADDED += [
    f"tests/test_{name}.py"
    for name in ("find_prompt", "reply_find", "protect", "disprove_prompt", "disprove", "arm_b_purity")
]
CHANGED = [*ADDED, "ftd/reply.py", "ftd/grade.py", "LEFT-OUT-RULES.md", "README.md"]
# the modules of the package an arm B module may import
FTD = {"formats", "reply", "grade", "numbered_diff", "difflines", "arm_a_prompt", "hunks", "protect"}
SCAN = ("superclaude.cli.review.safety_route", "scan_text")
FILE_CALLS = {"read_records", "read_records_raw", "write_records"}


def impure(path, source):
    """What breaks the purity rule in a module's source."""
    found = []
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Import):
            found += [alias.name for alias in node.names if alias.name not in ("re", "typing")]
        elif isinstance(node, ast.ImportFrom):
            names = [alias.name for alias in node.names]
            if node.level:
                found += [name for name in ([node.module] if node.module else names) if name not in FTD]
                found += [name for name in names if name in FILE_CALLS]
            elif node.module != "typing" and not (
                path == "ftd/protect.py" and node.module == SCAN[0] and names == [SCAN[1]]
            ):
                found.append(node.module)
        elif isinstance(node, ast.Call) and "open" in (getattr(node.func, "id", None), getattr(node.func, "attr", None)):
            found.append("open()")
        elif (name := getattr(node, "id", getattr(node, "attr", None))) in FILE_CALLS:
            found.append(name)
    return found


@pytest.mark.parametrize("path", PURE)
def test_an_arm_b_module_is_pure(path):
    assert impure(path, read(path)) == []
    assert impure(path, read(path) + "\nimport os\n") == ["os"]
    assert impure(path, read(path) + "\nformats.read_records('x')\nopen('x')\n") == ["open()", "read_records"]


def test_only_protect_takes_the_safety_scan():
    line = f"\nfrom {SCAN[0]} import {SCAN[1]}\n"
    assert impure("ftd/hunks.py", line) == [SCAN[0]]
    assert impure("ftd/protect.py", line) == []


def test_no_file_of_this_part_names_a_model_family():
    assert {path: named(read(path)) for path in CHANGED} == dict.fromkeys(CHANGED, [])
    assert named(read("ftd/disprove.py") + f"\n# {NAMES[1]}\n") == [NAMES[1]]


def test_the_readme_names_each_new_file():
    readme = read("README.md")
    assert [path for path in ADDED if path not in readme] == []
