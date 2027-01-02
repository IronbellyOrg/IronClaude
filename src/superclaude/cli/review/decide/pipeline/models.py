"""The call ledger of a Decide run: `models.jsonl`, format `decide-models/1` (Task 5).

One row per call attempt, in the names of the review telemetry's `call_evidence` group
(`superclaude.cli.review.telemetry`: `EVIDENCE_PROOFS`, `EVIDENCE_STATUSES`, `TOKEN_COUNTERS`,
read here, not edited). Standard library only; this module imports nothing of the eval package
and starts no process.

A row names the pipeline role of the call in `panel_role` and has no `role` key: the eval's own
row format uses `role` for its own five values, and Task 9 gives a `decide-models/1` row the role
`seat` there.

Files of a run folder (`--dir`):

- `reservations.jsonl`: one line per reserved call, written and synced BEFORE the call is
  dispatched. `kind` is `call` (charged against `call_cap`) or `smoke` (a preflight call, counted
  apart as `preflight_calls` and never against the cap).
- `models.jsonl`: one row per finished attempt. An attempt that was reserved and never finished
  (the run died after dispatch) gets a row with outcome `unknown` from `recover`; it is never
  repeated on its own, and a retry is a new attempt that names it in `retry_of`.
- `outputs/<attempt_id>.json`: a finished call's output, written in full under a temporary name
  and then moved into place, so a reader never sees half a file.
- `proxy-slices/<attempt_id>.log`: the proxy log lines that name the call's agent id.

A resume reuses an output only when its row is `ok`, its input digest matches and the file still
has the recorded hash (`completed_output`).
"""

from __future__ import annotations

import argparse
import fcntl
import json
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from superclaude.cli.engine.clock import TIME_FORMAT, utc_stamp
from superclaude.cli.engine.digest import sha256_hex as _sha256
from superclaude.cli.review.telemetry import (
    EVIDENCE_PROOFS,
    EVIDENCE_STATUSES,
    TOKEN_COUNTERS,
)

SCHEMA = "decide-models/1"
RESERVATIONS = "reservations.jsonl"
MODELS = "models.jsonl"
OUTPUTS = "outputs"
SLICES = "proxy-slices"
STATE_FILE = "run-state.json"  # written by `contract --run`: the stage limit and clocks
TIMED_OUT = "stage timed out"
KINDS = ("call", "smoke")
OUTCOMES = ("ok", "failed", "unknown")
INVALID_STATUSES = ("substituted", "unserved", "unknown")
_TIME_FORMAT = TIME_FORMAT
_now = utc_stamp
_STAMP = r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\S*"
_REQUEST = re.compile(rf"^{_STAMP} REQUEST alias=(\S+) -> real=(\S+)\s*$", re.M)
_RESPONSE = re.compile(rf"^{_STAMP} RESPONSE backend served model=(.*?)[ \t\r]*$", re.M)
_ONE_M = re.compile(r"\[1m\]$")
_AGENT = re.compile(rf"^{_STAMP} AGENT asked=\S+ agent=(\S+) served=(\S+)\s*$", re.M)
_AGENT_ID = re.compile(r"[A-Za-z0-9_-]{1,64}")
_SLOT = re.compile(r"^T\d+[a-z]?Model\d+$")
# The gateway answers a `grok-4.7` request as `grok-4.7-build`. Add no other name without a decision.
_SERVED_AS = {"grok-4.7": "grok-4.7-build"}


class LedgerError(Exception):
    """A refused ledger action; `token` is the short reason printed by the command."""

    def __init__(self, token: str, message: str) -> None:
        super().__init__(message)
        self.token = token


class CapReached(LedgerError):
    def __init__(self, cap: int) -> None:
        super().__init__("cap_reached", f"the call cap of {cap} is reached")


class StageTimedOut(LedgerError):
    def __init__(self, stages: list[str], limit: float) -> None:
        super().__init__(
            "stage_timed_out",
            f"{TIMED_OUT}: {', '.join(stages)} ran past the stage limit of {limit} s; no "
            "new call is reserved, and calls already running are not stopped",
        )


