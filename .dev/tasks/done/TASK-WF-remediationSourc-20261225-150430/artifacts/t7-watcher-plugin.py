"""Pytest plugin: after every test, record when the state the model shim reads changes.

Writes one line to the file named by DETECT1853_OUT each time the module named
"models" in sys.modules, or what its load() returns, differs from the last look.
"""

import os
import sys

_last = [None]


def _state():
    mod = sys.modules.get("models")
    if mod is None:
        return ("absent",)
    try:
        source = mod.load()[1]
    except Exception as exc:  # the look must never fail a test run
        source = f"load-error:{type(exc).__name__}"
    return (
        id(mod),
        str(getattr(mod, "__file__", "?")),
        str(getattr(mod, "BUNDLED", "?")),
        str(getattr(mod, "SUPPORTED_SCHEMA", "?")),
        str(getattr(mod, "_MAX_BYTES", "?")),
        source,
        os.environ.get("XDG_CACHE_HOME", ""),
        os.environ.get("CCSESSION_DIR", ""),
        os.environ.get("HOME", ""),
    )


def pytest_runtest_logfinish(nodeid, location):
    state = _state()
    if state != _last[0]:
        _last[0] = state
        with open(os.environ["DETECT1853_OUT"], "a", encoding="utf-8") as handle:
            handle.write(f"{nodeid}\t{state!r}\n")
