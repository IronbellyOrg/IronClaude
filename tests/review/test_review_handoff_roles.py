"""Tests for the time budget and agent naming of /sc:handoff."""

from __future__ import annotations

import dataclasses

import pytest

from superclaude.cli.review.handoff.roles import Budget, agent_name

MODEL_IDS = (
    "gpt-6.1-sol",
    "gpt-6.1-terra",
    "muse-wonder-1.0",
    "muse-spark-1.3",
    "grok-4.7",
    "claude-haiku-5-5",
    "muse-ember-1.1",
    "gpt-6-luna",
)


def test_provisional_budget_values() -> None:
    budget = Budget()
    assert budget.r_down() == 740
    assert budget.n_max() == 24


def test_n_max_is_capped_at_30() -> None:
    assert Budget(wall_s=3000).n_max() == 30


@pytest.mark.parametrize("wall_s", [0, 700, 739, 740, 859])
def test_n_max_is_zero_when_nothing_fits(wall_s: int) -> None:
    assert Budget(wall_s=wall_s).n_max() == 0


def test_n_max_never_negative_when_r_down_exceeds_wall() -> None:
    budget = Budget(wall_s=700)
    assert budget.r_down() > budget.wall_s
    assert budget.n_max() == 0


def test_agent_name_replaces_dots() -> None:
    assert agent_name("gpt-6.1-sol") == "handoff-gpt-6-1-sol"
    assert agent_name("muse-wonder-1.0") == "handoff-muse-wonder-1-0"
    assert agent_name("GPT-6.1-Sol") == "handoff-gpt-6-1-sol"


def test_agent_name_is_injective_over_the_eight_ids() -> None:
    names = [agent_name(m) for m in MODEL_IDS]
    assert len(set(names)) == len(MODEL_IDS)
    assert all("." not in n for n in names)


def test_budget_is_immutable() -> None:
    budget = Budget()
    with pytest.raises(dataclasses.FrozenInstanceError):
        budget.wall_s = 1  # type: ignore[misc]