def elapsed(held: dict[str, Any], now: datetime | None = None) -> float:
    """Seconds a stage has been marked running, over all the times it was."""
    total = held.get("spent_s", 0)
    if "since" in held:
        since, read = (
            datetime.strptime(t, _TIME_FORMAT).replace(tzinfo=timezone.utc)
            for t in (held["since"], _now())
        )
        total += ((now or read) - since).total_seconds()
    return total


def past_limit(state: dict[str, Any]) -> list[str]:
    """The stages that ran past the limit the request set; none when it set none."""
    limit = state.get("stage_limit")
    if not isinstance(limit, (int, float)):
        return []
    return [n for n, held in state.get("stages", {}).items() if elapsed(held) > limit]


def _run_state(run: Path) -> dict[str, Any]:
    path = run / STATE_FILE
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def _read_lines(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    out = []
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            obj = json.loads(line)
        except json.JSONDecodeError as exc:
            raise LedgerError(
                "bad_file", f"{path.name}:{number} is not JSON ({exc})"
            ) from exc
        if not isinstance(obj, dict):
            raise LedgerError("bad_file", f"{path.name}:{number} is not an object")
        out.append(obj)
    return out


def _append(path: Path, obj: dict[str, Any]) -> None:
    """Append one line and sync it. A symbolic link at the path is refused."""
    path.parent.mkdir(parents=True, exist_ok=True)
    flags = os.O_WRONLY | os.O_APPEND | os.O_CREAT | getattr(os, "O_NOFOLLOW", 0)
    try:
        fd = os.open(path, flags, 0o644)
    except OSError as exc:
        raise LedgerError("cannot_write", f"cannot append to {path}: {exc}") from exc
    with os.fdopen(fd, "a", encoding="utf-8") as fh:
        fh.write(json.dumps(obj) + "\n")
        fh.flush()
        os.fsync(fh.fileno())


def _publish(path: Path, data: bytes) -> None:
    """Write `data` in full under a temporary name, then move it into place."""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f".{path.name}.{os.getpid()}.tmp")
    try:
        with open(tmp, "xb") as fh:
            fh.write(data)
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp, path)
    except BaseException:
        tmp.unlink(missing_ok=True)
        raise


class LedgerLock:
    """An exclusive lock on the run folder for the length of one read-modify-write."""

    def __init__(self, run_dir: Path) -> None:
        run_dir.mkdir(parents=True, exist_ok=True)
        self._fh = open(run_dir / ".ledger.lock", "a")  # noqa: SIM115 - closed in __exit__

    def __enter__(self) -> "LedgerLock":
        fcntl.flock(self._fh, fcntl.LOCK_EX)
        return self

    def __exit__(self, *exc: object) -> None:
        fcntl.flock(self._fh, fcntl.LOCK_UN)
        self._fh.close()


def workspace_slots(environ: dict[str, str] | None = None) -> dict[str, str]:
    """The gateway slot values of the workspace (`T*Model*` variables), sorted by name.

    The review tier file and the workspace's picker tiers are different files; the row keeps
    the workspace's own values so a later reader can tell which models a tier id meant."""
    env = os.environ if environ is None else environ
    return {k: env[k] for k in sorted(env) if _SLOT.match(k)}


def call_key(stage: str, panel_role: str, card_ids: list[str], digest: str) -> tuple:
    return (stage, panel_role, tuple(sorted(card_ids)), digest)


def _key_of(record: dict[str, Any]) -> tuple:
    return call_key(
        record.get("stage", ""),
        record.get("panel_role", ""),
        record.get("card_ids", []),
        record.get("input_digest", ""),
    )


def reservations(run_dir: str | os.PathLike[str]) -> list[dict[str, Any]]:
    return _read_lines(Path(run_dir) / RESERVATIONS)


