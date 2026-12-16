"""The waiting state and the alert flag of ``decide`` (issue 1399, Task 6).

The alert is a separate step run on the finished answer: ``apply_alert``. The answer functions of
``decide.py`` never call it, so they stay testable without a state file. It is the only reader and writer
of the state file (``waiting_since`` and ``last_alert``).

* ``wait`` and ``ambiguous``: the first run writes ``waiting_since``. Once ``now - waiting_since`` exceeds
  the bound the answer carries ``alert: true``, then at most once per 24 hours counted from ``last_alert``,
  which is written when an alert is raised.
* ``keep`` and ``create``: both times are cleared.
* ``unknown``: nothing is read, set or cleared.

The alert only raises a flag in the answer: nothing is launched or changed because of it. A state file that
cannot be read gives no alert and no write (the answer stays as it is); a state file that cannot be written
raises ``StandingWriteError`` (the command exits 3 with no answer).
"""

from __future__ import annotations

import dataclasses
import os
from collections.abc import Mapping
from datetime import datetime, timedelta

from superclaude.cli.engine.clock import utc_now

from . import store
from .decide import Answer

ENV_BOUND = "COORD_WAIT_ALERT_SECS"
DEFAULT_BOUND_SECS = 86400
REPEAT_SECS = 86400  # an alert is raised at most once in this time


def alert_bound(env: Mapping[str, str] | None = None) -> timedelta:
    """The bound in ``COORD_WAIT_ALERT_SECS`` (whole seconds above zero); anything else gives 86400."""
    raw = (os.environ if env is None else env).get(ENV_BOUND, "")
    try:
        secs = int(raw.strip())
    except (ValueError, AttributeError):
        secs = 0
    return timedelta(seconds=secs if secs > 0 else DEFAULT_BOUND_SECS)


def apply_alert(
    answer: Answer,
    repo: str,
    state_dir: str | os.PathLike | None = None,
    now: datetime | None = None,
    env: Mapping[str, str] | None = None,
) -> Answer:
    """``answer`` with ``alert`` set by the waiting state; see the module text."""
    if answer.answer == "unknown":
        return answer
    now = now or utc_now()
    try:
        since, last = store.read_times(repo, state_dir)
    except store.StandingStateError:
        return answer  # an unreadable state file: no alert, nothing written
    if answer.answer in ("keep", "create"):
        if since is not None or last is not None:
            store.write_times(repo, None, None, state_dir)
        return answer
    if since is None:
        since = now
        store.write_times(repo, since, last, state_dir)
    if now - since <= alert_bound(env):
        return answer
    if last is not None and (now - last).total_seconds() < REPEAT_SECS:
        return answer
    store.write_times(repo, since, now, state_dir)
    return dataclasses.replace(answer, alert=True)
