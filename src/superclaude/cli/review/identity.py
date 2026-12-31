"""The identity record of one started reviewer: asked for, answered by, how we know.

One definition for the manifest, the usage log, reflect and the document loop. ``proof`` and
``status`` take the values of ``telemetry``. The answering model comes only from the gateway
proxy's ``AGENT`` lines, never from a reviewer's own words. Standard library only.
"""

from __future__ import annotations

import json
import re
import time
from collections.abc import Iterable, Iterator, Mapping
from contextlib import contextmanager
from pathlib import Path
from typing import Any

from superclaude.cli.engine.digest import sha256_hex
from superclaude.cli.review import telemetry as tel
from superclaude.cli.review.panel import sha256_json
from superclaude.cli.review.proxy_log import AGENT_LINE, proxy_slice, same_model

FIELDS = (
    "requested_model",
    "served_model",
    "served_models",
    "proof",
    "status",
    "reason",
    "fallback_used",
    "fallback_from",
    "agent_id",
)
# A short name asks for a model class, not one model.
SHORT_NAMES = ("sonnet", "haiku", "opus")
# The usage-log step of a reflect review before work starts.
REFLECT_STEP = "reflect-pre"
# The proxy writes its line after the reply has passed, so a record waits this long for it.
LOG_WAIT_S = 5.0

_GATEWAY, _NONE = tel.EVIDENCE_PROOFS[0], tel.EVIDENCE_PROOFS[-1]
_SERVED, _SUBSTITUTED, _, _UNKNOWN = tel.EVIDENCE_STATUSES
_FAMILY = re.compile(r"claude-([a-z]+)-")
_ONE_M = re.compile(r"\[1m\]$")


class IdentityError(ValueError):
    """A record that cannot be stored beside the records already there."""


def model_class(model: str, tiers: Mapping[str, Any]) -> str | None:
    """The class of a model: the model list's, else the family of a Claude name."""
    name = _ONE_M.sub("", model.strip())
    listed = tiers.get("classes", {}).get(name)
    if listed:
        return str(listed)
    family = _FAMILY.match(name)
    return family.group(1) if family else None


def _answers(requested: str, served: str, tiers: Mapping[str, Any]) -> bool:
    if requested in SHORT_NAMES:
        return model_class(served, tiers) == requested
    return same_model(requested, served)


def served_identity(
    log_text: str | None,
    agent_id: str | None,
    requested_model: str,
    tiers: Mapping[str, Any],
) -> dict[str, Any]:
    """Which model answered one agent, from that agent's ``AGENT`` lines only.

    Names are kept without the ``[1m]`` context mark, which names no other model.
    """
    names = [
        _ONE_M.sub("", m.group(2))
        for m in AGENT_LINE.finditer(log_text or "")
        if m.group(1) == agent_id
    ]
    known = list(dict.fromkeys(name for name in names if name != "unknown"))
    model, proof, status, reason = None, _NONE, _UNKNOWN, ""
    if not requested_model:
        reason = "no requested model"
    elif other := [n for n in known if not _answers(requested_model, n, tiers)]:
        model, proof, status = other[0], _GATEWAY, _SUBSTITUTED
    elif not names:
        reason = "no AGENT line for the agent id"
    elif "unknown" in names:
        reason = "a reply named no model"
    else:
        model, proof, status = known[0], _GATEWAY, _SERVED
        # A name the usage log refuses is kept here and stored as null there; the log could
        # then not say "served", so the record does not say it either.
        if not tel._is_label(model):
            status = _SUBSTITUTED
    return {
        "served_model": model,
        "served_models": known,
        "proof": proof,
        "status": status,
        "reason": reason,
    }


def fallback(
    seat: Mapping[str, Any] | None,
    requested_model: str,
    status: str,
    replaced_panel: bool = False,
) -> tuple[str, str | None]:
    """``(fallback_used, fallback_from)`` of one reviewer.

    ``seat`` is its entry of the panel resolution, or None for a reviewer outside a panel. A
    random seat's ``fallback_depth`` is only the position of the drawn model, so it is not read.
    """
    seat = seat or {}
    first = seat.get("seat_first_model")
    below = seat.get("strategy") == "fixed" and (
        first != requested_model if first else bool(seat.get("fallback_depth"))
    )
    if seat.get("stand_in") or below:
        return "yes", first
    if status == _SUBSTITUTED:
        return "yes", requested_model
    if replaced_panel:
        return "yes", None
    return ("no" if status == _SERVED else "unknown"), None


