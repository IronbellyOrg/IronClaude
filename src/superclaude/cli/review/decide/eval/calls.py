"""Call rows and the run-state file (CORE layer, standard library only).

Requirements: FR-A-017 (the `models.jsonl` row), FR-A-102 (completion records, interrupted
calls), FR-A-105 (`score` refuses while a call is pending or running), RV-10 (the run-state
file has one owner for its format: this module; the supervisor writes it, `score` reads it).

`read_calls(models_path)` is the only way the CORE layer reads model evidence. It accepts
two forms in one file, one JSON object per line:

- the FR-A-017 row: the 16 keys of `ROW_FIELDS`, with `status` and `proof` taking the
  values of the review telemetry `call_evidence` group;
- a `review-telemetry/1` record that carries a `call_evidence` group (a `reviewer_run`).
  A telemetry record without that group is not a call row and is left out. Its fields
  are mapped onto the FR-A-017 names; names the record cannot supply are null.

Every returned dict has the 16 FR-A-017 keys plus `form` (`"models.jsonl"` or
`"review-telemetry/1"`). Nothing is repaired: a bad row raises `CallsError`.

The run-state file `run-state.json` has one entry per call attempt:

    {"schema": "decide-eval-run-state/1", "study_id": "...", "freeze_root": "...",
     "calls": [{"call_id", "arm_id", "case_id", "repeat", "unit", "attempt", "state",
                "updated_at"}]}

`unit` names the call's place in its cell (`v0`, `seat-1`, `chair`, ...); a retry is a new
entry with the same unit and a higher `attempt`. `state` is one of `CALL_STATES`. The
effective state of a unit is the state of its highest attempt.
"""

from __future__ import annotations

import json
import os
import tempfile
from pathlib import Path
from typing import Any

ROW_FIELDS = (
    "run_id",
    "config",
    "role",
    "call_id",
    "requested_model",
    "launched_model",
    "served_model",
    "proof",
    "status",
    "effort",
    "proxy_slot",
    "seconds",
    "tokens_in",
    "tokens_out",
    "outcome",
    "evidence_ref",
)
ROLES = ("v0", "seat", "chair", "judge", "reader")
# Values of the telemetry `call_evidence` group (src/superclaude/cli/review/telemetry.py);
# a test pins these copies against the telemetry module.
PROOFS = ("gateway", "transcript", "label-only", "none")
STATUSES = ("served", "substituted", "unserved", "unknown")
TELEMETRY_SCHEMA = "review-telemetry/1"
DECIDE_SCHEMA = "decide-models/1"  # the pipeline's own rows

RUN_STATE_FILE = "run-state.json"
RUN_STATE_SCHEMA = "decide-eval-run-state/1"
CALL_STATES = (
    "pending",
    "running",
    "complete-valid",
    "complete-invalid",
    "interrupted",
)
OPEN_STATES = ("pending", "running")  # FR-A-105: these block `score`
_ENTRY_KEYS = ("call_id", "arm_id", "case_id", "repeat", "unit", "attempt", "state")


class CallsError(Exception):
    """A bad row or run-state file; `code` is the label printed on exit 1."""

    def __init__(self, message: str, code: str = "E-CALLS") -> None:
        super().__init__(message)
        self.code = code


# ---------------------------------------------------------------- models.jsonl


def _is_count(value: Any) -> bool:
    return value is None or (
        isinstance(value, int) and not isinstance(value, bool) and value >= 0
    )


def _is_number(value: Any) -> bool:
    return value is None or (
        isinstance(value, (int, float)) and not isinstance(value, bool)
    )


def _check_evidence(where: str, proof: Any, status: Any) -> None:
    if proof not in PROOFS:
        raise CallsError(
            f"{where}: proof must be one of {', '.join(PROOFS)}", "E-CALLS-ROW"
        )
    if status not in STATUSES:
        raise CallsError(
            f"{where}: status must be one of {', '.join(STATUSES)}", "E-CALLS-ROW"
        )


