"""Autouse guard for every test of this folder (see ``guard.py``)."""

import os
from pathlib import Path

import pytest

from .guard import (  # noqa: F401  (scrub_env is re-exported for test_guard.py)
    apply_guard,
    block_network,
    scrub_env,
)


@pytest.fixture(autouse=True)
def _iteration_clickup_guard(request, monkeypatch):
    module_name = Path(str(request.node.fspath)).name
    apply_guard(monkeypatch, os.environ, module_name)
    block_network(monkeypatch, module_name)
    yield
