"""Every preflight test runs with no gateway settings and no way off this machine."""

from __future__ import annotations

import ipaddress
import socket

import pytest

SETTINGS = ("JEV_API_URL", "JEV_API_KEY", "TYPESAFE_API_KEY")


def _leaves_the_machine(address: object) -> bool:
    if not isinstance(address, tuple):  # a local (Unix) socket path
        return False
    host = str(address[0])
    if host == "localhost":
        return False
    try:
        return not ipaddress.ip_address(host.split("%")[0]).is_loopback
    except ValueError:
        return True


@pytest.fixture(autouse=True)
def offline(monkeypatch: pytest.MonkeyPatch) -> None:
    for name in SETTINGS:
        monkeypatch.delenv(name, raising=False)

    def guard(real):
        def connect(sock, address):
            if _leaves_the_machine(address):
                raise AssertionError("a preflight test tried to leave this machine")
            return real(sock, address)

        return connect

    monkeypatch.setattr(socket.socket, "connect", guard(socket.socket.connect))
    monkeypatch.setattr(socket.socket, "connect_ex", guard(socket.socket.connect_ex))
