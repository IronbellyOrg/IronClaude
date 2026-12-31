"""Order the checks, send one request and read the reply.

``run`` returns a result that always holds the same ten keys. No result holds the
text, the key, the address, the server's reply or any exception text.
"""

from __future__ import annotations

import http.client
import importlib
import json
import math
import urllib.error
from collections.abc import Callable, Mapping
from pathlib import Path

from superclaude.cli.preflight.transport import (
    TIMEOUT_SECONDS,
    ReplyTooLarge,
    post,
    refusal,
)

SPEC_PATH = Path(__file__).parent / "specs" / "troubleshoot.json"

SPEC_FIELDS = frozenset(
    {
        "flag",
        "model",
        "max_chars",
        "fit_none_at_or_below",
        "fit_answer_above",
        "choice_question",
        "fit_question",
    }
)
QUESTION_FIELDS = frozenset({"name", "instructions", "criteria"})

Send = Callable[[str, str, bytes, float], bytes]


def _result(status: str, audit: str, **values: object) -> dict:
    result: dict = {
        "status": status,
        "type": None,
        "candidate": None,
        "probability": None,
        "fit_probability": None,
        "abstain": status == "abstained",
        "use_keyword_list": status in ("fallback", "error"),
        "reason": None,
        "audit": audit,
        "sent": "no",
    }
    result.update(values)
    return result


def fallback(reason: str) -> dict:
    """Nothing was sent: the keyword list decides."""
    return _result(
        "fallback", f"keyword list; preflight fallback: {reason}", reason=reason
    )


def error(reason: str, sent: str) -> dict:
    """Something failed: it is reported, and the keyword list decides."""
    return _result(
        "error",
        f"keyword list; preflight error: {reason}",
        reason=reason,
        sent=sent,
    )


def _load_spec() -> dict:
    spec = json.loads(SPEC_PATH.read_text(encoding="utf-8"))
    if set(spec) != SPEC_FIELDS:
        raise ValueError("spec fields")
    for name in ("choice_question", "fit_question"):
        if set(spec[name]) != QUESTION_FIELDS:
            raise ValueError("question fields")
    return spec


def _body(text: str, spec: dict) -> bytes:
    questions = {
        spec[name]["name"]: {
            "type": kind,
            "instructions": spec[name]["instructions"],
            "criteria": spec[name]["criteria"],
        }
        for name, kind in (("choice_question", "choice"), ("fit_question", "noul"))
    }
    request = {
        "model": spec["model"],
        "state": {"prompt": text},
        "questions": questions,
    }
    return json.dumps(request, separators=(",", ":")).encode("utf-8")


def _probability(value: object) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError("not a number")
    if not math.isfinite(value) or not 0 <= value <= 1:
        raise ValueError("not a probability")
    return value


def _require(condition: bool) -> None:
    if not condition:
        raise ValueError("the reply does not count")


def _read_reply(raw: bytes, spec: dict) -> tuple[str, float, float]:
    """(top type, its probability, the "does any type fit" value), or raise."""
    reply = json.loads(raw)
    _require(reply["model"] == spec["model"])
    answers = reply["answers"]
    choice_name = spec["choice_question"]["name"]
    fit_name = spec["fit_question"]["name"]
    _require(set(answers) == {choice_name, fit_name})
    answer, fit = answers[choice_name], answers[fit_name]
    _require(answer["type"] == "choice" and fit["type"] == "noul")
    options = set(spec["choice_question"]["criteria"])
    _require(answer["choice"] in options)
    probabilities = answer["probabilities"]
    _require(set(probabilities) == options)
    values = [_probability(value) for value in probabilities.values()]
    _require(abs(sum(values) - 1) <= 0.02 + 1e-9)  # 0.98 and 1.02 count
    top = probabilities[answer["choice"]]
    _require(top == max(values))
    return answer["choice"], top, _probability(fit["noul"])


def run(
    text: str,
    *,
    override: str | None = None,
    env: Mapping[str, str],
    send: Send = post,
) -> dict:
    """Ask Jev for the problem type of ``text``. The first check that matches stops."""
    sent = "no"
    try:
        if override:
            return _result("overridden", "user", type=override)
        spec = _load_spec()
        if not text.strip():
            return fallback("no_description")
        if len(text) > spec["max_chars"]:
            return fallback("too_long")
        screen = importlib.import_module("superclaude.cli.preflight.screen")
        if screen.secret_like(text):
            return fallback("secret_like")
        url, key = env.get("JEV_API_URL", ""), env.get("JEV_API_KEY", "")
        refused = refusal(url, key)
        if refused:
            return fallback(refused)
        body = _body(text, spec)
        sent = "unknown"
        try:
            raw = send(url, key, body, TIMEOUT_SECONDS)
        except urllib.error.HTTPError as failure:  # a redirect included
            return error(f"http_{failure.code}", "yes")
        except ReplyTooLarge:
            return error("bad_reply", "yes")
        except http.client.IncompleteRead:
            return error("connection_lost", "yes")
        except urllib.error.URLError as failure:
            timed_out = isinstance(failure.reason, TimeoutError)
            return error("timeout" if timed_out else "connection_failed", sent)
        except TimeoutError:
            return error("timeout", sent)
        except Exception:
            return error("connection_failed", sent)
        try:
            candidate, probability, fit = _read_reply(raw, spec)
        except Exception:
            return error("bad_reply", "yes")
        values = {
            "candidate": candidate,
            "probability": probability,
            "fit_probability": fit,
            "sent": "yes",
        }
        if fit > spec["fit_answer_above"]:
            audit = f"preflight p={probability:.2f}"
            return _result("answered", audit, type=candidate, **values)
        reason = "none_fit" if fit <= spec["fit_none_at_or_below"] else "unsure"
        audit = f"preflight abstained p={probability:.2f}"
        return _result("abstained", audit, reason=reason, **values)
    except Exception:
        return error("internal", sent)
