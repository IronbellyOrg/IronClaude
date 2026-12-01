"""Stub: the module moved to ``superclaude.cli.estimate.survey``.

``tools.survey`` is the same module object, so ``from tools import survey`` keeps
working for the tools and tests that stay in this folder. Run as a script
(``uv run python .dev/estimation/tools/survey.py``) it still runs the survey.
"""
import importlib
import runpy
import sys

if __name__ == "__main__":
    runpy.run_module("superclaude.cli.estimate.survey", run_name="__main__")
else:
    sys.modules[__name__] = importlib.import_module("superclaude.cli.estimate.survey")