def build_record(
    requested_model: str,
    agent_id: str | None,
    served: Mapping[str, Any],
    seat: Mapping[str, Any] | None = None,
    replaced_panel: bool = False,
) -> dict[str, Any]:
    """The nine fields of one identity record; ``served`` is ``served_identity``'s result."""
    used, was = fallback(seat, requested_model, served["status"], replaced_panel)
    return {
        "requested_model": requested_model,
        **served,
        "fallback_used": used,
        "fallback_from": was,
        "agent_id": agent_id,
    }


def telemetry_run_id(run_id: str) -> str:
    """``run_id`` when the usage log accepts it, else a safe form that stays distinct."""
    if tel._is_label(run_id):
        return run_id
    safe = re.sub(r"[^A-Za-z0-9._-]", "-", run_id)[:51]
    return f"{safe}-{sha256_hex(run_id.encode('utf-8'))[:12]}"


def row_id(
    run_id: str, step: str, round_: int, reviewer_id: str, attempt: int | str
) -> str:
    """The id of one call's usage-log row; made from the original run id."""
    key = json.dumps([run_id, step, round_, reviewer_id, attempt])
    return sha256_hex(key.encode("utf-8"))


def distinct_models(records: Iterable[Mapping[str, Any]]) -> dict[str, Any]:
    """How many models were asked for and how many answered; "unknown" when any is."""
    rows = list(records)
    asked = {_ONE_M.sub("", r["requested_model"]) for r in rows if r["requested_model"]}
    served = [r["served_model"] for r in rows]
    return {
        "requested": len(asked),
        "served": len(set(served)) if all(served) else "unknown",
    }


def class_result(
    records: Iterable[Mapping[str, Any]],
    tiers: Mapping[str, Any],
    author_class: str | None = None,
) -> dict[str, Any]:
    """The model classes of the finished reviewers, and whether the class floor is unmet.

    A proved answer counts with the class that answered, any other with the class asked
    for. Fewer than 2 classes, or a proved answer in the author's class, is unmet.
    """
    classes: set[str] = set()
    author_answered = False
    for record in records:
        if record.get("completion", "complete") != "complete":
            continue
        asked = record["requested_model"]
        if record["proof"] == _GATEWAY:
            served = record["served_model"] or ""
            found = model_class(served, tiers)
            if author_class is not None:
                answered = record.get("served_models") or [served]
                author_answered |= any(
                    model_class(name, tiers) == author_class for name in answered
                )
        elif asked in SHORT_NAMES:
            found = asked
        else:
            found = model_class(asked, tiers)
        if found:
            classes.add(found)
    return {
        "classes": sorted(classes),
        "floor_unmet": len(classes) < 2 or author_answered,
    }


def _label(value: Any) -> Any:
    return value if tel._is_label(value) else None


def telemetry_row(
    *,
    run_id: str,
    step: str,
    round_: int,
    reviewer_id: str,
    attempt: int | str,
    record: Mapping[str, Any],
    resolution: Mapping[str, Any] | None = None,
    seat: Mapping[str, Any] | None = None,
    launch: str | None = None,
    context: Mapping[str, Any] | None = None,
) -> dict[str, Any]:
    """The usage-log row of one call. What this command does not know stays null."""
    resolution, seat = resolution or {}, seat or {}
    row: dict[str, Any] = {
        "schema_version": tel.SCHEMA_VERSION,
        "kind": "reviewer_run",
        "record_id": row_id(run_id, step, round_, reviewer_id, attempt),
        "ts_utc": tel.now_utc(),
        "run_id": telemetry_run_id(run_id),
        "step": step,
        "round": round_,
        "reviewer_id": reviewer_id,
    }
    for group, keys in tel.REVIEWER_GROUPS.items():
        row[group] = dict.fromkeys(keys)
    row["output"]["by_severity"] = dict.fromkeys(tel.SEVERITIES)
    for key in row["panel"]:
        row["panel"][key] = resolution.get(key)
    for key in row["slot"]:
        row["slot"][key] = seat.get(key)
    row["model"].update(resolved=record["requested_model"] or None, launch=launch)
    row["task"]["review_kind"] = resolution.get("review_kind")
    row["context"] = dict(context or {})
    row["call_evidence"] = {
        "served_model": _label(record["served_model"]),
        "proof": record["proof"],
        "status": record["status"],
    }
    row["model_identity"] = {
        "attempt": attempt if isinstance(attempt, int) else None,
        "agent_id": _label(record["agent_id"]),
        "fallback_used": record["fallback_used"],
        "fallback_from": _label(record["fallback_from"]),
        "served_count": len(record["served_models"]),
    }
    return row


# ---------------------------------------------------------------- the run folder


@contextmanager
def locked(out: str | Path) -> Iterator[None]:
    """One writer at a time for the identity records of one run folder."""
    import fcntl  # absent on some platforms; this module loads with the command line

    folder = Path(out) / "panel"
    folder.mkdir(parents=True, exist_ok=True)
    with open(folder / ".identity.lock", "a", encoding="utf-8") as handle:
        fcntl.flock(handle, fcntl.LOCK_EX)
        yield


