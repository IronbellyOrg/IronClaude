"""The Orca CLI runner shared by the sweep and the ask net (issue 1210, Stage 1).

Moved here unchanged from ``cli/sweep/ledger.py``.
"""

from __future__ import annotations

import os
import shutil
import subprocess

ORCA_TIMEOUT_SECONDS = 30


def orca_binary_path() -> str | None:
    """Absolute path of the Orca CLI, resolved the way the sweep does, or None.

    ``ORCA_CLI_COMMAND`` when set (that one only), else ``orca-ide`` (the sweep's default,
    ``probes.orca_binary``), else ``orca``. Probes is not imported for this: ledger.py may take
    only ``RUN_ID_RE`` and ``parse_time`` from it.
    """
    configured = os.environ.get("ORCA_CLI_COMMAND")
    for name in (configured,) if configured else ("orca-ide", "orca"):
        found = shutil.which(name)
        if found:
            return found
    return None


def orca_runner(args: list[str]) -> tuple[int, str]:
    """Run the Orca CLI with a fixed argv, no shell and a 30 s timeout.

    The executable comes from ``orca_binary_path`` (an absolute path only). ``find_orca`` of
    ``cli/issue_watch/launch.py`` is not reused: it needs that package's Runner object and
    an extra ``orca skills list --json`` probe.
    """
    binary = orca_binary_path()
    if binary is None:
        raise FileNotFoundError("orca")
    proc = subprocess.run(
        [binary, *args],
        capture_output=True,
        text=True,
        timeout=ORCA_TIMEOUT_SECONDS,
        check=False,
    )
    return proc.returncode, proc.stdout
