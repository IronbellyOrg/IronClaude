"""Call validity of the grader evaluation (issue 1438).

The Decide evaluation's `evidence.capture` is used unchanged (its files are hash-frozen for other
studies). Two of its rules do not fit this study, and this module corrects them, narrowly:

- A2 (no `REQUEST alias=` line): a model that is not from Claude is asked through its gateway
  picker name, so the proxy logs one `alias=<launched> -> real=<requested>` line per request.
  Matching lines are accepted, also more than one (the client resends after a brief server
  error); one line naming any other pair keeps the call INVALID. A1 still needs exactly one
  served line. A Claude model keeps its own name, so any alias line stays INVALID for it.
- I1 and I3 (served name differs): the server reports `grok-4.7` as `grok-4.7-build`. Exactly
  that pair is accepted, only here, and the raw served name is kept in the rows.

A Claude model is launched under its own name (the picker name exists only for others).
"""

from __future__ import annotations

import re
from collections.abc import Callable
from pathlib import Path
from typing import Any

from superclaude.cli.review.decide.eval import evidence

SERVED_SYNONYMS = {"grok-4.7": "grok-4.7-build"}
_ALIAS_LINE = re.compile(
    r"^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d REQUEST alias=(\S+) -> real=(\S+)[ \t\r]*$", re.M
)


def is_native_model(model: str) -> bool:
    """The gateway skill's own rule: Claude models keep their id (no picker name)."""
    module = evidence._models_module(str(evidence.PACKAGED_SUPPORT_DIR))
    return bool(module.is_native_model(model))


def launch_id(model: str) -> str:
    """The `--model` id of a call."""
    return model if is_native_model(model) else evidence.gateway_alias(model)


def expected_alias_line(log_path: Path | str, requested: str, launched: str) -> bool:
    """True when every `REQUEST alias=` line of the log maps the launched name to the requested
    model, for a model that is not from Claude."""
    if is_native_model(requested):
        return False
    count = evidence.read_log(log_path)[1]
    if count < 1:
        return False
    found = _ALIAS_LINE.findall(
        Path(log_path).read_text(encoding="utf-8", errors="replace")
    )
    return found == [(evidence.normalize(launched), requested)] * count


def accepted_synonym(log_path: Path | str, requested: str) -> bool:
    """True when the log's only served line is the accepted server name of the requested model."""
    served = evidence.read_log(log_path)[0]
    synonym = SERVED_SYNONYMS.get(requested)
    return (
        synonym is not None
        and len(served) == 1
        and evidence.normalize(served[0]) == synonym
    )


def with_study_rules(capture: Callable[..., Any]) -> Callable[..., Any]:
    """`capture` (the Decide evidence capture) with the two rules of this study applied."""

    def wrapped(models_path: Any, **kwargs: Any) -> Any:
        result = capture(models_path, **kwargs)
        requested, log = kwargs["requested_model"], kwargs["log_path"]
        drop: set[str] = set()
        synonym = accepted_synonym(log, requested)
        if synonym:
            drop |= {"I1", "I3"}
        if "A2" in result.rules and expected_alias_line(
            log, requested, kwargs["launched_model"]
        ):
            drop.add("A2")
        if not drop & set(result.rules):
            return result
        kept = [
            (rule, reason)
            for rule, reason in zip(result.rules, result.reasons)
            if rule not in drop
        ]
        rules = [rule for rule, _ in kept]
        retryable = bool(rules) and result.retryable
        if synonym and retryable:
            # The substitution is accepted, so only a lost or failed call is an infra fault.
            retryable = bool({"A3", "I8"} & set(rules))
        return evidence.Capture(
            result.row, not rules, rules, [reason for _, reason in kept], retryable
        )

    return wrapped
