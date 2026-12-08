"""Stub: the module moved to ``superclaude.cli.estimate.classify_paths``.

``tools.classify_paths`` is the same module object, so ``from tools import
classify_paths`` keeps working for the tools and tests that stay in this folder.
"""
import importlib
import sys

sys.modules[__name__] = importlib.import_module("superclaude.cli.estimate.classify_paths")
