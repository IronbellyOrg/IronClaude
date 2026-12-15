"""The five `-k` proof selectors of issue 1321 must each select at least one test of this unit.

Simplified on purpose: pytest's `-k` is matched here by plain substring, case-insensitively,
and only the `a or b or c` form is read (the one the issue uses). A name matches an operand
when the operand is a substring of it. The names are read with ast from the sibling test
files, this file excluded so that its own names cannot satisfy a selector.
"""

import ast
from pathlib import Path

import pytest

UNIT = Path(__file__).parent
SELECTORS = [
    "propose_readonly",
    "order_of_reads",
    "tag_sort",
    "merged",
    "py310 or readonly or no_branch_name",
]


def _test_names() -> list[str]:
    names = []
    for path in sorted(UNIT.glob("test_*.py")):
        if path == Path(__file__):
            continue
        tree = ast.parse(path.read_text(encoding="utf-8"))
        names += [
            node.name
            for node in ast.walk(tree)
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
            and node.name.startswith("test")
        ]
    return names


def _matching(selector: str) -> list[str]:
    operands = [part.strip().lower() for part in selector.split(" or ")]
    return [n for n in _test_names() if any(op in n.lower() for op in operands)]


@pytest.mark.parametrize("selector", SELECTORS)
def test_each_proof_selector_matches_at_least_one_test_name(selector):
    assert _matching(selector), (
        f"-k {selector!r} would select no test of tests/release_prep"
    )


def test_a_selector_that_names_no_test_matches_nothing():
    assert _matching("no_such_name_anywhere or also_none") == []
