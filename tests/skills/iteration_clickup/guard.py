"""Environment and network guard for the iteration ClickUp tests.

Not a test module. ``conftest.py`` re-exports ``scrub_env`` and calls ``apply_guard``
from an autouse fixture, so an exported real token, or a live-read opt-in, never reaches a
test, and no test can open a real network connection (a test that sets a made-up sentinel
token and forgets the fake transport fails here instead of calling ClickUp).
"""

import socket

GUARDED = ("CLICKUP_API_TOKEN", "ITERCLICK_LIVE_READ", "ITERCLICK_LIVE_CONFIG")
LIVE_MODULE = "test_live_smoke.py"  # the one opt-in module the guard leaves alone


def scrub_env(environ, module_name):
    """Remove the guarded variables from ``environ``; return the names removed.

    A plain function on a mapping: it never touches ``os.environ`` by itself. The module
    named ``test_live_smoke.py`` is left alone (nothing removed, ``[]`` returned).
    """
    if module_name == LIVE_MODULE:
        return []
    removed = [name for name in GUARDED if name in environ]
    for name in removed:
        del environ[name]
    return removed


def apply_guard(monkeypatch, environ, module_name):
    """Clear the guarded variables of ``environ`` for one test, restored when it ends.

    The names to clear come from ``scrub_env`` run on a copy; the removal itself is
    ``monkeypatch.delenv``, which undoes it, so the opt-in live smoke test still sees
    its variables when a whole folder runs in file order.
    """
    names = scrub_env(dict(environ), module_name)
    for name in names:
        monkeypatch.delenv(name, raising=False)
    return names


def _refuse(self, *args, **kwargs):
    raise RuntimeError(
        "blocked by the test guard: a test tried to open a real network connection"
    )


def block_network(monkeypatch, module_name):
    """Refuse every internet-family socket connect for one test (not for the live module)."""
    if module_name == LIVE_MODULE:
        return False
    real_connect = socket.socket.connect
    real_connect_ex = socket.socket.connect_ex

    def connect(self, address):
        if self.family in (socket.AF_INET, socket.AF_INET6):
            _refuse(self)
        return real_connect(self, address)

    def connect_ex(self, address):
        if self.family in (socket.AF_INET, socket.AF_INET6):
            _refuse(self)
        return real_connect_ex(self, address)

    monkeypatch.setattr(socket.socket, "connect", connect)
    monkeypatch.setattr(socket.socket, "connect_ex", connect_ex)
    return True
