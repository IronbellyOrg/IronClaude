"""Served-model evidence for each call (LIVE layer).

Requirements: FR-A-017 (the `models.jsonl` row), FR-A-053 (evidence capture), FR-A-100
(attribution), section 6.5 (INVALID rules I1 to I8), NFR-A-002 (no score without gateway proof).

`capture(...)` reads one call's own proxy log and its stream-json output, builds the 16-field
row of FR-A-017, appends it to `models_path` and returns a `Capture` with the verdict.

Proxy log lines this module matches (written by `audit()` of the proxy script, one per line,
the timestamp being `datetime.now().isoformat(timespec="seconds")`):

    2026-12-18T10:00:00 RESPONSE backend served model=<served id>
    2026-12-18T10:00:00 REQUEST alias=<claude-gw-id> -> real=<real id>

A call is VALID only when all hold: exactly one `RESPONSE backend served model=` line (rule
A1), no `REQUEST alias=` line (A2), a complete stream-json result (A3), and none of I1, I2,
I3, I5, I8 below. Rule I4 is a property of a panel's seats (`panel_independence`); I6 is the
`retryable` flag (FR-A-103); I7 belongs to `score.py` (COMPARABLE gate, FR-A-076).

    I1  status is substituted, unserved or unknown
    I2  proof is not `gateway` (a `transcript` proof is recorded, never enough)
    I3  served model differs from the requested one after `normalize` / alias mapping
    I4  two seats of one panel call served by the same model (independence unknown)
    I5  a `decide` arm transcript shows a tool touching `keys/`, the private root or memory
    I8  timeout at 600 s, or a non-zero exit

Status and proof of the row: a served id found in the log gives proof `gateway`; with no log
line the model named by the stream gives proof `transcript`; with neither, proof `none`. The
status is `served` when that id is the requested one, `substituted` when it is another one,
`unknown` when the log holds more than one served line or the call completed with no id at
all, and `unserved` when there is no id and no complete reply. An alias label never counts.
"""

from __future__ import annotations

import importlib.util
import json
import os
import re
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path
from typing import Any

from superclaude.cli.review.decide.eval import calls
from superclaude.cli.review.decide.eval.proxy import PACKAGED_SUPPORT_DIR

TIMEOUT_S = 600
GW_PREFIX = "claude-gw-"
INFRA_STATUSES = ("substituted", "unserved", "unknown")  # FR-A-103
OUTCOMES = ("ok", "timeout", "exit-nonzero", "incomplete", "leak")

_STAMP = r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d"
# Every line that holds the marker after a leading stamp counts; the rest of the line is the id,
# so an id with spaces (or none) still counts and then fails A1 or I3, never goes uncounted.
SERVED_RE = re.compile(
    rf"^{_STAMP} RESPONSE backend served model=(.*?)[ \t\r]*$", re.M
)
ALIAS_RE = re.compile(rf"^{_STAMP} REQUEST alias=", re.M)
_ONE_M = re.compile(r"\[1m\]$")
_KEYS_PATH = re.compile(r"(?:^|[/\\\s'\"=])keys[/\\]")
_MEMORY_PATH = re.compile(r"/\.claude/projects/[^/]+/memory(?:/|$)")


class EvidenceError(Exception):
    """A row that cannot be built or a helper that cannot load."""


# ---------------------------------------------------------------- model ids


@lru_cache(maxsize=4)
def _models_module(support_dir: str) -> Any:
    path = Path(support_dir) / "models.py"
    spec = importlib.util.spec_from_file_location("decide_eval_gateway_models", path)
    if spec is None or spec.loader is None or not path.is_file():
        raise EvidenceError(f"cannot load gateway_alias from {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def gateway_alias(
    model: str, support_dir: str | os.PathLike[str] = PACKAGED_SUPPORT_DIR
) -> str:
    """The picker id of a gateway model: the skill's own `gateway_alias` (one rule)."""
    return str(_models_module(str(support_dir)).gateway_alias(model))


def normalize(model: str | None) -> str | None:
    """A model id without its `[1m]` suffix."""
    return None if model is None else _ONE_M.sub("", model.strip())


def same_model(
    requested: str | None,
    served: str | None,
    support_dir: str | os.PathLike[str] = PACKAGED_SUPPORT_DIR,
) -> bool:
    """Whether two ids name one model: equal after removing `[1m]`, or one is the
    `claude-gw-` id that `gateway_alias` gives the other."""
    a, b = normalize(requested), normalize(served)
    if not a or not b:
        return False
    if a == b:
        return True
    if a.startswith(GW_PREFIX) and gateway_alias(b, support_dir) == a:
        return True
    return b.startswith(GW_PREFIX) and gateway_alias(a, support_dir) == b


# ---------------------------------------------------------------- the proxy log


