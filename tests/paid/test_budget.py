"""The budget counter and the two switches of the paid suite (issue 980). Free: no session starts."""

from __future__ import annotations

import json
import re
from pathlib import Path
from types import SimpleNamespace

import pytest

from tests import conftest as root_conftest
from tests.paid import budget, harness
from tests.paid.budget import Budget, BudgetStop, TranscriptSummary

LIMIT_VARIABLES = (
    budget.ENV_CAP_USD,
    budget.ENV_CAP_CALLS,
    budget.ENV_ADMIT_USD,
    budget.ENV_ADMIT_CALLS,
    budget.ENV_MAX_FAILED_CASES,
)


@pytest.fixture(autouse=True)
def no_limit_overrides(monkeypatch):
    """The default tests below run with none of the five overrides set, whatever the shell holds."""
    for name in LIMIT_VARIABLES:
        monkeypatch.delenv(name, raising=False)


def summary(calls=10, cost=1.0, models=("claude-haiku-5-5",), unknown=False):
    return TranscriptSummary(calls, frozenset(models), cost, unknown)


def test_with_no_variable_set_every_limit_is_its_constant():
    assert budget.limit(budget.ENV_CAP_USD, budget.CAP_USD) == 25.0
    assert budget.limit(budget.ENV_CAP_CALLS, budget.CAP_CALLS) == 600
    assert budget.limit(budget.ENV_ADMIT_USD, budget.ADMIT_USD) == 22.0
    assert budget.limit(budget.ENV_ADMIT_CALLS, budget.ADMIT_CALLS) == 540
    assert budget.limit(budget.ENV_MAX_FAILED_CASES, budget.MAX_FAILED_CASES) == 2
    assert budget.MAX_RETRIES == 2  # no override for the retries


def test_an_empty_variable_keeps_the_constant(monkeypatch):
    monkeypatch.setenv(budget.ENV_CAP_USD, "  ")
    assert budget.limit(budget.ENV_CAP_USD, budget.CAP_USD) == 25.0


def test_the_cost_cap_override_raises_the_stop(monkeypatch):
    monkeypatch.setenv(budget.ENV_CAP_USD, "100")
    b = Budget()
    b.record(summary(cost=30.0))  # over the default 25.0, under the override
    with pytest.raises(BudgetStop, match=r"cost cap reached: 130\.00 of 100\.0 USD"):
        b.record(summary(cost=100.0))


def test_the_call_cap_override_raises_the_stop(monkeypatch):
    monkeypatch.setenv(budget.ENV_CAP_CALLS, "1000")
    b = Budget()
    b.record(summary(calls=700, cost=1.0))  # over the default 600, under the override
    with pytest.raises(BudgetStop, match="of 1000 calls"):
        b.record(summary(calls=300, cost=1.0))


def test_the_admission_overrides_lift_the_old_ceilings(monkeypatch):
    # past the old 22 USD and 540-call ceilings: refused by default, admitted with the overrides
    b = Budget(usd=23.0, calls=541)
    with pytest.raises(BudgetStop, match="admission"):
        b.admit(expected_usd=1.0)
    monkeypatch.setenv(budget.ENV_ADMIT_USD, "60")
    with pytest.raises(
        BudgetStop, match="541 calls reach 540"
    ):  # the calls ceiling is still 540
        b.admit(expected_usd=1.0)
    monkeypatch.setenv(budget.ENV_ADMIT_CALLS, "900")
    b.admit(expected_usd=1.0)
    with pytest.raises(BudgetStop, match=r"is over 60\.0 USD"):
        b.admit(
            expected_usd=40.0
        )  # a raised ceiling is still a ceiling, named in the message


def test_the_failed_case_limit_override(monkeypatch):
    monkeypatch.setenv(budget.ENV_MAX_FAILED_CASES, "7")
    b = Budget()
    for _ in range(6):
        b.case_failed()  # the default limit of 2 would have stopped the suite
    with pytest.raises(BudgetStop, match="7 cases failed"):
        b.case_failed()


@pytest.mark.parametrize("raw", ["nan", "inf", "-inf"])
def test_a_non_finite_cost_limit_raises_instead_of_disabling_the_cap(raw, monkeypatch):
    monkeypatch.setenv(budget.ENV_CAP_USD, raw)
    with pytest.raises(ValueError, match="not a finite number"):
        budget.limit(budget.ENV_CAP_USD, budget.CAP_USD)


@pytest.mark.parametrize("name", LIMIT_VARIABLES)
def test_a_value_that_does_not_parse_raises_naming_the_variable(name, monkeypatch):
    monkeypatch.setenv(name, "lots")
    with pytest.raises(ValueError, match=name):
        budget.limit(name, 1.0 if name.endswith("_USD") else 1)
    # the call sites read it, so a bad value stops the check; it never falls back to the default
    with pytest.raises(ValueError, match=name):
        b = Budget()
        b.record(summary())
        b.admit(1.0)
        b.case_failed()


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
        self.path = Path(__file__)  # the hook also orders items by their file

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


# --- the guide agrees with the code (issue 1218) -------------------------------------------------

GUIDE = (
    Path(__file__).resolve().parents[2] / "docs" / "developer-guide" / "paid-tests.md"
)


def caps_section() -> str:
    return GUIDE.read_text().split("\n## The caps\n", 1)[1].split("\n## ", 1)[0]


def test_the_guides_caps_table_is_the_codes():
    rows = re.findall(
        r"^\| ([^|]+?) \| (\d+(?:\.\d+)?)(?: USD| \([^)|]*\))? \|$",
        caps_section(),
        re.M,
    )
    assert [(label, float(value)) for label, value in rows] == [
        ("Hard stop on cost", budget.CAP_USD),
        ("Hard stop on model calls", budget.CAP_CALLS),
        (
            "A case may start only if spent + expected cost is at most "
            "(the suite passes no in-flight reserve)",
            budget.ADMIT_USD,
        ),
        ("A case may start only if the calls so far are under", budget.ADMIT_CALLS),
        ("Failed cases that stop the suite", budget.MAX_FAILED_CASES),
        ("Retries in the whole suite (harness failures only)", budget.MAX_RETRIES),
    ]


def test_the_guides_expected_cost_sentence_is_the_harness_table():
    (listed,) = re.findall(
        r"\(`EXPECTED_USD` in `harness\.py`: ([^)]*)\)", caps_section()
    )
    costs = re.findall(r"(C\d) (\d+(?:\.\d+)?)", listed)
    assert len(costs) == len(harness.EXPECTED_USD)
    assert {case: float(usd) for case, usd in costs} == harness.EXPECTED_USD


def test_the_guide_names_exactly_the_override_variables():
    assert set(re.findall(r"IRONCLAUDE_PAID_[A-Z_]+", caps_section())) == {
        budget.ENV_CAP_USD,
        budget.ENV_CAP_CALLS,
        budget.ENV_ADMIT_USD,
        budget.ENV_ADMIT_CALLS,
        budget.ENV_MAX_FAILED_CASES,
        "IRONCLAUDE_PAID_SPENT_USD",
        "IRONCLAUDE_PAID_SPENT_CALLS",
    }
