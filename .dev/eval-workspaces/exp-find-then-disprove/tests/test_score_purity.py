"""The purity rule of the scoring modules, and what the documents and names of their files must hold (issue 1671)."""

import ast

import pytest
from test_arm_a_purity import NAMES, named, read

PURE = ["ftd/catch.py", "ftd/passrule.py", "ftd/robustness.py"]
NEW = [*PURE, *(f"tests/test_{name}.py" for name in ("passrule", "catch", "counts", "verdict", "score_purity"))]
# modules of the package that call no model
ALLOWED = {"grade", "catch", "passrule"}
FILE_CALLS = {"open", "read_records", "read_records_raw", "write_records"}


def impure(source):
    """What breaks the rule: any import but the allowed modules of the package, and any use of a file function."""
    found = []
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Import):
            found += [alias.name for alias in node.names]
        elif isinstance(node, ast.ImportFrom):
            if not node.level:
                found.append(node.module)
            found += [alias.name for alias in node.names if node.level and (node.module or alias.name) not in ALLOWED]
        elif isinstance(node, (ast.Name, ast.Attribute)):
            name = node.id if isinstance(node, ast.Name) else node.attr
            if name in FILE_CALLS:
                found.append(name)
    return found


@pytest.mark.parametrize("path", PURE)
def test_a_scoring_module_imports_only_allowed_modules_and_touches_no_file(path):
    assert impure(read(path)) == []
    assert impure(read(path) + "\nimport os\n") == ["os"]
    assert impure(read(path) + "\nfrom . import formats\nformats.read_records('x', 'y')\n") == ["formats", "read_records"]


def test_no_new_file_names_a_model_family():
    changed = [*NEW, "README.md", "LEFT-OUT-RULES.md"]
    assert len(changed) == 10
    assert {path: named(read(path)) for path in changed} == dict.fromkeys(changed, [])
    assert named(read("ftd/catch.py") + f"\n# {NAMES[1]}\n") == [NAMES[1]]


def test_the_readme_names_every_new_file_and_the_rules_hold_the_ten_decisions():
    assert [path for path in NEW if f"`{path}`" not in read("README.md")] == []
    # without the heading there is nothing after it, so an earlier section's D-lines cannot stand in
    rules = read("LEFT-OUT-RULES.md").partition("## The pass rule and the catch test")[2]
    assert [n for n in range(1, 11) if f"\n- D{n}: " not in rules] == []