def _row_form(where: str, obj: dict[str, Any]) -> dict[str, Any]:
    missing = [k for k in ROW_FIELDS if k not in obj]
    if missing:
        raise CallsError(f"{where}: missing field {', '.join(missing)}", "E-CALLS-ROW")
    _check_evidence(where, obj["proof"], obj["status"])
    for key in ("call_id", "requested_model", "launched_model"):
        if not (isinstance(obj[key], str) and obj[key]):
            raise CallsError(
                f"{where}: {key} must be a non-empty string", "E-CALLS-ROW"
            )
    if obj["role"] not in ROLES:
        raise CallsError(
            f"{where}: role must be one of {', '.join(ROLES)}", "E-CALLS-ROW"
        )
    if not (_is_count(obj["tokens_in"]) and _is_count(obj["tokens_out"])):
        raise CallsError(
            f"{where}: tokens must be non-negative integers or null", "E-CALLS-ROW"
        )
    if not _is_number(obj["seconds"]):
        raise CallsError(f"{where}: seconds must be a number or null", "E-CALLS-ROW")
    row = {k: obj[k] for k in ROW_FIELDS}
    row["form"] = "models.jsonl"
    return row


def _group(rec: dict[str, Any], name: str) -> dict[str, Any]:
    sub = rec.get(name)
    return sub if isinstance(sub, dict) else {}


def _telemetry_form(where: str, rec: dict[str, Any]) -> dict[str, Any] | None:
    evidence = rec.get("call_evidence")
    if evidence is None:
        return None
    if not isinstance(evidence, dict) or any(
        k not in evidence for k in ("served_model", "proof", "status")
    ):
        raise CallsError(
            f"{where}: call_evidence needs served_model, proof and status",
            "E-CALLS-ROW",
        )
    _check_evidence(where, evidence["proof"], evidence["status"])
    model, cost = _group(rec, "model"), _group(rec, "cost")
    row: dict[str, Any] = dict.fromkeys(ROW_FIELDS)
    row.update(
        run_id=rec.get("run_id"),
        call_id=rec.get("record_id"),
        requested_model=model.get("resolved"),
        launched_model=model.get("launch"),
        served_model=evidence["served_model"],
        proof=evidence["proof"],
        status=evidence["status"],
        seconds=cost.get("wall_s"),
        tokens_in=cost.get("tokens_in"),
        tokens_out=cost.get("tokens_out"),
    )
    row["form"] = TELEMETRY_SCHEMA
    return row


def _decide_form(where: str, obj: dict[str, Any]) -> dict[str, Any]:
    """A `decide-models/1` row of the pipeline: `wall_s` is `seconds`, `call_evidence` is
    flattened, the attempt id is the call id. The row has no `role`: it counts as a seat."""
    mapped = {
        **dict.fromkeys(ROW_FIELDS),
        **{k: obj.get(k) for k in ROW_FIELDS if k in obj},
        **_group(obj, "call_evidence"),
        "role": "seat",
        "call_id": obj.get("attempt_id"),
        "launched_model": _group(obj, "launched").get("picker_id"),
        "seconds": obj.get("wall_s"),
    }
    row = _row_form(where, mapped)
    row["form"] = DECIDE_SCHEMA
    return row


def read_calls(models_path: str | os.PathLike[str]) -> list[dict[str, Any]]:
    """Every call row of a `models.jsonl` file (the forms above and the pipeline's
    `decide-models/1`), in file order."""
    path = Path(models_path)
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except OSError as exc:
        raise CallsError(f"cannot read {path}: {exc}", "E-CALLS-READ") from exc
    rows: list[dict[str, Any]] = []
    for number, line in enumerate(lines, start=1):
        if not line.strip():
            continue
        where = f"{path.name}:{number}"
        try:
            obj = json.loads(line)
        except json.JSONDecodeError as exc:
            raise CallsError(f"{where}: not JSON ({exc})", "E-CALLS-ROW") from exc
        if not isinstance(obj, dict):
            raise CallsError(f"{where}: not a JSON object", "E-CALLS-ROW")
        if obj.get("schema_version") == TELEMETRY_SCHEMA:
            row = _telemetry_form(where, obj)
            if row is not None:
                rows.append(row)
        elif obj.get("schema") == DECIDE_SCHEMA:
            rows.append(_decide_form(where, obj))
        else:
            rows.append(_row_form(where, obj))
    return rows


# ---------------------------------------------------------------- run-state file


def new_run_state(study_id: str, freeze_root: str) -> dict[str, Any]:
    """An empty run-state object for a study."""
    return {
        "schema": RUN_STATE_SCHEMA,
        "study_id": study_id,
        "freeze_root": freeze_root,
        "calls": [],
    }


