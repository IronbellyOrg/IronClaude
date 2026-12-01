"""Stub: the module moved to ``superclaude.cli.estimate.adapters``.

``tools.adapters`` is the same module object, so ``from tools import adapters``
keeps working for the tools and tests that stay in this folder.
"""
import importlib
import sys

sys.modules[__name__] = importlib.import_module("superclaude.cli.estimate.adapters")
