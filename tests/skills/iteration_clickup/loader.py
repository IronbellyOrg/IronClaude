"""Import the skill's scripts for the tests, from the file's own location.

Not a test module. It puts the skill's ``scripts/`` folder first on ``sys.path`` (found
from this file, never from the working directory) and returns the modules, so no test
patches ``urllib`` and none depends on where pytest was started.
"""

import importlib
import sys
from contextlib import contextmanager
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
SKILL = REPO / "src/superclaude/skills/sc-iteration-clickup-protocol"
SCRIPTS = SKILL / "scripts"
DATA = SKILL / "data"
FIXTURES = Path(__file__).resolve().parent / "fixtures"
RECORDED = FIXTURES / "recorded"


def _is_lib(name):
    return name == "lib" or name.startswith("lib.")


# This skill's own ``lib`` modules, kept so every load returns the same objects (a test
# that patches ``lib.clickup_api`` must patch the module the driver really uses).
_OWN = {}


@contextmanager
def isolated():
    """Run an import with this skill's ``scripts/`` first on ``sys.path`` and no foreign ``lib``.

    The planning skill has a package named ``lib`` too. On entry every ``lib`` entry of
    ``sys.modules`` and the whole of ``sys.path`` are saved and the ``lib`` entries
    removed; this skill's own ``lib`` modules are put back; on exit they are taken out
    again and the saved entries and path are restored, so the planning tests see the same
    ``lib`` objects before and after.
    """
    saved_path = list(sys.path)
    saved_modules = {n: m for n, m in sys.modules.items() if _is_lib(n)}
    for name in saved_modules:
        del sys.modules[name]
    sys.modules.update(_OWN)
    sys.path[:] = [str(SCRIPTS)] + [p for p in saved_path if p != str(SCRIPTS)]
    importlib.invalidate_caches()
    try:
        yield
    finally:
        for name in [n for n in sys.modules if _is_lib(n)]:
            _OWN[name] = sys.modules.pop(name)
        sys.modules.update(saved_modules)
        sys.path[:] = saved_path
        importlib.invalidate_caches()


def load_lib(name):
    """Return the module ``lib.<name>`` of this skill."""
    with isolated():
        return importlib.import_module(f"lib.{name}")


def load_api():
    """Return the module ``lib.clickup_api``."""
    return load_lib("clickup_api")


def load_iterclick():
    """Return the module ``iterclick`` (the driver)."""
    with isolated():
        return importlib.import_module("iterclick")
