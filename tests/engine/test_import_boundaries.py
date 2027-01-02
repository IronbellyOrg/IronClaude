"""Import boundaries of the engine and the ask package (issue 1210, section 3.3 of the design).

Tasks 9 and 10 extend these tests (``sweep/module.py`` may not touch ``record_scan``; the ask
package gains ``asks/module.py``).
"""

from __future__ import annotations

import ast
from pathlib import Path

import pytest

SRC = Path(__file__).resolve().parents[2] / "src" / "superclaude" / "cli"
ENGINE = sorted((SRC / "engine").glob("*.py"))
ASKS = sorted((SRC / "asks").glob("*.py"))

FORBIDDEN_FOR_ENGINE = (
    "superclaude.cli.sweep",
    "superclaude.cli.asks",
    "superclaude.cli.observe",
    "superclaude.cli.issue_watch",
)

# What the ask package may import from outside itself (cfb2db633 plus the engine and the sweep
# contract). A new entry needs a decision; follow-up FU-5 narrows the list.
ASKS_MAY_IMPORT = {
    # asks/module.py, inside ``process`` (issue 1399): the engine module finds the coordinator Run with the
    # watcher's lookup; imported there because ``coord_watch.target`` imports ``asks.relay``
    "superclaude.cli.coord_watch.target",
    # asks/decide_worker.py (issue 1685): the worker list and tab records that prove who asked
    "superclaude.cli.coord_standing.evidence",
    "superclaude.cli.coord_standing.owned",
    "superclaude.cli.coord_standing.store",
    "superclaude.cli.engine.allowlist",  # asks/module.py policies (Task 15)
    "superclaude.cli.engine.clock",
    "superclaude.cli.engine.contract",  # asks/module.py (Task 10)
    "superclaude.cli.engine.digest",  # asks/relay.py project folder key (issue 1773)
    "superclaude.cli.engine.orca",
    "superclaude.cli.engine.state",
    "superclaude.cli.issue_watch.launch",
    "superclaude.cli.sweep.ask_format",  # asks/commands.py `check` subcommand (issue 1298); the pure ask definition
    "superclaude.cli.sweep.asks",  # asks/decision_match.py: the detector's machine prefixes and nudges (issue 989)
    "superclaude.cli.sweep.contract",
    "superclaude.cli.sweep.ledger",
    "superclaude.cli.sweep.probes",
    "superclaude.cli.sweep.report",  # asks/decision_ingest.py: ``sanitize``, so a transcript ask hashes like the sweep's row (issue 989)
    "superclaude.cli.sweep.scope",  # asks/relay.py own_project_keys: the sweep's worktree folder (issue 1399)
}


SRC_ROOT = SRC.parents[1]  # the folder that holds the ``superclaude`` package


def is_project_module(dotted: str) -> bool:
    """True when ``dotted`` names a module file or a package of this project."""
    base = SRC_ROOT.joinpath(*dotted.split("."))
    return base.with_suffix(".py").is_file() or (base / "__init__.py").is_file()


def package_of(path: Path) -> str:
    return ".".join(path.relative_to(SRC_ROOT).with_suffix("").parts[:-1])


def imported_modules(
    tree: ast.AST, *, top_level_only: bool, package: str = "superclaude.cli.engine"
) -> set[str]:
    """Dotted module names imported by ``tree``, relative imports resolved against ``package``.

    ``from pkg import name`` counts as ``pkg.name`` when that is a module or package of this
    project (``from superclaude.cli import sweep``, ``from . import store``), else as ``pkg``.
    """
    nodes = tree.body if top_level_only else list(ast.walk(tree))  # type: ignore[attr-defined]
    found: set[str] = set()
    for node in nodes:
        if isinstance(node, ast.Import):
            found.update(a.name for a in node.names)
        elif isinstance(node, ast.ImportFrom):
            if node.level:
                parts = package.split(".")
                base = ".".join(parts[: len(parts) - (node.level - 1)])
                module = f"{base}.{node.module}" if node.module else base
            else:
                module = node.module or ""
            if not module:
                continue
            for alias in node.names:
                sub = f"{module}.{alias.name}"
                found.add(sub if is_project_module(sub) else module)
    return found


def parse(path: Path) -> ast.AST:
    return ast.parse(path.read_text(encoding="utf-8"))


def names_in(path: Path, *, top_level_only: bool) -> set[str]:
    return imported_modules(
        parse(path), top_level_only=top_level_only, package=package_of(path)
    )


