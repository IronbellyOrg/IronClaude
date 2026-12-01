"""Stub: the module moved to ``superclaude.cli.estimate.active_time``.

``tools.active_time`` is the same module object, so ``from tools import active_time``
keeps working for the tools and tests that stay in this folder.
"""
import importlib
import sys

sys.modules[__name__] = importlib.import_module("superclaude.cli.estimate.active_time")
