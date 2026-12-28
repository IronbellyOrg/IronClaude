"""``registry.modules()`` loads both module specs, and ``validate`` accepts them (issue 1210)."""

from __future__ import annotations

from superclaude.cli.asks import module as ask_module
from superclaude.cli.coord_watch import module as watch_module
from superclaude.cli.coord_watch.policy import WATCH_ORCA, WATCH_READ_GIT
from superclaude.cli.engine import registry
from superclaude.cli.engine.allowlist import ORCA_INBOX_PEEK
from superclaude.cli.engine.contract import ModuleSpec
from superclaude.cli.sweep import module as sweep_module
from superclaude.cli.sweep import probes
from superclaude.cli.unstick import module as unstick_module
from superclaude.cli.unstick.policy import UNSTICK_ORCA


def test_modules_loads_the_four_specs_in_registry_order():
    specs = registry.modules()

    assert [s.name for s in specs] == ["sweep", "asks", "coord_watch", "unstick"]
    assert all(isinstance(s, ModuleSpec) for s in specs)
    assert specs[0] is sweep_module.SPEC
    assert specs[1] is ask_module.SPEC
    assert specs[2] is watch_module.SPEC
    assert specs[3] is unstick_module.SPEC


def test_validate_accepts_the_four_specs():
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
    # the sweep's own twelve reads, then the one inbox peek (Task 12 of issue 1347, stage 2)
    assert spec.allowlist.orca == (*probes.ALLOWED_ORCA, *ORCA_INBOX_PEEK.templates)
    assert spec.allowlist.git is probes.ALLOWED_GIT


def test_the_asks_spec_values():
    spec = ask_module.SPEC
    # issue 1399: the relay runs on the tick, after the sweep it reads; it is due every 5 minutes with it
    assert (spec.trigger, spec.cadence_s, spec.timeout_s) == ("engine-tick", 300, 45.0)
    assert spec.needs == ("sweep",)
    # the lookup and send policies (the exact templates are pinned in test_allowlist_asks.py)
    assert spec.allowlist.orca == (
        *ask_module.ASK_READ_ORCA.templates,
        *ask_module.ASK_SEND.templates,
    )
    assert (
        spec.allowlist.git
        == (
            *ask_module.ASK_READ_GIT.templates,
            *ask_module.ASK_ROOT_GIT.templates,
            *ask_module.ASK_WORKTREE_GIT.templates,  # the decision ledger's one added read (issue 989)
        )
    )


def test_the_four_tick_modules_count_against_the_tick_budget_as_300_seconds():
    tick = [s for s in registry.modules() if s.trigger == "engine-tick"]
    assert [s.name for s in tick] == ["sweep", "asks", "coord_watch", "unstick"]
    total = sum(s.timeout_s for s in tick) + registry.TICK_OVERHEAD_S
    assert total == 300.0 <= registry.TICK_BUDGET_S  # 100 + 45 + 60 + 65 + 30


def test_the_unstick_spec_values():
    spec = unstick_module.SPEC
    assert (spec.trigger, spec.cadence_s, spec.needs) == (
        "engine-tick",
        300,
        ("sweep",),
    )
    assert spec.timeout_s <= 65
    assert spec.allowlist.orca == UNSTICK_ORCA.templates
    assert (
        spec.allowlist.git == WATCH_READ_GIT.templates
    )  # the Run lookup's origin read
    assert spec.allowlist.gh == ()


def test_the_watcher_loads_its_module_object_by_the_name_of_its_spec():
    import importlib

    name, _, attr = watch_module.SPEC.module.partition(":")

    assert getattr(importlib.import_module(name), attr) is watch_module.MODULE