def read_log(log_path: str | os.PathLike[str]) -> tuple[list[str], int]:
    """`(served ids in order, count of REQUEST alias= lines)` of a call's own proxy log.
    A missing log reads as empty."""
    try:
        text = Path(log_path).read_text(encoding="utf-8", errors="replace")
    except OSError:
        return [], 0
    return SERVED_RE.findall(text), len(ALIAS_RE.findall(text))


# ---------------------------------------------------------------- the stream-json output


@dataclass
class Stream:
    complete: bool = False
    reply: str | None = None
    tokens_in: int | None = None
    tokens_out: int | None = None
    models: list[str] = field(default_factory=list)  # ids the transcript names
    tool_inputs: list[Any] = field(default_factory=list)  # every tool_use input


def _count(value: Any) -> int | None:
    ok = isinstance(value, int) and not isinstance(value, bool) and value >= 0
    return value if ok else None


def read_stream(text: str) -> Stream:
    """Parse the stream-json lines of one call (lines that are not JSON are skipped)."""
    out = Stream()
    for line in text.splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if not isinstance(event, dict):
            continue
        kind = event.get("type")
        message = event.get("message")
        model = event.get("model") if kind == "system" else None
        if kind == "assistant" and isinstance(message, dict):
            model = message.get("model")
            for block in message.get("content") or []:
                if isinstance(block, dict) and block.get("type") == "tool_use":
                    out.tool_inputs.append(block.get("input"))
        if isinstance(model, str) and model and model not in out.models:
            out.models.append(model)
        if kind == "result":
            usage = event.get("usage") if isinstance(event.get("usage"), dict) else {}
            out.tokens_in = _count(usage.get("input_tokens"))
            out.tokens_out = _count(usage.get("output_tokens"))
            if (
                event.get("is_error") is False
                and event.get("subtype", "success") == "success"
                and isinstance(event.get("result"), str)
            ):
                out.complete, out.reply = True, event["result"]
    return out


def read_stream_file(path: str | os.PathLike[str]) -> Stream:
    try:
        return read_stream(Path(path).read_text(encoding="utf-8", errors="replace"))
    except OSError:
        return Stream()


def _strings(value: Any) -> list[str]:
    if isinstance(value, str):
        return [value]
    if isinstance(value, dict):
        return [s for v in value.values() for s in _strings(v)]
    if isinstance(value, list):
        return [s for v in value for s in _strings(v)]
    return []


def leak_hits(
    tool_inputs: list[Any],
    private_root: str | os.PathLike[str] | None = None,
    memory_dir: str | os.PathLike[str] | None = None,
) -> list[str]:
    """Which forbidden places (I5) the tool calls of a transcript touch: `keys/`, the private
    data root, the memory folder. Names the place only, never the text."""
    hits: list[str] = []
    for text in (s for item in tool_inputs for s in _strings(item)):
        found = []
        if _KEYS_PATH.search(text):
            found.append("keys/")
        if private_root and str(private_root) in text:
            found.append("private root")
        if (memory_dir and str(memory_dir) in text) or _MEMORY_PATH.search(text):
            found.append("memory folder")
        hits.extend(h for h in found if h not in hits)
    return hits


# ---------------------------------------------------------------- the verdict


@dataclass
class Capture:
    row: dict[str, Any]
    valid: bool
    rules: list[str]
    reasons: list[str]
    retryable: bool  # I6: an INVALID call from an infrastructure fault (FR-A-103)

    def record(self) -> dict[str, Any]:
        """The verdict as plain data, for the call's `eval/complete.json`."""
        return {
            "call_id": self.row["call_id"],
            "valid": self.valid,
            "rules": self.rules,
            "reasons": self.reasons,
            "retryable": self.retryable,
        }


def _attribute(
    requested: str,
    served: list[str],
    transcript: list[str],
    complete: bool,
    support_dir: Any,
) -> tuple[str | None, str, str]:
    """`(served_model, proof, status)` from the evidence found."""
    if served:
        proof, ids = "gateway", served
    elif transcript:
        proof, ids = "transcript", transcript
    else:
        return None, "none", "unknown" if complete else "unserved"
    other = [m for m in ids if not same_model(requested, m, support_dir)]
    if other:
        return other[0], proof, "substituted"
    if proof == "gateway" and len(ids) != 1:
        return ids[0], proof, "unknown"
    return ids[0], proof, "served"


def call_evidence_group(row: dict[str, Any]) -> dict[str, Any]:
    """The three keys of the telemetry `call_evidence` group, for `append_record`."""
    return {k: row[k] for k in ("served_model", "proof", "status")}


def append_row(models_path: str | os.PathLike[str], row: dict[str, Any]) -> None:
    path = Path(models_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "a", encoding="utf-8") as handle:
        handle.write(json.dumps(row, ensure_ascii=False) + "\n")


