"""Stub: the module moved to ``superclaude.cli.estimate.records``.

``tools.records`` is the same module object, so ``from tools import records``
keeps working for the tools and tests that stay in this folder.
"""
import importlib
import sys

sys.modules[__name__] = importlib.import_module("superclaude.cli.estimate.records")
