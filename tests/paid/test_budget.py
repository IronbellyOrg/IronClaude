"""The budget counter and the two switches of the paid suite (issue 980). Free: no session starts."""

from __future__ import annotations

import json
from types import SimpleNamespace

import pytest

from tests import conftest as root_conftest
from tests.paid import budget
from tests.paid.budget import Budget, BudgetStop, TranscriptSummary


def summary(calls=10, cost=1.0, models=("claude-haiku-5-5",), unknown=False):
    return TranscriptSummary(calls, frozenset(models), cost, unknown)


def test_the_counter_stops_at_the_cost_cap():
    b = Budget()
    b.record(summary(cost=20.0))
    with pytest.raises(BudgetStop, match="cost cap"):
        b.record(summary(cost=5.0))  # 25.0 reaches the cap


def test_the_counter_stops_at_the_call_cap():
    b = Budget()
    b.record(summary(calls=590, cost=1.0))
    with pytest.raises(BudgetStop, match="call cap"):
        b.record(summary(calls=10, cost=1.0))


@pytest.mark.parametrize(
    "model", ["claude-opus-5-5", "Claude-OPUS-4", "us.anthropic.opus-x", "opus"]
)
def test_an_opus_model_id_is_rejected(model):
    with pytest.raises(BudgetStop, match="opus"):
        Budget().record(summary(models=(model,)))
    with pytest.raises(BudgetStop):
        Budget().check_model(model)


def test_other_model_ids_are_accepted():
    b = Budget()
    b.record(summary(models=("claude-haiku-5-5", "claude-sonnet-5-5")))
    assert b.models == {"claude-haiku-5-5", "claude-sonnet-5-5"}


@pytest.mark.parametrize("bad", [summary(unknown=True), summary(cost=None)])
def test_an_unknown_cost_fails_closed(bad):
    with pytest.raises(BudgetStop, match="unknown"):
        Budget().record(bad)


def test_admission_uses_the_ceiling_and_the_in_flight_reserve():
    b = Budget(usd=15.0)
    b.admit(expected_usd=5.0, in_flight_reserve_usd=2.0)  # 22.0 is allowed
    with pytest.raises(BudgetStop, match="admission"):
        b.admit(expected_usd=5.0, in_flight_reserve_usd=2.5)
    with pytest.raises(BudgetStop, match="admission"):
        Budget(calls=540).admit(expected_usd=0.1)


def test_two_failed_cases_and_at_most_two_retries():
    b = Budget()
    b.case_failed()
    with pytest.raises(BudgetStop, match="2 cases failed"):
        b.case_failed()
    r = Budget()
    assert [r.take_retry() for _ in range(3)] == [True, True, False]


def test_a_transcript_gives_calls_models_and_the_last_cost_state(tmp_path):
    lines = [
        {"type": "assistant", "message": {"model": "claude-haiku-5-5"}},
        {"type": "assistant", "message": {"model": "claude-haiku-5-5"}},
        {"type": "api-request"},
        {"type": "cost-state", "totalCostUSD": 0.5, "hasUnknownModelCost": False},
        {"type": "cost-state", "totalCostUSD": 1.25, "hasUnknownModelCost": False},
    ]
    path = tmp_path / "t.jsonl"
    path.write_text("\n".join(json.dumps(r) for r in lines) + "\nnot json\n")
    got = budget.summarize_transcript(path)
    assert got == TranscriptSummary(2, frozenset({"claude-haiku-5-5"}), 1.25, False)
    path.write_text(
        json.dumps(
            {"type": "cost-state", "totalCostUSD": 2, "hasUnknownModelCost": True}
        )
    )
    assert budget.summarize_transcript(path).unknown_cost is True


def test_a_running_session_is_priced_by_a_high_estimate_and_flagged(tmp_path):
    usage = {"input_tokens": 2, "output_tokens": 1_000_000}
    rec = {
        "type": "assistant",
        "message": {"model": "claude-haiku-5-5", "usage": usage},
    }
    path = tmp_path / "t.jsonl"
    path.write_text(json.dumps(rec))
    got = budget.summarize_transcript(path)
    assert got.estimated and got.cost_usd == pytest.approx(75.00003)
    with pytest.raises(BudgetStop, match="cost cap"):
        Budget().record(got)  # an overcount stops the suite early, never late
    cost_state = {
        "type": "cost-state",
        "totalCostUSD": 0.2,
        "hasUnknownModelCost": False,
    }
    path.write_text(json.dumps(rec) + "\n" + json.dumps(cost_state))
    exact = budget.summarize_transcript(path)
    assert not exact.estimated and exact.cost_usd == 0.2


# --- the two switches ---------------------------------------------------------------------


@pytest.mark.parametrize(
    "option, env, on",
    [
        (True, {"IRONCLAUDE_PAID_RUN": "1"}, True),
        (True, {}, False),  # the option alone
        (False, {"IRONCLAUDE_PAID_RUN": "1"}, False),  # the variable alone
        (True, {"IRONCLAUDE_PAID_RUN": "0"}, False),
        (False, {}, False),
    ],
)
def test_the_paid_tests_run_only_when_both_switches_are_set(option, env, on):
    assert budget.switches_on(option, env) is on


class _Item:
    def __init__(self, paid: bool):
        self.keywords = {"paid_real": True} if paid else {}
        self.marks: list = []

    def add_marker(self, mark):
        self.marks.append(mark)


@pytest.mark.parametrize(
    "option, env, skipped",
    [
        (False, {}, True),
        (True, {}, True),
        (False, {"IRONCLAUDE_PAID_RUN": "1"}, True),
        (True, {"IRONCLAUDE_PAID_RUN": "1"}, False),
    ],
)
def test_the_collection_hook_skips_paid_real_with_a_message_naming_both_switches(
    monkeypatch, option, env, skipped
):
    monkeypatch.delenv("IRONCLAUDE_PAID_RUN", raising=False)
    for key, value in env.items():
        monkeypatch.setenv(key, value)
    config = SimpleNamespace(getoption=lambda name: option)
    paid, other = _Item(True), _Item(False)
    root_conftest.pytest_collection_modifyitems(config, [paid, other])
    assert other.marks == []  # an ordinary test is never touched
    assert bool(paid.marks) is skipped
    if skipped:
        reason = paid.marks[0].kwargs["reason"]
        assert "--paid-run" in reason and "IRONCLAUDE_PAID_RUN=1" in reason
