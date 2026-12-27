"""The list of engine modules and the rules a set of them must meet (issue 1210, Stage 1).

``modules()`` is the one function that imports module specs, and only inside its body, so
importing the engine never imports the sweep or the ask package.
"""

from __future__ import annotations

from collections.abc import Iterable

from .contract import TRIGGERS, ModuleSpec

MODULES = (
    "superclaude.cli.sweep.module:SPEC",
    "superclaude.cli.asks.module:SPEC",
    "superclaude.cli.coord_watch.module:SPEC",
    "superclaude.cli.unstick.module:SPEC",
)

TICK_BUDGET_S = 300.0  # the controller kills the worker group at this age
TICK_OVERHEAD_S = 30.0  # time for state writes and the controller itself


def modules() -> tuple[ModuleSpec, ...]:
    """Import every ``"module:attr"`` string of ``MODULES`` and return the specs."""
    import importlib

    specs = []
    for ref in MODULES:
        module_name, _, attr = ref.partition(":")
        specs.append(getattr(importlib.import_module(module_name), attr))
    return tuple(specs)


def validate(specs: Iterable[ModuleSpec]) -> None:
    """Raise ``ValueError`` unless the set fits one tick.

    Every tick module needs ``timeout_s < cadence_s``, and the ``timeout_s`` of the
    ``engine-tick`` modules (a module with ``needs`` included) plus 30 s must be at most 300 s.
    A ``needs`` entry must name another ``engine-tick`` module that comes earlier in the list.
    """
    specs = tuple(specs)
    for spec in specs:
        if spec.trigger not in TRIGGERS:
            raise ValueError(f"module {spec.name}: unknown trigger {spec.trigger!r}")
    order = {s.name: i for i, s in enumerate(specs)}
    by_name = {s.name: s for s in specs}
    for spec in specs:
        for need in spec.needs:
            if need == spec.name:
                raise ValueError(f"module {spec.name}: needs itself")
            if need not in by_name:
                raise ValueError(f"module {spec.name}: needs unknown module {need!r}")
            if by_name[need].trigger != "engine-tick":
                raise ValueError(
                    f"module {spec.name}: need {need!r} is not an engine-tick module"
                )
            if order[need] > order[spec.name]:
                raise ValueError(
                    f"module {spec.name}: need {need!r} comes later in MODULES"
                )
    tick = [s for s in specs if s.trigger == "engine-tick"]
    for spec in tick:
        if not spec.timeout_s < spec.cadence_s:
            raise ValueError(
                f"module {spec.name}: timeout_s {spec.timeout_s} must be below "
                f"cadence_s {spec.cadence_s}"
            )
    total = sum(s.timeout_s for s in tick) + TICK_OVERHEAD_S
    if total > TICK_BUDGET_S:
        raise ValueError(
            f"tick modules need {total} s (timeouts plus {TICK_OVERHEAD_S} s), "
            f"above the {TICK_BUDGET_S} s tick budget"
        )
