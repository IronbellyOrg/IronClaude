"""Issue 753, plan Task 14 (T-ONE): approver membership has one code path.

Outside ``predicates.py`` no module of ``issue_watch`` or ``issue_pipeline`` may test
``x in approvers`` or subtract ``config.approval_excluded_ids`` from a set: those are the
two private membership tests the snapshot replaced. The scan is a heuristic guard; it is
proven to fail on synthetic sources so it cannot pass vacuously.
"""

from __future__ import annotations

import ast
from pathlib import Path

import pytest

SRC = Path(__file__).resolve().parents[2] / "src/superclaude/cli"
PACKAGES = ("issue_watch", "issue_pipeline")
ALLOWED = {SRC / "issue_watch" / "predicates.py"}


def _name(node: ast.expr) -> str | None:
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        return node.attr
    return None


def violations(source: str) -> list[tuple[int, str]]:
    """Line and kind of every private membership test in ``source``."""
    found: list[tuple[int, str]] = []
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Compare):
            for op, right in zip(node.ops, node.comparators):
                if isinstance(op, (ast.In, ast.NotIn)) and _name(right) == "approvers":
                    found.append((node.lineno, "in approvers"))
        elif (
            isinstance(node, (ast.BinOp, ast.AugAssign))
            and isinstance(node.op, ast.Sub)
            and _name(node.right if isinstance(node, ast.BinOp) else node.value)
            == "approval_excluded_ids"
        ):
            found.append((node.lineno, "- approval_excluded_ids"))
    return found


def modules() -> list[Path]:
    files = [p for pkg in PACKAGES for p in sorted((SRC / pkg).rglob("*.py"))]
    return [p for p in files if p not in ALLOWED]


def test_the_scan_sees_the_packages() -> None:
    names = {p.name for p in modules()}
    assert {"cycle.py", "github.py", "claim_status.py", "stage_predicates.py"} <= names


def test_no_module_outside_predicates_tests_membership_itself() -> None:
    bad = [
        f"{p.relative_to(SRC.parent.parent.parent)}:{line} {kind}"
        for p in modules()
        for line, kind in violations(p.read_text("utf-8"))
    ]
    assert bad == []


@pytest.mark.parametrize(
    ("source", "kind"),
    [
        ("if actor in approvers:\n    pass\n", "in approvers"),
        ("if actor not in self.approvers:\n    pass\n", "in approvers"),
        ("ids = file_ids - config.approval_excluded_ids\n", "- approval_excluded_ids"),
        ("ids -= config.approval_excluded_ids\n", "- approval_excluded_ids"),
    ],
)
def test_the_scan_fails_on_a_private_membership_test(source: str, kind: str) -> None:
    assert [k for _, k in violations(source)] == [kind]


def test_the_scan_ignores_unrelated_code() -> None:
    source = "for a in approvers:\n    pass\nx = a - b\ny = 1 in other\n"
    assert violations(source) == []