def _is_index(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool) and value >= 1


def validate_run_state(obj: Any) -> list[str]:
    """Problems with a run-state object (empty when valid)."""
    if not isinstance(obj, dict):
        return ["run state is not a JSON object"]
    problems: list[str] = []
    if obj.get("schema") != RUN_STATE_SCHEMA:
        problems.append(f"schema must be {RUN_STATE_SCHEMA!r}")
    if not (isinstance(obj.get("freeze_root"), str) and obj["freeze_root"]):
        problems.append("freeze_root must be a non-empty string")
    calls = obj.get("calls")
    if not isinstance(calls, list):
        return [*problems, "calls must be a list"]
    seen: set[Any] = set()
    for i, entry in enumerate(calls):
        where = f"calls[{i}]"
        if not isinstance(entry, dict):
            problems.append(f"{where} is not an object")
            continue
        problems.extend(f"{where} lacks {k}" for k in _ENTRY_KEYS if k not in entry)
        if entry.get("state") not in CALL_STATES:
            problems.append(f"{where}: state must be one of {', '.join(CALL_STATES)}")
        problems.extend(
            f"{where}: {k} must be an integer of 1 or more"
            for k in ("repeat", "attempt")
            if k in entry and not _is_index(entry[k])
        )
        if entry.get("call_id") in seen:
            problems.append(f"{where}: duplicate call_id {entry.get('call_id')}")
        seen.add(entry.get("call_id"))
    return problems


def read_run_state(path: str | os.PathLike[str]) -> dict[str, Any]:
    """The run-state file; a missing or invalid file raises `CallsError` (`E-NO-RUN-STATE`,
    `E-RUN-STATE`). Scoring never proceeds without it."""
    p = Path(path)
    try:
        text = p.read_text(encoding="utf-8")
    except OSError as exc:
        raise CallsError(
            f"run-state file is missing or unreadable: {p} ({exc})", "E-NO-RUN-STATE"
        ) from exc
    try:
        obj = json.loads(text)
    except json.JSONDecodeError as exc:
        raise CallsError(f"{p}: not JSON ({exc})", "E-RUN-STATE") from exc
    problems = validate_run_state(obj)
    if problems:
        raise CallsError(f"{p}: " + "; ".join(problems), "E-RUN-STATE")
    return obj


def write_run_state(path: str | os.PathLike[str], state: dict[str, Any]) -> None:
    """Write the run-state file atomically (temporary name, then rename)."""
    problems = validate_run_state(state)
    if problems:
        raise CallsError("; ".join(problems), "E-RUN-STATE")
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=p.parent, prefix=p.name + ".", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            handle.write(json.dumps(state, indent=2, sort_keys=True) + "\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp, p)
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise


def record_call(state: dict[str, Any], entry: dict[str, Any]) -> None:
    """Add a call entry or replace the entry with the same `call_id` (in memory)."""
    for i, old in enumerate(state["calls"]):
        if old["call_id"] == entry["call_id"]:
            state["calls"][i] = dict(entry)
            return
    state["calls"].append(dict(entry))


def effective_units(
    state: dict[str, Any],
) -> dict[tuple[str, str, int], dict[str, dict[str, Any]]]:
    """`{(arm_id, case_id, repeat): {unit: entry of the highest attempt}}`."""
    cells: dict[tuple[str, str, int], dict[str, dict[str, Any]]] = {}
    for entry in state["calls"]:
        units = cells.setdefault(
            (entry["arm_id"], entry["case_id"], entry["repeat"]), {}
        )
        old = units.get(entry["unit"])
        if old is None or entry["attempt"] > old["attempt"]:
            units[entry["unit"]] = entry
    return cells


def blocking_calls(state: dict[str, Any]) -> list[dict[str, Any]]:
    """Entries that block scoring: any entry still pending or running (FR-A-105), and any
    unit whose effective (latest attempt) state is interrupted (FR-A-102: an interrupted
    call blocks scoring until a retry under FR-A-103 supersedes it)."""
    blocked = [e for e in state["calls"] if e["state"] in OPEN_STATES]
    for units in effective_units(state).values():
        blocked.extend(e for e in units.values() if e["state"] == "interrupted")
    return blocked
