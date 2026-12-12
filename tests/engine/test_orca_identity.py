"""The Orca runner lives in ``engine.orca``; the old import path gives the same objects (issue 1210)."""

from __future__ import annotations

from superclaude.cli.engine import orca
from superclaude.cli.sweep import ledger


def test_the_old_import_paths_are_the_same_objects():
    assert ledger.orca_runner is orca.orca_runner
    assert ledger.orca_binary_path is orca.orca_binary_path
    assert ledger.ORCA_TIMEOUT_SECONDS is orca.ORCA_TIMEOUT_SECONDS


def test_the_timeout_is_30_seconds():
    assert orca.ORCA_TIMEOUT_SECONDS == 30