def capture(
    models_path: str | os.PathLike[str],
    *,
    run_id: str,
    config: str,
    role: str,
    call_id: str,
    requested_model: str,
    launched_model: str,
    effort: str | None,
    proxy_slot: int | None,
    log_path: str | os.PathLike[str],
    stream_path: str | os.PathLike[str],
    returncode: int | None,
    seconds: float | None,
    evidence_ref: str | os.PathLike[str],
    timed_out: bool = False,
    arm_kind: str | None = None,
    private_root: str | os.PathLike[str] | None = None,
    memory_dir: str | os.PathLike[str] | None = None,
    support_dir: str | os.PathLike[str] = PACKAGED_SUPPORT_DIR,
    timeout_s: float = TIMEOUT_S,
) -> Capture:
    """Build the FR-A-017 row of one call, append it to `models_path`, return the verdict.

    `log_path` is the call's own proxy log (read after the proxy has stopped), `stream_path`
    its stream-json output, `returncode` its exit code, `arm_kind` the arm's kind (rule I5 is
    checked only for `decide`).
    """
    if role not in calls.ROLES:
        raise EvidenceError(f"role must be one of {', '.join(calls.ROLES)}")
    for name, value in (
        ("call_id", call_id),
        ("requested_model", requested_model),
        ("launched_model", launched_model),
    ):
        if not (isinstance(value, str) and value):
            raise EvidenceError(f"{name} must be a non-empty string")
    if not os.path.isabs(evidence_ref):
        raise EvidenceError("evidence_ref must be an absolute path")
    timed_out = timed_out or (seconds is not None and seconds >= timeout_s)
    served_lines, alias_lines = read_log(log_path)
    stream = read_stream_file(stream_path)
    served, proof, status = _attribute(
        requested_model, served_lines, stream.models, stream.complete, support_dir
    )
    leaks = (
        leak_hits(stream.tool_inputs, private_root, memory_dir)
        if arm_kind == "decide"
        else []
    )
    if timed_out:
        outcome = "timeout"
    elif returncode != 0:
        outcome = "exit-nonzero"
    elif not stream.complete:
        outcome = "incomplete"
    else:
        outcome = "leak" if leaks else "ok"
    row: dict[str, Any] = {
        "run_id": run_id,
        "config": config,
        "role": role,
        "call_id": call_id,
        "requested_model": requested_model,
        "launched_model": launched_model,
        "served_model": served,
        "proof": proof,
        "status": status,
        "effort": effort,
        "proxy_slot": proxy_slot,
        "seconds": None if seconds is None else round(float(seconds), 3),
        "tokens_in": stream.tokens_in,
        "tokens_out": stream.tokens_out,
        "outcome": outcome,
        "evidence_ref": str(evidence_ref),
    }
    rules: list[str] = []
    reasons: list[str] = []

    def hit(rule: str, reason: str) -> None:
        rules.append(rule)
        reasons.append(f"{rule}: {reason}")

    if status != "served":
        hit("I1", f"status is {status}")
    if proof != "gateway":
        hit("I2", f"proof is {proof}, not gateway")
    if served is not None and not same_model(requested_model, served, support_dir):
        hit("I3", "served model differs from the requested model")
    if len(served_lines) != 1:
        hit("A1", f"{len(served_lines)} served lines in the call's log, need exactly 1")
    if alias_lines:
        hit("A2", f"{alias_lines} REQUEST alias= line(s) in the call's log")
    if not stream.complete:
        hit("A3", "the stream-json result is not complete")
    if timed_out:
        hit("I8", f"timed out (limit {timeout_s:g} s)")
    elif returncode != 0:
        hit("I8", f"exit code {returncode}")
    if leaks:
        hit("I5", "a tool touched " + ", ".join(leaks))
    valid = not rules
    infra = (
        status in INFRA_STATUSES
        or timed_out
        or (returncode != 0 and stream.reply is None)
    )
    result = Capture(
        row, valid, rules, reasons, (not valid) and infra and "I5" not in rules
    )
    append_row(models_path, row)
    return result


def panel_independence(
    rows: list[dict[str, Any]], support_dir: Any = PACKAGED_SUPPORT_DIR
) -> list[str]:
    """Rule I4: reasons (empty when fine) for seats of one panel call served by one model."""
    seats = [r for r in rows if r.get("role") == "seat" and r.get("served_model")]
    reasons = []
    for i, first in enumerate(seats):
        for second in seats[i + 1 :]:
            if same_model(first["served_model"], second["served_model"], support_dir):
                reasons.append(
                    f"I4: seats {first['call_id']} and {second['call_id']} were both "
                    f"served by {normalize(first['served_model'])}: independence unknown"
                )
    return reasons
