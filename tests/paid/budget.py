"""The two switches and the cost and call counter of the paid suite (issue 980, decision record 5).

The plan fixes a hard cap of 25 USD and 600 calls (including at most 2 retries) and no Opus model.
This module only counts and stops; it starts no session and spends nothing. The caps:

* admission: a case starts only if spent + expected cost + the in-flight reserve is at most 22 USD
  and the calls so far are under 540;
* hard stop: 25 USD or 600 calls, any model id containing ``opus``, an unknown cost (fail closed),
  and two failed cases;
* retries: at most 2 in the whole suite, for harness failures only.

Cost and model ids are read from a session transcript the way the decision record found them:
``message.model`` on every assistant record, ``totalCostUSD`` and ``hasUnknownModelCost`` on the
last ``cost-state`` record, and the larger of the assistant-record count and the ``api-request``
record count as the call count.
"""

from __future__ import annotations

import json
import math
import os
from collections.abc import Mapping
from dataclasses import dataclass, field
from pathlib import Path

ENV_SWITCH = "IRONCLAUDE_PAID_RUN"
SKIP_REASON = (
    "paid_real tests start real model sessions that cost money: they need BOTH the "
    "--paid-run option and the environment variable IRONCLAUDE_PAID_RUN=1"
)

CAP_USD = 25.0
ADMIT_USD = 22.0
CAP_CALLS = 600
ADMIT_CALLS = 540
MAX_FAILED_CASES = 2
MAX_RETRIES = 2

# Optional overrides of five limits (issue 1118: the owner lifted the budget for that issue's paid
# runs, and a cap override alone would leave admission refusing at 22 USD or 540 calls). Each one
# is read from the environment when the limit is checked, so a test can set it without importing
# the module again; unset or empty keeps the constant above. MAX_RETRIES and the no-Opus rule
# have no override.
ENV_CAP_USD = "IRONCLAUDE_PAID_CAP_USD"
ENV_CAP_CALLS = "IRONCLAUDE_PAID_CAP_CALLS"
ENV_ADMIT_USD = "IRONCLAUDE_PAID_ADMIT_USD"
ENV_ADMIT_CALLS = "IRONCLAUDE_PAID_ADMIT_CALLS"
ENV_MAX_FAILED_CASES = "IRONCLAUDE_PAID_MAX_FAILED_CASES"


def limit(name: str, default):
    """The limit ``name``: its environment value when set, else ``default``.

    The value has the type of ``default`` (float or int). A value that does not parse raises a
    ``ValueError`` that names the variable; it never falls back silently to the default, which
    would defeat the override."""
    raw = os.environ.get(name)
    if raw is None or raw.strip() == "":
        return default
    try:
        value = type(default)(raw.strip())
    except ValueError as exc:
        raise ValueError(
            f"{name}={raw!r} is not a valid {type(default).__name__}"
        ) from exc
    # nan never compares >= a spend, and inf never stops one, so either would disable the cap
    if not math.isfinite(value):
        raise ValueError(f"{name}={raw!r} is not a finite number")
    return value


def switches_on(paid_run_option: bool, env: Mapping[str, str]) -> bool:
    """True only when the option AND the environment variable are both set."""
    return bool(paid_run_option) and env.get(ENV_SWITCH) == "1"


class BudgetStop(RuntimeError):
    """The suite must stop now; the message says why."""


@dataclass(frozen=True)
class TranscriptSummary:
    calls: int
    models: frozenset[str]
    cost_usd: float | None
    unknown_cost: bool
    estimated: bool = (
        False  # True: cost comes from token counts, not from a cost-state record
    )


# Owner ruling A (2026-12-02): a running session has no cost-state record yet, so its cost is
# estimated from each assistant record's token counts with this deliberately HIGH table (USD per
# million tokens, the same for every model). It can only overcount; it is not the gateway's rate.
PRICE_PER_MTOK = {
    "input_tokens": 15.0,
    "output_tokens": 75.0,
    "cache_creation_input_tokens": 18.75,
    "cache_read_input_tokens": 1.5,
}


