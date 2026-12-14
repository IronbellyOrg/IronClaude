"""``registry.modules()`` loads both module specs, and ``validate`` accepts them (issue 1210)."""

from __future__ import annotations

from superclaude.cli.asks import module as ask_module
from superclaude.cli.engine import registry
from superclaude.cli.engine.contract import ModuleSpec
from superclaude.cli.sweep import module as sweep_module
from superclaude.cli.sweep import probes


def test_modules_loads_both_specs_in_registry_order():
    specs = registry.modules()

    assert [s.name for s in specs] == ["sweep", "asks"]
    assert all(isinstance(s, ModuleSpec) for s in specs)
    assert specs[0] is sweep_module.SPEC
    assert specs[1] is ask_module.SPEC


def test_validate_accepts_the_two_specs():
    registry.validate(registry.modules())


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


def test_only_the_sweep_counts_against_the_tick_budget():
    tick = [s for s in registry.modules() if s.trigger == "engine-tick"]
    assert [s.name for s in tick] == ["sweep"]
    assert sum(s.timeout_s for s in tick) + registry.TICK_OVERHEAD_S == 130.0
