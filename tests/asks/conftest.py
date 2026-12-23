"""Marker and flag for the stand-in result fixtures of the decision ledger tests (issue 989)."""

from __future__ import annotations

import pytest


def pytest_configure(config):
    config.addinivalue_line(
        "markers",
        "stand_in: builds a successful AskUserQuestion or Dispatch result whose real shape is "
        "unverified (requirements open item O-2); stays marked until a live capture exists",
    )


@pytest.fixture(autouse=True)
def _state_home(tmp_path, monkeypatch):
    """Keep the creation markers of Coordinator ledgers (issue 1558) out of the real state home.

    The folder is not created until something writes there, and a test that needs its own state
    home sets ``XDG_STATE_HOME`` again after this fixture.
    """
    monkeypatch.setenv("XDG_STATE_HOME", str(tmp_path / "state-home"))


@pytest.fixture(autouse=True)
def _stand_in_flag(request, monkeypatch):
    """Tell the result builders whether the running test carries ``@pytest.mark.stand_in``."""
    marked = request.node.get_closest_marker("stand_in") is not None
    monkeypatch.setenv("ASKS_TEST_STAND_IN", "1" if marked else "0")
