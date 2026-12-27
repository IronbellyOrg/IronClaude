"""The Orca CLI runner shared by the sweep and the ask net (issue 1210, Stage 1).

Moved here unchanged from ``cli/sweep/ledger.py``. ``read_run_list`` reads every page of the Run
list, which Orca answers a page at a time (issue 1735).
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
from collections.abc import Callable, Mapping

ORCA_TIMEOUT_SECONDS = 30

# ``orchestration run-list``. The cursor pattern equals ``sweep.probes.CURSOR_RE`` (a test pins the
# two): printable ASCII that never starts with "-", so a cursor can never be read as an option.
RUN_CURSOR_RE = r"[!-,.-~][ -~]{0,2047}"
RUN_PAGE_LIMIT = 100  # Orca's largest page
# shortcut: 2000 Runs at most, then the read fails as unreadable; raise the bound if a host gets there
MAX_RUN_PAGES = 20
NO_TIME = "not enough time left"


class RunListError(Exception):
    """The Run list could not be read whole; the message is the cause."""


def read_run_list(
    runner: Callable[[list[str]], tuple[int, str]],
    ready: Callable[[], bool] = lambda: True,
) -> list:
    """Every row of ``orchestration run-list``, following ``result.nextCursor`` to the last page.

    ``runner`` takes the argv and returns ``(exit code, stdout)``; its own errors pass through.
    ``ready`` is asked before the second and each later page. Any page that cannot be read raises
    ``RunListError``: a part list is never returned, so "not there" always means "not anywhere".
    A row whose ``id`` an earlier page already held is dropped.
    """
    rows: list = []
    seen_ids: set[str] = set()
    seen_cursors: set[str] = set()
    cursor: str | None = None
    for page in range(MAX_RUN_PAGES):
        if page and not ready():
            raise RunListError(NO_TIME)
        args = [
            "orchestration",
            "run-list",
            "--json",
            "--limit",
            str(RUN_PAGE_LIMIT),
        ]
        if cursor is not None:
            args += ["--cursor", cursor]
        code, out = runner(args)
        if code != 0:
            raise RunListError(f"`orchestration run-list` exited {code}")
        try:
            data = json.loads(out)
        except ValueError:
            raise RunListError("`orchestration run-list` did not return JSON") from None
        if not isinstance(data, dict) or data.get("ok") is not True:
            raise RunListError("`orchestration run-list` did not return ok=true")
        result = data.get("result")
        runs = result.get("runs") if isinstance(result, dict) else None
        if not isinstance(runs, list):
            raise RunListError("`orchestration run-list` returned no runs list")
        new = [r for r in runs if _run_id(r) is None or _run_id(r) not in seen_ids]
        rows += new
        seen_ids.update(i for i in map(_run_id, new) if i is not None)
        cursor = result.get("nextCursor")
        if cursor is None or cursor == "":  # the last page
            return rows
        if (
            not isinstance(cursor, str)
            or cursor in seen_cursors
            or re.fullmatch(RUN_CURSOR_RE, cursor) is None
        ):
            raise RunListError(
                "`orchestration run-list` returned a repeated or unusable cursor"
            )
        seen_cursors.add(cursor)
    raise RunListError(
        f"`orchestration run-list` needed more than {MAX_RUN_PAGES} pages"
    )


def _run_id(row: object) -> str | None:
    """The string ``id`` of a Run row, or None (the caller's own checks judge such a row)."""
    value = row.get("id") if isinstance(row, dict) else None
    return value if isinstance(value, str) else None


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
    timeout: float | None = None,
) -> tuple[int, str]:
    """Run the Orca CLI with a fixed argv, no shell and a timeout.

    ``timeout`` None means ``ORCA_TIMEOUT_SECONDS`` (30 s), read at call time so a test that
    patches the constant still lands (issue 1264).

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
        timeout=ORCA_TIMEOUT_SECONDS if timeout is None else timeout,
        check=False,
        cwd=cwd,
        env=None if env is None else dict(env),
    )
    return proc.returncode, proc.stdout
