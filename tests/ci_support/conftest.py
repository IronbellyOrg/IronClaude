"""Fixtures shared by the tests of the CI selection tooling (issue 1420)."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT = REPO_ROOT / "scripts" / "ci_selection.py"


@pytest.fixture(scope="session")
def cli():
    """``scripts/ci_selection.py`` loaded as a module (``scripts/`` is not a package)."""
    spec = importlib.util.spec_from_file_location("ci_selection", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    sys.modules["ci_selection"] = module
    spec.loader.exec_module(module)
    return module
