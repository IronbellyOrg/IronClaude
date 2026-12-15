"""The tick lock and the due rule of the sweep engine (issue 1210, Stage 1).

``tick_lock`` keeps two ticks from overlapping: the second one finds the lock held and returns at
once. ``is_due`` says whether a module needs an attempt now and which clause made it due. Nothing
here starts a process or reads a module's data.
"""

from __future__ import annotations

import contextlib
import os
from collections.abc import Iterator
from datetime import datetime

from .clock import parse_time
from .contract import ModuleSpec
from .state import ModuleState, engine_dir, private_umask

CADENCE_SLACK_S = (
    30  # a tick may come this early: ticks run once a minute, cadence is 300 s
)
RETRY_AFTER = ("failed", "degraded", "interrupted")


class TickBusy(Exception):
    """Another tick holds the tick lock of this checkout."""


@contextlib.contextmanager
def tick_lock(key: str, state_home: str | os.PathLike | None = None) -> Iterator[int]:
    """Hold an exclusive ``flock`` on ``engine/<root-key>/tick.lock``; never wait.

    Raises ``TickBusy`` at once when the lock is held. The folders are created 0o700 and the file
    0o600 whatever the caller's umask (the umask change covers only the creation, never the body).
    ``O_NOFOLLOW`` refuses a symlink at the lock path (an ``OSError``, not ``TickBusy``). The
    descriptor is yielded so the controller can pass it to the worker with ``pass_fds``; closing it
    releases the lock.
    """
    import fcntl  # not at module level: importing the engine must work off Linux

    path = engine_dir(key, state_home) / "tick.lock"
    with private_umask():
        path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
        fd = os.open(path, os.O_RDWR | os.O_CREAT | os.O_NOFOLLOW | os.O_CLOEXEC, 0o600)
    try:
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            # a held lock only: any other OSError is a controller failure, not an overlap
            raise TickBusy(f"tick lock {path} is held") from None
        yield fd
    finally:
        os.close(fd)  # closing the descriptor releases the flock


def is_due(spec: ModuleSpec, state: ModuleState | None, now: datetime) -> str | None:
    """The clause that made ``spec`` due, or None.

    * ``absent``: the state is absent or unusable.
    * ``clock``: ``cycle_started_at`` is in the future (the clock moved back).
    * ``cadence``: ``now - cycle_started_at >= cadence_s - 30``.
    * ``retry``: the last attempt ended ``failed``, ``degraded`` or ``interrupted`` and was not
      itself a retry.

    ``absent``, ``clock`` and ``cadence`` win over ``retry``, and only ``retry`` makes an attempt a
    retry: the caller stores ``last_attempt_was_retry`` as ``clause == "retry"``.
    """
    if state is None:
        return "absent"
    cycle = parse_time(state.cycle_started_at)
    if cycle is None:
        return "absent"
    if cycle > now:
        return "clock"
    if (now - cycle).total_seconds() >= spec.cadence_s - CADENCE_SLACK_S:
        return "cadence"
    if state.status in RETRY_AFTER and not state.last_attempt_was_retry:
        return "retry"
    return None
