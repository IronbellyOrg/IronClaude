"""The side-by-side trial of Decide beside the person (issue 917): pairs and the result line.

Pure functions over plain dicts, standard library only. A results line holds hashes, option ids,
states and counts: never the words of a question or an option.
"""

from __future__ import annotations

import hashlib
import json
import re
from collections.abc import Mapping
from typing import Any

VERSION = 1
# Shipped off: one run of each pair would always be empty while the deeper paths are switched
# off (issue 917). The follow-up issue that fixes them switches the trial on.
SHADOW_ENABLED_DEFAULT = False
SHADOW_ENV = "SUPERCLAUDE_DECIDE_SHADOW"
# ledger category -> (class, complexity, the depths run side by side)
PAIRS = {
    "fact": ("F", "fact", ("standard", "quick")),
    "prior-answer": ("P", "routine", ("standard", "quick")),
    "open-decision": ("D", "open", ("standard", "quick")),
    "high-stakes": ("H", "high-stakes", ("deep", "quick")),
    "owner-only": ("N", "owner-only", ()),
}
STATES = ("READY", "PARTIAL", "EMPTY", "BLOCKED")  # a result's own states
NOT_BUILT = "not_built"


def enabled(env: Mapping[str, str]) -> bool:
    """Off when the variable is ``off`` or ``0``, else the shipped default."""
    if env.get(SHADOW_ENV, "").strip().lower() in ("off", "0"):
        return False
    return SHADOW_ENABLED_DEFAULT


def pair_of(category: Any) -> dict[str, Any] | None:
    """``{class, complexity, pair}`` of a ledger category; None for no known category."""
    found = PAIRS.get(category) if isinstance(category, str) else None
    if found is None:
        return None
    return {"class": found[0], "complexity": found[1], "pair": list(found[2])}


def short_hash(value: Any) -> str:
    """The first 16 hexadecimal characters of the sha256 of a text, or of a value as JSON."""
    text = value if isinstance(value, str) else json.dumps(value, sort_keys=True)
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


def results_name(worktree: str) -> str:
    """``<issue>-<worktree>.jsonl``; the issue is the number of an ``issue-<N>`` folder name."""
    found = re.match(r"issue-(\d+)", worktree)
    return f"{found.group(1) if found else 'noissue'}-{worktree}.jsonl"


def state_of(line: dict) -> str:
    """The state of one ``decided`` line: its ``state`` key, else what its status says."""
    if line.get("status") == "timed_out":
        return "timeout"
    if "state" in line:
        return line["state"] if line["state"] in STATES else "failed"
    return "READY" if line.get("status") == "succeeded" else "failed"


def run_of(line: dict) -> dict[str, Any]:
    """One run of the pair, from its ``decided`` line; an unknown count stays null."""
    return {
        "pipeline": line.get("pipeline"),
        "config": line.get("config"),
        "pick_option_id": line.get("pick_option_id"),
        "state": state_of(line),
        "tokens": line.get("tokens"),
        "seconds": line.get("seconds"),
    }


def not_built(pipeline: str) -> dict[str, Any]:
    """A pair member that was never built, once the coordinator gives up on it."""
    return {**run_of({"pipeline": pipeline}), "reason": NOT_BUILT}


def pending(pair: list[str], lines: list[dict]) -> list[str]:
    """The pair members with no ``decided`` line."""
    return [p for p in pair if not any(x.get("pipeline") == p for x in lines)]


def result_line(
    *,
    ask_id: str,
    question: str,
    options: list,
    category: str,
    asked_at: str | None,
    answered_at: str | None,
    human_s: int | None,
    human: str | None,
    runs: list[dict],
    reason: str | None = None,
) -> dict[str, Any]:
    """The line of one answered ask; ``reason`` says why ``runs`` is empty."""
    kind = pair_of(category) or {}
    line = {
        "v": VERSION,
        "ask_hash": short_hash(ask_id),
        "question_hash": short_hash(question),
        "options_hash": short_hash(options),
        **kind,
        "asked_at": asked_at,
        "answered_at": answered_at,
        "human_s": human_s,
        "human": human,
        "runs": runs,
    }
    if reason:
        line["reason"] = reason
    return line
