"""The Orca CLI runner shared by the sweep and the ask net (issue 1210, Stage 1).

Moved here unchanged from ``cli/sweep/ledger.py``.
"""

from __future__ import annotations

import os
import shutil
import subprocess
from collections.abc import Mapping

ORCA_TIMEOUT_SECONDS = 30


def orca_binary_path(env: Mapping[str, str] | None = None) -> str | None:
    """Absolute path of the Orca CLI, resolved the way the sweep does, or None.

    ``ORCA_CLI_COMMAND`` when set (that one only), else ``orca-ide`` (the sweep's default,
    ``probes.orca_binary``), else ``orca``. Probes is not imported for this: ledger.py may take
    only ``RUN_ID_RE`` and ``parse_time`` from it. ``env`` is the environment to read (``PATH``
    included); the default is the process environment.
    """
    source = os.environ if env is None else env
    configured = source.get("ORCA_CLI_COMMAND")
    for name in (configured,) if configured else ("orca-ide", "orca"):
        found = (
            shutil.which(name)
            if env is None
            else shutil.which(name, path=source.get("PATH", ""))
        )
        if found:
            return found
    return None


def orca_runner(
    args: list[str],
    *,
    cwd: str | None = None,
    env: Mapping[str, str] | None = None,
) -> tuple[int, str]:
    """Run the Orca CLI with a fixed argv, no shell and a 30 s timeout.

    The executable comes from ``orca_binary_path`` (an absolute path only). ``find_orca`` of
    ``cli/issue_watch/launch.py`` is not reused: it needs that package's Runner object and
    an extra ``orca skills list --json`` probe. ``cwd`` and ``env`` (both default to the
    caller's) let a controller run it in a trusted folder with a filtered environment.
    """
    binary = orca_binary_path() if env is None else orca_binary_path(env)
    if binary is None:
        raise FileNotFoundError("orca")
    proc = subprocess.run(
        [binary, *args],
        capture_output=True,
        text=True,
        timeout=ORCA_TIMEOUT_SECONDS,
        check=False,
        cwd=cwd,
        env=None if env is None else dict(env),
    )
    return proc.returncode, proc.stdout
