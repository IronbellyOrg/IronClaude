"""``registry.validate`` accepts and rejects module sets by the tick budget (issue 1210)."""

from __future__ import annotations

import pytest

from superclaude.cli.engine import registry
from superclaude.cli.engine.contract import Allowlist, ModuleSpec


def spec(name, trigger="engine-tick", cadence_s=300.0, timeout_s=100.0, needs=()):
    return ModuleSpec(
        name=name,
        module=f"fake.{name}",
        trigger=trigger,
        cadence_s=cadence_s,
        timeout_s=timeout_s,
        allowlist=Allowlist(),
        needs=needs,
    )


def test_a_set_of_100_plus_30_is_accepted():
    registry.validate([spec("sweep", timeout_s=100.0)])


def test_the_sum_of_the_tick_timeouts_plus_30_may_be_300():
    registry.validate([spec("a", timeout_s=100.0), spec("b", timeout_s=170.0)])


def test_a_sum_above_270_is_rejected():
    with pytest.raises(ValueError, match="tick budget"):
        registry.validate([spec("a", timeout_s=100.0), spec("b", timeout_s=170.5)])


def test_a_tick_module_with_timeout_not_below_cadence_is_rejected():
    for timeout in (300.0, 301.0):
        with pytest.raises(ValueError, match="below cadence_s"):
            registry.validate([spec("a", timeout_s=timeout, cadence_s=300.0)])


def test_automation_modules_do_not_count_against_the_tick_budget():
    registry.validate(
        [
            spec("sweep", timeout_s=100.0),
            spec("asks", trigger="orca-automation", timeout_s=120.0),
        ]
    )


def test_an_unknown_trigger_is_rejected():
    with pytest.raises(ValueError, match="unknown trigger"):
        registry.validate([spec("a", trigger="cron")])


def test_a_module_may_need_an_earlier_tick_module():
    registry.validate(
        [spec("a", timeout_s=100.0), spec("b", timeout_s=60.0, needs=("a",))]
    )


def test_a_need_that_names_an_unknown_module_is_rejected():
    with pytest.raises(ValueError, match="unknown module"):
        registry.validate([spec("a", needs=("ghost",))])


def test_a_need_that_is_not_an_engine_tick_module_is_rejected():
    with pytest.raises(ValueError, match="not an engine-tick module"):
        registry.validate(
            [spec("asks", trigger="orca-automation"), spec("b", needs=("asks",))]
        )


def test_a_module_that_needs_itself_is_rejected():
    with pytest.raises(ValueError, match="needs itself"):
        registry.validate([spec("a", needs=("a",))])


def test_a_need_that_comes_later_in_the_list_is_rejected():
    with pytest.raises(ValueError, match="comes later"):
        registry.validate([spec("b", needs=("a",)), spec("a")])


def test_the_tick_budget_counts_the_timeout_of_a_module_with_needs():
    registry.validate(
        [spec("a", timeout_s=100.0), spec("b", timeout_s=170.0, needs=("a",))]
    )
    with pytest.raises(ValueError, match="tick budget"):
        registry.validate(
            [spec("a", timeout_s=100.0), spec("b", timeout_s=170.5, needs=("a",))]
        )


def test_the_registry_lists_the_four_modules_by_name_only():
    assert registry.MODULES == (
        "superclaude.cli.sweep.module:SPEC",
        "superclaude.cli.asks.module:SPEC",
        "superclaude.cli.coord_watch.module:SPEC",
        "superclaude.cli.unstick.module:SPEC",
    )
