"""Import the skill's scripts for the tests, from the file's own location.

Not a test module. It puts the skill's ``scripts/`` folder first on ``sys.path`` (found
from this file, never from the working directory) and returns the modules, so no test
patches ``urllib`` and none depends on where pytest was started.
"""

import importlib
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
SKILL = REPO / "src/superclaude/skills/sc-iteration-clickup-protocol"
SCRIPTS = SKILL / "scripts"
DATA = SKILL / "data"
FIXTURES = Path(__file__).resolve().parent / "fixtures"
RECORDED = FIXTURES / "recorded"


def _prepare():
    folder = str(SCRIPTS)
    if folder in sys.path:
        sys.path.remove(folder)
    sys.path.insert(0, folder)
    # a different top-level package named "lib" imported earlier by another test must not win
    for name in [n for n in sys.modules if n == "lib" or n.startswith("lib.")]:
        paths = [str(p) for p in getattr(sys.modules[name], "__path__", [])]
        origin = str(getattr(sys.modules[name], "__file__", "") or "")
        if not any(p.startswith(folder) for p in paths) and not origin.startswith(
            folder
        ):
            del sys.modules[name]
    importlib.invalidate_caches()


def load_api():
    """Return the module ``lib.clickup_api``."""
    _prepare()
    return importlib.import_module("lib.clickup_api")


def load_iterclick():
    """Return the module ``iterclick`` (the driver)."""
    _prepare()
    return importlib.import_module("iterclick")
