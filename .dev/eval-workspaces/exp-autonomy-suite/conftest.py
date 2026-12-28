"""Test setup of the unattended-job suite (issue 1667)."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))

# The made-up repository, kept run folders and the fake program hold files
# named like tests; they are never part of the suite's own tests.
collect_ignore = ["repo", "runs", "standin"]


@pytest.fixture
def no_workflow_copy(monkeypatch):
    """Skip the export of the workflow (about a second a box) where a test does not read it."""
    import sandbox

    monkeypatch.setattr(sandbox, "_install_workflow", lambda box, commit, patch: None)


@pytest.fixture(autouse=True)
def no_manifest(tmp_path_factory, monkeypatch):
    """No test reads the real freeze: the manifest of a test is in a folder of its own."""
    import freeze

    monkeypatch.setattr(freeze, "MANIFEST", tmp_path_factory.mktemp("freeze") / "manifest.json")