def rows(run_dir: str | os.PathLike[str]) -> list[dict[str, Any]]:
    return _read_lines(Path(run_dir) / MODELS)


def counts(run_dir: str | os.PathLike[str]) -> dict[str, int]:
    """`calls` (reserved, charged against the cap) and `preflight_calls` (smoke calls)."""
    held = reservations(run_dir)
    return {
        "calls": sum(1 for r in held if r["kind"] == "call"),
        "preflight_calls": sum(1 for r in held if r["kind"] == "smoke"),
    }


def reserve(
    run_dir: str | os.PathLike[str],
    *,
    run_id: str,
    config: str,
    depth: str,
    stage: str,
    panel_role: str,
    card_ids: list[str],
    input_digest: str,
    requested_model: str,
    picker_id: str,
    agent: str | None = None,
    effort: str = "high",
    call_cap: int,
    kind: str = "call",
    retry_of: str | None = None,
    panel: dict[str, Any] | None = None,
    environ: dict[str, str] | None = None,
) -> dict[str, Any]:
    """Durably reserve one call before it is dispatched; return the reservation.

    A `call` is charged against `call_cap` (`CapReached` when none is left); a `smoke` call is
    counted apart. A call whose `(stage, panel_role, card_ids, input_digest)` already has an
    attempt is refused unless the earlier attempt did not finish `ok` and `retry_of` names it:
    a crashed call is never repeated on its own, and a retry is a new attempt id."""
    if kind not in KINDS:
        raise LedgerError("bad_value", f"kind must be one of {', '.join(KINDS)}")
    if not (
        isinstance(call_cap, int) and not isinstance(call_cap, bool) and call_cap >= 1
    ):
        raise LedgerError("bad_value", "call_cap must be an integer of at least 1")
    for name, value in (
        ("run_id", run_id),
        ("stage", stage),
        ("panel_role", panel_role),
        ("input_digest", input_digest),
        ("requested_model", requested_model),
        ("picker_id", picker_id),
    ):
        if not (isinstance(value, str) and value):
            raise LedgerError("bad_value", f"{name} must be a non-empty string")
    run = Path(run_dir)
    with LedgerLock(run):
        held = reservations(run)
        done = {r["attempt_id"]: r for r in rows(run)}
        if kind == "call" and sum(1 for r in held if r["kind"] == "call") >= call_cap:
            raise CapReached(call_cap)
        state = _run_state(run)
        if late := past_limit(state):
            raise StageTimedOut(late, state["stage_limit"])
        marked = state.get("stages", {}).get(stage, {}).get("status")
        if kind == "call" and "stage_limit" in state and marked != "running":
            if isinstance(state["stage_limit"], (int, float)):
                raise LedgerError(  # else a call could be made that no clock counts
                    "stage_not_running",
                    f"mark the stage {stage} running before its call: the stage limit "
                    "counts from the mark",
                )
        key = call_key(stage, panel_role, card_ids, input_digest)
        earlier = [r for r in held if r["kind"] == kind and _key_of(r) == key]
        for old in earlier:
            row = done.get(old["attempt_id"])
            if row is not None and row["outcome"] == "ok":
                raise LedgerError(
                    "already_completed",
                    f"{old['attempt_id']} already finished ok for this input; "
                    "reuse its output",
                )
        if earlier and retry_of not in {r["attempt_id"] for r in earlier}:
            raise LedgerError(
                "not_repeated",
                f"{earlier[-1]['attempt_id']} has this input and did not finish ok; "
                "a retry names it in retry_of",
            )
        if retry_of is not None and retry_of not in {r["attempt_id"] for r in held}:
            raise LedgerError(
                "unknown_attempt", f"retry_of names no attempt: {retry_of}"
            )
        attempt_id = f"a{len(held) + 1:04d}"
        record: dict[str, Any] = {
            "schema": SCHEMA,
            "attempt_id": attempt_id,
            "kind": kind,
            "retry_of": retry_of,
            "run_id": run_id,
            "config": config,
            "depth": depth,
            "stage": stage,
            "panel_role": panel_role,
            "card_ids": list(card_ids),
            "input_digest": input_digest,
            "requested_model": requested_model,
            "launched": {"agent": agent, "picker_id": picker_id},
            "effort": effort,
            "panel": panel or {},
            "workspace": workspace_slots(environ),
            "reserved_at": _now(),
        }
        _append(run / RESERVATIONS, record)
    return record


