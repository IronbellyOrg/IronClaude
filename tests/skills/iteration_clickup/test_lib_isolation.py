"""This skill's ``lib`` package and the planning skill's ``lib`` package must not shadow each other.

Both skills name their helper package ``lib``. The planning tests put their ``lib`` into
``sys.modules`` at collection time; this skill's loader must load its own modules without
disturbing that, whichever of the two is imported first. A static test also forbids a
``lib`` import inside a function, because a call-time import would find whichever ``lib``
is in ``sys.modules`` at that moment.
"""

import ast
import importlib
import sys
from pathlib import Path

import pytest

from .loader import REPO, SCRIPTS, SKILL, load_api, load_iterclick, load_lib

PLAN_SKILL = REPO / "src/superclaude/skills/sc-iteration-plan-protocol"
PLAN_SCRIPTS = PLAN_SKILL / "scripts"


def _lib_entries():
    return {n: m for n, m in sys.modules.items() if n == "lib" or n.startswith("lib.")}


def _inside(module, folder):
    return Path(module.__file__).resolve().is_relative_to(folder.resolve())


@pytest.fixture
def clean_lib():
    """Run a test with no ``lib`` in ``sys.modules``; put everything back afterwards."""
    saved_modules = _lib_entries()
    saved_path = list(sys.path)
    for name in saved_modules:
        del sys.modules[name]
    try:
        yield
    finally:
        for name in _lib_entries():
            del sys.modules[name]
        sys.modules.update(saved_modules)
        sys.path[:] = saved_path


def _import_planning_config():
    """What the planning conftest does: its scripts first on the path, then ``from lib import``."""
    sys.path.insert(0, str(PLAN_SCRIPTS))
    importlib.invalidate_caches()
    return importlib.import_module("lib.config")


def test_planning_lib_loaded_first_is_left_alone(clean_lib):
    plan_config = _import_planning_config()
    before = _lib_entries()
    path_before = list(sys.path)

    api = load_api()
    driver = load_iterclick()

    assert _inside(api, SKILL)
    assert _inside(driver, SKILL)
    assert _inside(plan_config, PLAN_SKILL)
    after = _lib_entries()
    assert set(after) == set(before)
    assert all(after[n] is before[n] for n in before)
    assert sys.path == path_before
    assert _inside(after["lib.config"], PLAN_SKILL)


def test_this_skill_loaded_first_then_planning_lib(clean_lib):
    api = load_api()
    assert _lib_entries() == {}  # nothing of this skill's stays in sys.modules

    plan_config = _import_planning_config()
    before = _lib_entries()

    again = load_api()
    assert again is api  # the same module object on every load
    assert _inside(api, SKILL)
    assert _inside(plan_config, PLAN_SKILL)
    after = _lib_entries()
    assert set(after) == set(before)
    assert all(after[n] is before[n] for n in before)


def test_load_lib_returns_the_named_module_of_this_skill(clean_lib):
    api = load_lib("clickup_api")
    assert api.__name__ == "lib.clickup_api"
    assert _inside(api, SKILL)


def test_this_skills_lib_is_a_regular_package():
    assert (SCRIPTS / "lib" / "__init__.py").is_file()


# --- the static rule: no lib import inside a function --------------------------------------


def nested_lib_imports(source):
    """Line numbers of imports of ``lib`` (or relative imports) inside a function or lambda."""
    found = []
    for func in ast.walk(ast.parse(source)):
        if not isinstance(func, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        for node in ast.walk(func):
            if isinstance(node, ast.ImportFrom):
                module = node.module or ""
                if node.level or module == "lib" or module.startswith("lib."):
                    found.append(node.lineno)
            elif isinstance(node, ast.Import):
                if any(
                    a.name == "lib" or a.name.startswith("lib.") for a in node.names
                ):
                    found.append(node.lineno)
    return sorted(set(found))


def test_no_function_level_lib_import_in_the_scripts():
    files = sorted(SCRIPTS.rglob("*.py"))
    assert files, "no script found"
    bad = {
        str(f.relative_to(SCRIPTS)): nested_lib_imports(f.read_text(encoding="utf-8"))
        for f in files
    }
    assert {k: v for k, v in bad.items() if v} == {}


def test_the_static_rule_fails_on_a_function_level_import(tmp_path):
    source = (SCRIPTS / "iterclick.py").read_text(encoding="utf-8")
    copy = tmp_path / "iterclick.py"
    copy.write_text(
        source + "\n\ndef _late():\n    from lib import x\n    return x\n",
        encoding="utf-8",
    )
    assert nested_lib_imports(source) == []
    assert nested_lib_imports(copy.read_text(encoding="utf-8")) != []
    # the plain ``import lib.x`` and a relative import inside a function are caught too
    assert nested_lib_imports("def f():\n    import lib.x\n") == [2]
    assert nested_lib_imports("def f():\n    from . import x\n") == [2]
    assert nested_lib_imports("from lib import x\ndef f():\n    return x\n") == []