def test_the_checker_sees_every_import_form():
    tree = ast.parse(
        "import superclaude.cli.sweep.ledger\n"
        "from superclaude.cli.sweep import probes\n"
        "from superclaude.cli.sweep.report import render\n"
        "from superclaude.cli import sweep\n"
        "from ..sweep import contract\n"
        "from ..asks import relay\n"
        "from . import state\n"
        "from .clock import parse_time\n"
        "def f():\n    import superclaude.cli.asks\n"
    )
    assert imported_modules(tree, top_level_only=True) == {
        "superclaude.cli.sweep.ledger",
        "superclaude.cli.sweep.probes",
        "superclaude.cli.sweep.report",
        "superclaude.cli.sweep",
        "superclaude.cli.sweep.contract",
        "superclaude.cli.asks.relay",
        "superclaude.cli.engine.state",
        "superclaude.cli.engine.clock",
    }
    assert "superclaude.cli.asks" in imported_modules(tree, top_level_only=False)


def test_a_relative_import_of_a_module_package_is_caught():
    tree = ast.parse("from ..sweep import contract\nfrom superclaude.cli import asks\n")
    names = imported_modules(tree, top_level_only=True)
    hits = [n for n in names for f in FORBIDDEN_FOR_ENGINE if n.startswith(f)]
    assert sorted(hits) == ["superclaude.cli.asks", "superclaude.cli.sweep.contract"]


@pytest.mark.parametrize("path", ENGINE, ids=lambda p: p.name)
def test_no_engine_module_imports_a_module_package_at_module_level(path):
    names = names_in(path, top_level_only=True)
    hits = sorted(
        n
        for n in names
        for f in FORBIDDEN_FOR_ENGINE
        if n == f or n.startswith(f + ".")
    )
    assert hits == [], hits


def test_the_registry_imports_specs_only_inside_a_function():
    tree = parse(SRC / "engine" / "registry.py")
    assert "importlib" not in names_in(
        SRC / "engine" / "registry.py", top_level_only=True
    )
    functions = [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)]
    inside = [
        n
        for fn in functions
        for n in ast.walk(fn)
        if isinstance(n, ast.Import) and any(a.name == "importlib" for a in n.names)
    ]
    assert len(inside) == 1


def test_neither_the_engine_nor_the_sweep_module_imports_or_calls_record_scan():
    # the Run-ledger ``last_scan_at`` stays written only by ``asks relay``
    for path in (*ENGINE, SRC / "sweep" / "module.py"):
        assert uses_name(parse(path), "record_scan") == [], path.name


def uses_name(tree: ast.AST, wanted: str) -> list[int]:
    """Lines where ``wanted`` is imported, named or accessed as an attribute (not prose)."""
    lines = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Name) and node.id == wanted:
            lines.append(node.lineno)
        elif isinstance(node, ast.Attribute) and node.attr == wanted:
            lines.append(node.lineno)
        elif isinstance(node, (ast.Import, ast.ImportFrom)) and any(
            a.name.split(".")[-1] == wanted for a in node.names
        ):
            lines.append(node.lineno)
    return lines


def test_the_record_scan_check_sees_a_call_an_attribute_and_an_import():
    for source in (
        "record_scan(p, n)\n",
        "run_ledger.record_scan(p, n)\n",
        "from x import record_scan\n",
    ):
        assert uses_name(ast.parse(source), "record_scan") == [1], source
    assert uses_name(ast.parse('"""record_scan in prose"""\n'), "record_scan") == []


def test_the_ask_package_imports_from_outside_itself_only_what_is_listed():
    outside: set[str] = set()
    for path in ASKS:
        for name in names_in(path, top_level_only=False):
            if name.startswith("superclaude.") and not name.startswith(
                "superclaude.cli.asks"
            ):
                outside.add(name)
    assert outside <= ASKS_MAY_IMPORT, sorted(outside - ASKS_MAY_IMPORT)
    # a listed import that nothing uses any more is a stale entry: shrink the list
    assert ASKS_MAY_IMPORT <= outside, sorted(ASKS_MAY_IMPORT - outside)


def test_the_list_check_fails_on_a_new_import():
    # ``sweep.report`` is listed since issue 989 (``sanitize``); ``sweep.classify`` is not
    tree = ast.parse("from superclaude.cli.sweep.classify import classify\n")
    names = imported_modules(tree, top_level_only=False)
    assert not names <= ASKS_MAY_IMPORT


def test_the_sweep_module_takes_only_the_contract_and_policy_types_from_the_engine():
    names = names_in(SRC / "sweep" / "module.py", top_level_only=True)
    engine = sorted(n for n in names if n.startswith("superclaude.cli.engine"))
    assert engine == [
        "superclaude.cli.engine.allowlist",  # Policy, for RUN_LEDGER_ORCA (Task 15)
        "superclaude.cli.engine.contract",
    ]


@pytest.mark.parametrize("package", ["sweep", "coord_watch"])
def test_the_sweep_and_the_watcher_never_import_the_sender(package):
    hits = [
        (path.name, name)
        for path in sorted((SRC / package).glob("*.py"))
        for name in names_in(path, top_level_only=False)
        if name.startswith("superclaude.cli.unstick")
    ]
    assert hits == []
