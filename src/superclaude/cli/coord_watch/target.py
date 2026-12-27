"""Find the coordinator Run the wake goes to (issue 1347, follow-up).

``find_coordinator_run`` is the one Run whose objective starts with ``COORD-<RepoName>``, found from the
checkout's ``origin`` remote and every page of ``orchestration run-list``: the lookup the ask relay uses, with
the same matching rules (``asks.relay``), so the number of Runs in the sweep's scope no longer matters.
Its two reads (the Run list one call per page) are checked against the watcher's policies before any
process starts, and it never creates or binds a Run.

Every failure is a ``Discovery`` of kind ``unreadable`` (a missing Run is ``missing``, two or more are
``ambiguous``); the module ends the tick with ``run_mismatch`` for each, so nothing is sent. The lookup
starts nothing when the module has less than the 30 s of the Orca call left, and looks at the clock
again after the git read and before each further page, so it never leaves the module a send it has no time for.
"""

from __future__ import annotations

import subprocess
from pathlib import Path

from superclaude.cli.asks.relay import (
    Discovery,
    project_run_from_rows,
    repo_name_from_origin,
)
from superclaude.cli.engine import orca
from superclaude.cli.engine.allowlist import ArgvRejected, check
from superclaude.cli.engine.contract import ModuleContext, call_timeout

from .policy import WATCH_READ_GIT, read_runner

GIT_TIMEOUT_S = 10.0
NO_TIME = orca.NO_TIME  # ``sweep.inbox_source`` compares it


def _unreadable(cause: str) -> Discovery:
    return Discovery("unreadable", message=cause)


def _no_time(ctx: ModuleContext, per_call_s: float | None = None) -> bool:
    """True when less time is left than the Orca call that follows needs (it cannot be cut short)."""
    wanted = orca.ORCA_TIMEOUT_SECONDS if per_call_s is None else per_call_s
    return call_timeout(ctx, wanted) < wanted


def _origin_name(ctx: ModuleContext) -> tuple[str | None, str]:
    """The repository name of ``origin`` in ``ctx.root``, or ``(None, cause)``."""
    root = str(Path(ctx.root).absolute())  # the policy takes an absolute path only
    argv = ["git", "-C", root, "remote", "get-url", "origin"]
    # ArgvRejected here is a bug: it is never turned into a result
    check(WATCH_READ_GIT, argv[1:])
    try:
        proc = subprocess.run(
            argv,
            capture_output=True,
            text=True,
            timeout=GIT_TIMEOUT_S,
            check=False,
        )
    except (OSError, subprocess.SubprocessError) as exc:
        return None, f"git could not read the origin remote ({type(exc).__name__})"
    if proc.returncode != 0:
        return None, "git could not read the origin remote"
    return repo_name_from_origin(proc.stdout)


def find_coordinator_run(
    ctx: ModuleContext, runner=None, per_call_s: float | None = None
) -> Discovery:
    """The coordinator Run of this checkout: ``found`` with its id, or why none was chosen.

    ``runner`` and ``per_call_s`` are for a caller with its own checked runner and time limit
    (issue 1264); without them the watcher's runner and the 30 s of the Orca call apply.
    """
    if _no_time(ctx, per_call_s):
        return _unreadable(NO_TIME)
    name, cause = _origin_name(ctx)
    if name is None:
        return _unreadable(cause)
    if _no_time(
        ctx, per_call_s
    ):  # the git read took time: the Orca read must still fit
        return _unreadable(NO_TIME)
    try:
        rows = orca.read_run_list(
            runner or read_runner, ready=lambda: not _no_time(ctx, per_call_s)
        )
    except ArgvRejected:
        raise  # a bug in this file, not a lookup failure
    except FileNotFoundError:
        return _unreadable("the Orca CLI was not found")
    except (OSError, subprocess.SubprocessError) as exc:
        return _unreadable(
            f"`orchestration run-list` did not run ({type(exc).__name__})"
        )
    except orca.RunListError as exc:
        return _unreadable(str(exc))
    return project_run_from_rows(rows, name)