def estimate_usd(usage: dict) -> float:
    return sum(
        (usage.get(k) or 0) * p / 1_000_000
        for k, p in PRICE_PER_MTOK.items()
        if isinstance(usage.get(k), (int, float))
    )


def summarize_transcript(path: Path) -> TranscriptSummary:
    """Calls, model ids and cost of one session transcript; unreadable records are skipped.

    The cost is the exact last ``cost-state`` figure when one exists, else an estimate from the
    assistant records' ``usage`` (``estimated=True``)."""
    assistants = api_requests = 0
    models: set[str] = set()
    cost: float | None = None
    unknown = False
    estimate = 0.0
    seen_usage = False
    for line in Path(path).read_text(encoding="utf-8", errors="replace").splitlines():
        try:
            record = json.loads(line)
        except ValueError:
            continue
        if not isinstance(record, dict):
            continue
        kind = record.get("type")
        if kind == "assistant":
            assistants += 1
            message = record.get("message")
            model = message.get("model") if isinstance(message, dict) else None
            if isinstance(model, str):
                models.add(model)
            usage = message.get("usage") if isinstance(message, dict) else None
            if isinstance(usage, dict):
                seen_usage = True
                estimate += estimate_usd(usage)
        elif kind == "api-request":
            api_requests += 1
        elif kind == "cost-state":
            total = record.get("totalCostUSD")
            cost = float(total) if isinstance(total, (int, float)) else cost
            unknown = bool(record.get("hasUnknownModelCost"))
    calls = max(assistants, api_requests)
    if cost is None and seen_usage and not unknown:
        return TranscriptSummary(calls, frozenset(models), estimate, False, True)
    return TranscriptSummary(calls, frozenset(models), cost, unknown)


@dataclass
class Budget:
    """Running totals for the whole suite. Every ``record`` can raise ``BudgetStop``."""

    usd: float = 0.0
    calls: int = 0
    failed_cases: int = 0
    retries: int = 0
    models: set[str] = field(default_factory=set)

    def check_model(self, model: str) -> None:
        if "opus" in model.lower():
            raise BudgetStop(
                f"model id {model!r} contains 'opus': the suite uses no Opus"
            )

    def record(self, summary: TranscriptSummary) -> None:
        """Add one session. A session adds its own calls and cost on top of the totals."""
        for model in summary.models:
            self.check_model(model)
        self.models |= set(summary.models)
        if summary.unknown_cost or summary.cost_usd is None:
            raise BudgetStop(
                "a session cost is unknown (fails closed): the suite stops"
            )
        self.usd += summary.cost_usd
        self.calls += summary.calls
        cap_usd = limit(ENV_CAP_USD, CAP_USD)
        cap_calls = limit(ENV_CAP_CALLS, CAP_CALLS)
        if self.usd >= cap_usd:
            raise BudgetStop(f"cost cap reached: {self.usd:.2f} of {cap_usd} USD")
        if self.calls >= cap_calls:
            raise BudgetStop(f"call cap reached: {self.calls} of {cap_calls} calls")

    def admit(self, expected_usd: float, in_flight_reserve_usd: float = 0.0) -> None:
        """Refuse to start a case that could pass the admission ceiling."""
        admit_usd = limit(ENV_ADMIT_USD, ADMIT_USD)
        admit_calls = limit(ENV_ADMIT_CALLS, ADMIT_CALLS)
        if self.usd + expected_usd + in_flight_reserve_usd > admit_usd:
            raise BudgetStop(
                f"admission refused: {self.usd:.2f} spent + {expected_usd:.2f} expected + "
                f"{in_flight_reserve_usd:.2f} reserve is over {admit_usd} USD"
            )
        if self.calls >= admit_calls:
            raise BudgetStop(
                f"admission refused: {self.calls} calls reach {admit_calls}"
            )

    def case_failed(self) -> None:
        self.failed_cases += 1
        if self.failed_cases >= limit(ENV_MAX_FAILED_CASES, MAX_FAILED_CASES):
            raise BudgetStop(f"{self.failed_cases} cases failed: the suite stops")

    def take_retry(self) -> bool:
        """True when a retry is still allowed (and uses it); retries never erase a failure."""
        if self.retries >= MAX_RETRIES:
            return False
        self.retries += 1
        return True