def _check_tokens(tokens: dict[str, Any]) -> dict[str, int | None]:
    out: dict[str, int | None] = {}
    for name in TOKEN_COUNTERS:
        value = tokens.get(name)
        ok = value is None or (
            isinstance(value, int) and not isinstance(value, bool) and value >= 0
        )
        if not ok:
            raise LedgerError(
                "bad_value", f"{name} must be a non-negative integer or null"
            )
        out[name] = value
    return out


def same_model(requested: str | None, served: str | None) -> bool:
    if not requested or not served:
        return False
    asked, got = _ONE_M.sub("", requested.strip()), _ONE_M.sub("", served.strip())
    return got == asked or got == _SERVED_AS.get(asked)


def read_served(log_text: str, picker_id: str, requested_model: str) -> dict[str, Any]:
    """Which model answered, from the slice of the proxy log that belongs to one call.

    The log has no request id and is shared with other sessions, so nothing is guessed:
    - a named picker id needs exactly one `REQUEST alias=<picker id>` line and exactly one
      `RESPONSE backend served model=` line after it; then the proof is `gateway`, and the status
      is `served` when the served model is the requested one, else `substituted`;
    - two or more requests for the picker id mean calls overlapped: `unknown`, never a guess;
    - a tier id (a picker id whose last part starts with `tier`) is an attribution, not a pin,
      and its calls look like the parent session's own traffic: the proof is `label-only` and
      only a single response line is read;
    - anything else is `unknown` with proof `none`."""
    requests = [m for m in _REQUEST.finditer(log_text) if m.group(1) == picker_id]
    tier = picker_id.split("-", 2)[-1].startswith("tier")

    def result(
        served: str | None, proof: str, status: str, reason: str
    ) -> dict[str, Any]:
        return {
            "served_model": served,
            "proof": proof,
            "status": status,
            "reason": reason,
        }

    if len(requests) > 1:
        return result(
            None, "none", "unknown", "two or more requests for one picker id overlap"
        )
    if len(requests) == 0 and not tier:
        return result(None, "none", "unknown", "no request line for the picker id")
    start = requests[0].end() if requests else 0
    responses = list(_RESPONSE.finditer(log_text, start))
    if len(responses) != 1:
        why = "no response line" if not responses else "more than one response line"
        return result(None, "none", "unknown", why)
    served = responses[0].group(1).strip()
    status = "served" if same_model(requested_model, served) else "substituted"
    return result(served, "label-only" if tier else "gateway", status, "")


def check_agent_id(agent_id: str) -> None:
    """Refuse a text that is no agent id, before it selects a log line or names a file."""
    if not _AGENT_ID.fullmatch(agent_id):
        raise LedgerError(
            "bad_value", "an agent id is 1 to 64 letters, digits, `_` or `-`"
        )


def served(
    log_text: str, agent_id: str, requested_model: str, picker_id: str
) -> dict[str, Any]:
    """Which model answered one agent's requests, from that agent's `AGENT` lines.

    Every line with exactly this id counts and no other line is read. The expected model is the
    requested one; a call that asked for no single model (`requested_model` is the picker id)
    expects the first model a line names. `gateway` means the gateway reported it, no more."""
    check_agent_id(agent_id)
    names = [m.group(2) for m in _AGENT.finditer(log_text) if m.group(1) == agent_id]
    known = [name for name in names if name != "unknown"]
    expected = requested_model
    if requested_model == picker_id and known:
        expected = known[0]
    other = [name for name in known if not same_model(expected, name)]
    if other:
        model, proof, status, reason = other[0], "gateway", "substituted", ""
    elif not names or len(known) < len(names):
        model, proof, status = None, "none", "unknown"
        reason = "a reply named no model" if names else "no AGENT line for the agent id"
    else:
        model, proof, status, reason = known[0], "gateway", "served", ""
    return {"served_model": model, "proof": proof, "status": status, "reason": reason}


