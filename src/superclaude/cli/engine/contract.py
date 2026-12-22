"""The module contract of the sweep engine (issue 1210, Stage 1).

A module is a plain object with four stages: ``gather``, ``ingest``, ``process`` and ``output``.
There is no base class and no decorator registration; ``registry.py`` lists the modules by name.
This file holds no sweep field name.

How a module's output becomes a status (the worker applies this; section 4.1 of the design):

* ``ok`` false, an exception, or a module that raises past its deadline is ``failed``.
* A worker or process-group kill writes nothing. ``running`` stays, and the next tick records
  ``interrupted``.
* ``ok`` true with ``reason`` not None is ``degraded``, and ``reason`` is the ``reason_code``.
* Otherwise the status is ``success``. Only ``success`` writes ``last_success_at`` and
  ``last_complete_scan_at``.
"""

from __future__ import annotations

import time
from collections.abc import Callable, Mapping
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Any, Protocol

TRIGGERS = ("engine-tick", "orca-automation")


@dataclass(frozen=True)
class Allowlist:
    """The argv a module may run: Orca, git and gh templates, each with an optional checker.

    ``gh`` is empty by default, so a module that does not read GitHub is unchanged.
    """

    orca: tuple[tuple[str, ...], ...] = ()
    git: tuple[tuple[str, ...], ...] = ()
    check_orca: Callable[..., Any] | None = None
    check_git: Callable[..., Any] | None = None
    gh: tuple[tuple[str, ...], ...] = ()
    check_gh: Callable[..., Any] | None = None


@dataclass(frozen=True)
class ModuleSpec:
    """What the engine knows about one module."""

    name: str
    module: str
    trigger: str  # "engine-tick" or "orca-automation"
    cadence_s: float
    timeout_s: float
    allowlist: Allowlist
    # Names of earlier ``engine-tick`` modules whose output this module reads in the same tick. A
    # module with ``needs`` is due exactly in a tick where every need ran; its own cadence is unused.
    needs: tuple[str, ...] = ()


@dataclass(frozen=True)
class ModuleContext:
    """What a module gets for one attempt. A module never reads ``Path.cwd()``; the checkout is ``root``.

    A child a module starts names the checkout in its arguments (``git -C root``), never ``cwd=root``.
    ``upstream`` holds the ``ModuleOutput`` of each module in ``ModuleSpec.needs`` that ended ``success``
    or ``degraded`` in this tick. It lives in worker memory only and is never written to ``state.json``.
    """

    now: datetime
    deadline: float  # a ``time.monotonic()`` value
    root: Path  # the resolved checkout
    state_dir: Path
    params: dict[str, Any]
    upstream: Mapping[str, ModuleOutput] = field(default_factory=dict)


@dataclass(frozen=True)
class ModuleOutput:
    """The result of ``output``; ``exit_code`` is what the calling command exits with."""

    ok: bool
    payload: dict[str, Any] | None
    reason: str | None
    exit_code: int


class Module(Protocol):
    """The four stages. In Stage 1 ``ingest`` is the identity for both modules."""

    def gather(self, ctx: ModuleContext) -> Any: ...

    def ingest(self, raw: Any, ctx: ModuleContext) -> Any: ...

    def process(self, rows: Any, ctx: ModuleContext) -> Any: ...

    def output(self, result: Any, ctx: ModuleContext) -> ModuleOutput: ...


def remaining_s(ctx: ModuleContext) -> float:
    """Seconds left until ``ctx.deadline`` (never negative)."""
    return max(0.0, ctx.deadline - time.monotonic())


def call_timeout(ctx: ModuleContext, wanted: float) -> float:
    """The timeout an external call may use: what it wants, capped to the time left."""
    return min(float(wanted), remaining_s(ctx))
