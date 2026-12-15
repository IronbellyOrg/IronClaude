"""``registry.modules()`` loads both module specs, and ``validate`` accepts them (issue 1210)."""

from __future__ import annotations

from superclaude.cli.asks import module as ask_module
from superclaude.cli.coord_watch import module as watch_module
from superclaude.cli.coord_watch.policy import WATCH_ORCA, WATCH_READ_GIT
from superclaude.cli.engine import registry
from superclaude.cli.engine.contract import ModuleSpec
from superclaude.cli.sweep import module as sweep_module
from superclaude.cli.sweep import probes


def test_modules_loads_the_three_specs_in_registry_order():
    specs = registry.modules()

    assert [s.name for s in specs] == ["sweep", "asks", "coord_watch"]
    assert all(isinstance(s, ModuleSpec) for s in specs)
    assert specs[0] is sweep_module.SPEC
    assert specs[1] is ask_module.SPEC
    assert specs[2] is watch_module.SPEC


def test_validate_accepts_the_three_specs():
    registry.validate(registry.modules())


def test_the_coord_watch_spec_values():
    spec = watch_module.SPEC
    assert (spec.trigger, spec.cadence_s, spec.timeout_s) == ("engine-tick", 300, 60.0)
    assert spec.needs == ("sweep",)
    assert spec.allowlist.orca == WATCH_ORCA.templates  # the send plus the Run lookup
    assert (
        spec.allowlist.git == WATCH_READ_GIT.templates
    )  # the origin read of the lookup
    assert spec.module == "superclaude.cli.coord_watch.module:MODULE"


def test_the_sweep_spec_values():
    spec = sweep_module.SPEC
    assert (spec.trigger, spec.cadence_s, spec.timeout_s) == ("engine-tick", 300, 100.0)
    assert spec.allowlist.orca is probes.ALLOWED_ORCA
    assert spec.allowlist.git is probes.ALLOWED_GIT


def test_the_asks_spec_values():
    spec = ask_module.SPEC
    assert (spec.trigger, spec.cadence_s, spec.timeout_s) == (
        "orca-automation",
        300,
        120.0,
    )
    # the read policy since Task 15 (the exact templates are pinned in test_allowlist_asks.py)
    assert spec.allowlist.orca == ask_module.ASK_READ_ORCA.templates
    assert spec.allowlist.git == ask_module.ASK_READ_GIT.templates


def test_the_asks_timeout_is_the_precheck_limit_of_the_automation():
    from superclaude.cli.asks import net

    assert ask_module.SPEC.timeout_s == net.PRECHECK_TIMEOUT_S


def test_the_sweep_and_the_watcher_count_against_the_tick_budget_as_190_seconds():
    tick = [s for s in registry.modules() if s.trigger == "engine-tick"]
    assert [s.name for s in tick] == ["sweep", "coord_watch"]
    total = sum(s.timeout_s for s in tick) + registry.TICK_OVERHEAD_S
    assert total == 190.0 <= registry.TICK_BUDGET_S


def test_the_watcher_loads_its_module_object_by_the_name_of_its_spec():
    import importlib

    name, _, attr = watch_module.SPEC.module.partition(":")

    assert getattr(importlib.import_module(name), attr) is watch_module.MODULE