def price_usd(
    prices: dict[str, dict[str, float]] | None,
    model: str,
    tokens: dict[str, int | None],
) -> tuple[float | None, str | None]:
    """`(usd, None)` from per-million-token prices, else `(None, reason)`; never a guess."""
    table = (prices or {}).get(model)
    if not table:
        return None, f"no price for {model}"
    total = 0.0
    for name in TOKEN_COUNTERS:
        count = tokens.get(name)
        if count is None:
            return None, f"token count missing: {name}"
        if name not in table:
            return None, f"no price for {name} of {model}"
        total += count * float(table[name]) / 1_000_000
    return round(total, 6), None


def _find(run: Path, attempt_id: str) -> dict[str, Any]:
    for record in reservations(run):
        if record["attempt_id"] == attempt_id:
            return record
    raise LedgerError("unknown_attempt", f"no reservation {attempt_id}")


def _row(record: dict[str, Any], **fields: Any) -> dict[str, Any]:
    row = {k: v for k, v in record.items() if k != "reserved_at"}
    row.update(fields)
    row["reserved_at"] = record["reserved_at"]
    return row


def finish(
    run_dir: str | os.PathLike[str],
    attempt_id: str,
    *,
    outcome: str,
    tokens: dict[str, Any] | None = None,
    wall_s: float | None = None,
    call_evidence: dict[str, Any] | None = None,
    log_slice: str | None = None,
    output: bytes | None = None,
    prices: dict[str, dict[str, float]] | None = None,
) -> dict[str, Any]:
    """Write the row of a finished attempt (and publish its output, if any); return the row.

    `call_evidence` is `read_served`'s result (or a hand-built dict of the same three keys);
    without it the row says `unknown`. A second `finish` of one attempt is refused."""
    if outcome not in OUTCOMES:
        raise LedgerError("bad_value", f"outcome must be one of {', '.join(OUTCOMES)}")
    if not (
        wall_s is None
        or (
            isinstance(wall_s, (int, float))
            and not isinstance(wall_s, bool)
            and wall_s >= 0
        )
    ):
        raise LedgerError("bad_value", "wall_s must be a number of seconds or null")
    counters = _check_tokens(tokens or {})
    evidence = {"served_model": None, "proof": "none", "status": "unknown"}
    if call_evidence is not None:
        evidence = {k: call_evidence.get(k, evidence[k]) for k in evidence}
    if evidence["proof"] not in EVIDENCE_PROOFS:
        raise LedgerError(
            "bad_value", f"proof must be one of {', '.join(EVIDENCE_PROOFS)}"
        )
    if evidence["status"] not in EVIDENCE_STATUSES:
        raise LedgerError(
            "bad_value", f"status must be one of {', '.join(EVIDENCE_STATUSES)}"
        )
    run = Path(run_dir)
    with LedgerLock(run):
        record = _find(run, attempt_id)
        if any(r["attempt_id"] == attempt_id for r in rows(run)):
            raise LedgerError("already_finished", f"{attempt_id} already has a row")
        output_path = output_sha = slice_path = None
        if output is not None:
            target = run / OUTPUTS / f"{attempt_id}.json"
            _publish(target, output)
            output_path, output_sha = str(target), _sha256(output)
        if log_slice is not None:
            target = run / SLICES / f"{attempt_id}.log"
            _publish(target, log_slice.encode("utf-8"))
            slice_path = str(target)
        # a substituted call is priced as the model that answered, any other as requested
        billed = record["requested_model"]
        if evidence["status"] == "substituted":
            billed = evidence["served_model"]
        if evidence["served_model"] is None or billed is None:
            usd, usd_reason = None, "no price: the served model is unknown"
        else:
            usd, usd_reason = price_usd(prices, billed, counters)
        row = _row(
            record,
            call_evidence=evidence,
            log_slice=slice_path,
            wall_s=wall_s,
            usd=usd,
            usd_reason=usd_reason,
            outcome=outcome,
            output=output_path,
            output_sha256=output_sha,
            finished_at=_now(),
            **counters,
        )
        _append(run / MODELS, row)
    return row


