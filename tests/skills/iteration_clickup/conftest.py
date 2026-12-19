"""Autouse guard for every test of this folder: an exported real ClickUp token never reaches a test, and no test can
open a real network connection (a test that sets a made-up token and forgets the fake transport fails here instead of
calling ClickUp)."""

import socket

import pytest


@pytest.fixture(autouse=True)
def _iteration_clickup_guard(monkeypatch):
    monkeypatch.delenv("CLICKUP_API_TOKEN", raising=False)
    real_connect, real_connect_ex = socket.socket.connect, socket.socket.connect_ex

    def refuse(self, address, real):
        if self.family in (socket.AF_INET, socket.AF_INET6):
            raise RuntimeError(
                "blocked by the test guard: a test tried to open a real network connection"
            )
        return real(self, address)

    monkeypatch.setattr(
        socket.socket,
        "connect",
        lambda self, address: refuse(self, address, real_connect),
    )
    monkeypatch.setattr(
        socket.socket,
        "connect_ex",
        lambda self, address: refuse(self, address, real_connect_ex),
    )
    yield