def telemetry_dir(out: str | Path) -> Path:
    return Path(out) / "panel" / "telemetry"


def read_resolution(path: str | Path) -> dict[str, Any]:
    """The saved `review panel resolve` output; empty when there is none."""
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except FileNotFoundError:
        return {}
    except (OSError, ValueError) as exc:
        raise IdentityError(f"cannot read {path}: {exc}") from exc
    if not isinstance(data, dict):
        raise IdentityError(f"{path} must hold a JSON object")
    return data


def seat_of(resolution: Mapping[str, Any], reviewer_id: str) -> dict[str, Any] | None:
    for seat in resolution.get("reviewers") or []:
        if isinstance(seat, dict) and seat.get("reviewer_id") == reviewer_id:
            return seat
    return None


def require_same_tiers(
    resolution: Mapping[str, Any], tiers: Mapping[str, Any]
) -> Mapping[str, Any]:
    """``tiers``, which must be the model list the reviewers were resolved with: their
    classes come from it."""
    saved = resolution.get("tiers_sha256")
    if saved and saved != sha256_json(tiers):
        raise IdentityError(
            "the model list in effect is not the one the reviewers were resolved with: "
            "set SUPERCLAUDE_REVIEW_TIERS to the file `review panel resolve` used"
        )
    return tiers


def launch_name(seat: Mapping[str, Any] | None) -> str | None:
    """The agent name of an agent route, else the alias the seat starts on."""
    seat = seat or {}
    return (seat.get("launch_route") or {}).get("name") or seat.get("launch")


def _wait_for_log(agent_id: str) -> str | None:
    end = time.monotonic() + LOG_WAIT_S
    while True:
        try:
            text = proxy_slice(agent_id)
        except OSError:
            return None  # an unreadable log proves nothing: the record says unknown
        if (text and AGENT_LINE.search(text)) or time.monotonic() >= end:
            return text
        time.sleep(0.1)


def observe(
    requested_model: str,
    agent_id: str | None,
    tiers: Mapping[str, Any],
    *,
    seat: Mapping[str, Any] | None = None,
    replaced_panel: bool = False,
    failure_reason: str | None = None,
) -> dict[str, Any]:
    """A new record: the answering model is read from the proxy log, never given."""
    if agent_id is not None and not (agent_id and tel._is_label(agent_id)):
        raise IdentityError("an agent id is 1 to 64 letters, digits, '.', '_' or '-'")
    if failure_reason is not None and not (
        failure_reason and tel._is_label(failure_reason)
    ):
        raise IdentityError("a failure reason is a short code without spaces")
    log = _wait_for_log(agent_id) if agent_id else None
    served = served_identity(log, agent_id, requested_model, tiers)
    if not agent_id:
        served["reason"] = "no agent id"
    if failure_reason:
        served["reason"] = failure_reason
    return build_record(requested_model, agent_id, served, seat, replaced_panel)


def read_rows(out: str | Path, run_id: str) -> list[dict[str, Any]]:
    """The usage-log rows of one run in this folder."""
    name = f"{telemetry_run_id(run_id)}.jsonl"
    rows = []
    for path in sorted((telemetry_dir(out) / "records").glob(f"*/*/{name}")):
        for line in path.read_text(encoding="utf-8").splitlines():
            try:
                row = json.loads(line)
            except ValueError:
                continue
            if isinstance(row, dict):
                rows.append(row)
    return rows


def _agent_of(row: Mapping[str, Any]) -> str | None:
    return (row.get("model_identity") or {}).get("agent_id")


def row_is_new(rows: Iterable[Mapping[str, Any]], row: Mapping[str, Any]) -> bool:
    """Whether ``row`` still has to be appended; raises when it conflicts with a stored row.

    The usage-log loader silently ignores a second row under one id, so the writer checks here.
    """
    agent = _agent_of(row)
    new = True
    for old in rows:
        if old.get("record_id") == row["record_id"]:
            if _agent_of(old) != agent:
                raise IdentityError(
                    f"{row['reviewer_id']!r} already has a usage-log row for another agent id"
                )
            new = False
        elif (
            agent
            and _agent_of(old) == agent
            and old.get("round") == row["round"]
            and old.get("reviewer_id") != row["reviewer_id"]
        ):
            raise IdentityError(
                f"agent id {agent!r} already belongs to reviewer {old.get('reviewer_id')!r}"
            )
    return new


def append_row(out: str | Path, row: dict[str, Any]) -> None:
    tel.append_record(telemetry_dir(out), row)