def recover(run_dir: str | os.PathLike[str]) -> list[str]:
    """Close every reservation with no row as `unknown` (the run died after dispatch).

    Nothing is repeated: the row says the outcome is not known, and only an explicit retry
    (a new attempt that names it) can call again. Returns the attempt ids closed."""
    run = Path(run_dir)
    closed: list[str] = []
    with LedgerLock(run):
        finished = {r["attempt_id"] for r in rows(run)}
        for record in reservations(run):
            if record["attempt_id"] in finished:
                continue
            row = _row(
                record,
                call_evidence={
                    "served_model": None,
                    "proof": "none",
                    "status": "unknown",
                },
                log_slice=None,
                wall_s=None,
                usd=None,
                usd_reason="the call did not finish",
                outcome="unknown",
                output=None,
                output_sha256=None,
                finished_at=_now(),
                **dict.fromkeys(TOKEN_COUNTERS),
            )
            _append(run / MODELS, row)
            closed.append(record["attempt_id"])
    return closed


def completed_output(
    run_dir: str | os.PathLike[str],
    *,
    stage: str,
    panel_role: str,
    card_ids: list[str],
    input_digest: str,
) -> Path | None:
    """The output of an earlier `ok` attempt with the same input, for a resume to reuse.

    Only a row with outcome `ok`, a matching input digest and an output file whose hash is the
    recorded one counts; anything else (unknown, failed, a changed input) returns None."""
    key = call_key(stage, panel_role, card_ids, input_digest)
    for row in reversed(rows(run_dir)):
        if row["outcome"] != "ok" or _key_of(row) != key or not row.get("output"):
            continue
        path = Path(row["output"])
        try:
            if _sha256(path.read_bytes()) == row.get("output_sha256"):
                return path
        except OSError:
            continue
    return None


def invalid_calls(model_rows: list[dict[str, Any]]) -> list[str]:
    """Attempt ids of `call` rows whose served model was substituted, unserved or unknown:
    the `invalid_calls[]` field of `result.json`."""
    return [
        r["attempt_id"]
        for r in model_rows
        if r.get("kind") == "call" and r["call_evidence"]["status"] in INVALID_STATUSES
    ]


# ----------------------------------------------------------------- the command


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="superclaude review decide models-ledger", allow_abbrev=False
    )
    sub = parser.add_subparsers(dest="action", required=True)
    reserve_p = sub.add_parser("reserve", help="reserve a call before dispatch")
    reserve_p.add_argument("--dir", required=True)
    for name in (
        "run-id",
        "config",
        "depth",
        "stage",
        "role",
        "input-digest",
        "requested-model",
        "picker-id",
    ):
        reserve_p.add_argument(f"--{name}", required=True)
    reserve_p.add_argument("--card-ids", default="")
    reserve_p.add_argument("--agent")
    reserve_p.add_argument("--effort", default="high")
    reserve_p.add_argument("--call-cap", type=int, required=True)
    reserve_p.add_argument("--kind", default="call", choices=KINDS)
    reserve_p.add_argument("--retry-of")
    reserve_p.add_argument(
        "--panel-resolution", help="panel-resolution.json (adds the slot)"
    )
    reserve_p.add_argument("--slot-id")
    finish_p = sub.add_parser("finish", help="write the row of a finished attempt")
    finish_p.add_argument("--dir", required=True)
    finish_p.add_argument("--attempt-id", required=True)
    finish_p.add_argument("--outcome", required=True, choices=OUTCOMES)
    finish_p.add_argument(
        "--agent-id",
        help="the id the Agent tool returned for this call: the served model is read from "
        "the proxy log lines that name it, tokens and seconds from its transcript",
    )
    finish_p.add_argument("--output", help="file holding the call's output")
    finish_p.add_argument(
        "--prices", help="JSON file: model to per-million token prices"
    )
    recover_p = sub.add_parser(
        "recover", help="close unfinished reservations as unknown"
    )
    recover_p.add_argument("--dir", required=True)
    counts_p = sub.add_parser("counts", help="print calls and preflight_calls")
    counts_p.add_argument("--dir", required=True)
    return parser


