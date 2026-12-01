"""Stub: the module moved to ``superclaude.cli.estimate.acquire``.

``tools.acquire`` is the same module object, so ``from tools import acquire`` keeps
working for the tools and tests that stay in this folder. Run as a script
(``uv run python .dev/estimation/tools/acquire.py``) it still runs the acquisition.
"""
import importlib
import runpy
import sys

if __name__ == "__main__":
    runpy.run_module("superclaude.cli.estimate.acquire", run_name="__main__")
else:
    sys.modules[__name__] = importlib.import_module("superclaude.cli.estimate.acquire")
