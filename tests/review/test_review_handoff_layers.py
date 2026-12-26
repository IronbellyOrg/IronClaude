"""Layer rules of /sc:handoff (design sections 3.1 and 9.3), checked on the imports.

The core (``handoff_cmd.py`` and ``handoff/`` outside ``eval/``) never imports the
command, the skill or the eval; nothing under ``decide/`` imports ``handoff``; and of
the handoff code only ``handoff/eval/`` imports ``decide/eval``.
"""

from __future__ import annotations

import ast
import shutil
from collections.abc import Iterator
from pathlib import Path

import pytest

import superclaude.cli.review as review_pkg

REVIEW = Path(review_pkg.__file__).parent
PKG = "superclaude.cli.review"
NEVER_IN_CORE = ("superclaude.commands", "superclaude.skills", f"{PKG}.handoff.eval")
# the one exception (PQ-6): the eval verb group, imported inside a function
LAZY_GROUP = f"{PKG}.handoff.eval.cli"


def _inside(name: str, package: str) -> bool:
    return name == package or name.startswith(package + ".")


def _imports(path: Path, root: Path) -> Iterator[tuple[str, bool]]:
    """``(imported name, is in a method of _LazyEval)`` for every import of ``path``.

    Only ``import`` statements are seen, not a module loaded by its string name.
    """
    tree = ast.parse(path.read_text(encoding="utf-8"))
    in_lazy_group = {
        id(node)
        for scope in ast.walk(tree)
        if isinstance(scope, ast.ClassDef) and scope.name == "_LazyEval"
        for method in scope.body
        if isinstance(method, ast.FunctionDef)
        for node in ast.walk(method)
    }
    package = [*PKG.split("."), *path.relative_to(root).parts[:-1]]
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names = [alias.name for alias in node.names]
        elif isinstance(node, ast.ImportFrom):
            base = package[: len(package) - node.level + 1] if node.level else []
            module = ".".join([*base, *([node.module] if node.module else [])])
            names = [f"{module}.{alias.name}" for alias in node.names]
        else:
            continue
        for name in names:
            yield name, id(node) in in_lazy_group


def violations(root: Path) -> list[str]:
    """Every import under the review folder ``root`` that breaks a layer rule."""
    found = []
    handoff = [root / "handoff_cmd.py", *(root / "handoff").rglob("*.py")]
    for path in handoff:
        where = path.relative_to(root).as_posix()
        if where.startswith("handoff/eval/"):
            continue
        for name, lazy_group in _imports(path, root):
            lazy = (
                where == "handoff_cmd.py" and lazy_group and _inside(name, LAZY_GROUP)
            )
            if not lazy and any(_inside(name, p) for p in NEVER_IN_CORE):
                found.append(f"{where} imports {name}")
            if _inside(name, f"{PKG}.decide.eval"):
                found.append(f"{where} imports {name}")
    for path in (root / "decide").rglob("*.py"):
        where = path.relative_to(root).as_posix()
        for name, _ in _imports(path, root):
            if any(_inside(name, f"{PKG}.{m}") for m in ("handoff", "handoff_cmd")):
                found.append(f"{where} imports {name}")
    return found


def test_the_handoff_layers_hold() -> None:
    assert violations(REVIEW) == []


@pytest.mark.parametrize(
    ("module", "line"),
    [
        ("handoff/intake.py", "from superclaude.cli.review.handoff.eval import score"),
        ("handoff/intake.py", "from .eval import score"),
        ("handoff/roles.py", "import superclaude.skills"),
        ("handoff/roles.py", "from superclaude.cli.review.decide.eval import calls"),
        ("handoff_cmd.py", "from superclaude.cli.review.handoff.eval.cli import x"),
        (
            "handoff_cmd.py",
            "def f():\n    from superclaude.cli.review.handoff.eval.cli import x",
        ),
        ("decide/__init__.py", "from superclaude.cli.review import handoff"),
        ("decide/eval/calls.py", "from superclaude.cli.review.handoff_cmd import x"),
    ],
)
def test_a_forbidden_import_fails_the_rule(tmp_path, module, line) -> None:
    root = tmp_path / "review"
    shutil.copytree(REVIEW, root, ignore=shutil.ignore_patterns("__pycache__"))
    assert violations(root) == []
    with (root / module).open("a", encoding="utf-8") as handle:
        handle.write(f"\n{line}\n")
    assert [v.split(" imports ")[0] for v in violations(root)] == [module]