def slot_info(path: str | None, slot_id: str | None) -> dict[str, Any]:
    if not path:
        return {}
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    info = {
        k: data.get(k)
        for k in ("template_id", "template_sha256", "tiers_sha256", "environment")
    }
    for reviewer in data.get("reviewers", []):
        if reviewer.get("slot_id") == slot_id:
            info.update(
                {k: reviewer.get(k) for k in ("slot_id", "tier", "strategy", "seed")}
            )
    return info


def models_ledger_main(args: list[str]) -> None:
    """`models-ledger reserve|finish|recover|counts --dir <run folder> ...`.

    Prints one JSON object. Exit 0; 1 when the ledger refuses (`cap_reached`, `not_repeated`,
    `already_completed`, `already_finished`, `unknown_attempt`); 2 for a bad value or usage."""
    ns = _parser().parse_args(args)
    try:
        if ns.action == "reserve":
            record = reserve(
                ns.dir,
                run_id=ns.run_id,
                config=ns.config,
                depth=ns.depth,
                stage=ns.stage,
                panel_role=ns.role,
                card_ids=[c for c in ns.card_ids.split(",") if c],
                input_digest=ns.input_digest,
                requested_model=ns.requested_model,
                picker_id=ns.picker_id,
                agent=ns.agent,
                effort=ns.effort,
                call_cap=ns.call_cap,
                kind=ns.kind,
                retry_of=ns.retry_of,
                panel=slot_info(ns.panel_resolution, ns.slot_id),
            )
            print(
                json.dumps({"attempt_id": record["attempt_id"], "kind": record["kind"]})
            )
        elif ns.action == "finish":
            record = _find(Path(ns.dir), ns.attempt_id)
            measured: dict[str, Any] = {}
            if ns.agent_id is not None:
                # imported here: `quick` imports this module
                from superclaude.cli.review.decide.pipeline.quick import measure_agent

                measured = measure_agent(
                    ns.agent_id,
                    record["launched"]["picker_id"],
                    record["requested_model"],
                )
            data = Path(ns.output).read_bytes() if ns.output else None
            prices = (
                json.loads(Path(ns.prices).read_text(encoding="utf-8"))
                if ns.prices
                else None
            )
            row = finish(
                ns.dir,
                ns.attempt_id,
                outcome=ns.outcome,
                output=data,
                prices=prices,
                **measured,
            )
            print(
                json.dumps(
                    {
                        "attempt_id": row["attempt_id"],
                        "outcome": row["outcome"],
                        "status": row["call_evidence"]["status"],
                    }
                )
            )
        elif ns.action == "recover":
            print(json.dumps({"closed": recover(ns.dir)}))
        else:
            print(json.dumps(counts(ns.dir)))
    except LedgerError as exc:
        print(json.dumps({"error": exc.token, "message": str(exc)}), file=sys.stderr)
        sys.exit(2 if exc.token in ("bad_value", "bad_file", "cannot_write") else 1)
    except (OSError, ValueError) as exc:
        print(json.dumps({"error": "bad_value", "message": str(exc)}), file=sys.stderr)
        sys.exit(2)
    sys.exit(0)
