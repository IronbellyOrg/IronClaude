"""Stub: the module moved to ``superclaude.cli.estimate.visibility``.

``tools.visibility`` is the same module object, so ``from tools import visibility``
keeps working for the tools and tests that stay in this folder.
"""
import importlib
import sys

sys.modules[__name__] = importlib.import_module("superclaude.cli.estimate.visibility")
