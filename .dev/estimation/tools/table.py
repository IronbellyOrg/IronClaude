"""Stub: the module moved to ``superclaude.cli.estimate.table``.

``tools.table`` is the same module object, so ``from tools import table`` keeps
working for the tools and tests that stay in this folder. Run as a script
(``uv run python .dev/estimation/tools/table.py``) it still runs the module's main.
"""
import importlib
import runpy
import sys

if __name__ == "__main__":
    runpy.run_module("superclaude.cli.estimate.table", run_name="__main__")
else:
    sys.modules[__name__] = importlib.import_module("superclaude.cli.estimate.table")
