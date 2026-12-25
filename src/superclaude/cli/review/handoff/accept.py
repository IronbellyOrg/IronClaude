"""Helpers of the ``accept`` verb (design sections 5.3, 6.3, 6.5, 7.1 and 7.5).

Everything here is a plain function over the run state and the reply text; the verb
itself (printing, saving, the exit codes) lives in ``handoff_cmd``. Nothing here
reads the session log: the chunk text and its pages come from ``frozen.jsonl`` and
``chunks.json`` of the run folder.

Failure details are content free: a schema error is a JSON path and a keyword, a
missing page is a line range. A reply that holds a secret never reaches a parser.
"""

from __future__ import annotations

import functools
import json
import os
import re
import stat
from collections.abc import Callable
from dataclasses import dataclass, field
from datetime import datetime, timezone
from importlib import resources
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator

from superclaude.cli.review.handoff import chunking
from superclaude.cli.review.handoff.intake import FROZEN_FILE
from superclaude.cli.review.handoff.roles import Budget, Roles, agent_name, route_ok
from superclaude.cli.review.handoff.runstate import RunState, atomic_write, read_json
from superclaude.cli.review.handoff.safety import redact_text

LABEL = "accept"
SCHEMA_ID = "chunk-summary/1"
SCHEMA_FILE = "chunk-summary.schema.json"
MODELS_FILE = "models.jsonl"
STAGING_DIR = "staging"
TIME_FORMAT = "%Y-%m-%dT%H:%M:%SZ"
ERROR_LIMIT = 5  # schema errors listed in one reply
TOKEN_CHARS = 4  # characters per estimated input token
SETTLED = ("accepted", "failed", "stand_in")  # chunk states that need no more work
CAP_ONLY = ("over_lines", "over_chars")  # check failures that ``contract.trim`` can fix

# The 16 keys of a call row (design 6.5), a local copy: a test compares it with the eval
# harness, no code here imports that harness (F14). The extra key is written after them.
ROW_KEYS = (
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
IDENTITY_KEY = "identity_source"
ROW_ROLE = {"chunk": "reader", "assembler": "chair", "reviewer": "seat"}
SEAT_OF = {"chunk": "summarizer", "assembler": "assembler"}

SUMMARY_KEYS = (  # canonical key order of a stored summary
    "schema",
    "source",
    "range",
    "goal_signals",
    "decisions",
    "ruled_out",
    "state_changes",
    "open_items",
    "standing_instructions",
    "errors",
    "uncovered",
)
ITEM_LISTS = (
    "decisions",
    "ruled_out",
    "state_changes",
    "open_items",
    "standing_instructions",
    "errors",
)
# Arrays are cut in this order until the summary fits: first the least important, last
# the standing instructions of the person.
CUT_ORDER = (
    "goal_signals",
    "state_changes",
    "errors",
    "ruled_out",
    "decisions",
    "open_items",
    "uncovered",
    "standing_instructions",
)


class StagingError(Exception):
    """The reply file is not a plain file directly inside the run's staging folder."""


# ---- time ---------------------------------------------------------------------


def utcnow() -> datetime:
    return datetime.now(timezone.utc)


def stamp(moment: datetime) -> str:
    return moment.strftime(TIME_FORMAT)


def parse_stamp(text: Any) -> datetime | None:
    try:
        return datetime.strptime(str(text), TIME_FORMAT).replace(tzinfo=timezone.utc)
    except ValueError:
        return None


def allowance(budget: Budget, role: str, subject: str, attempt: int) -> int:
    """Seconds a reply may take (DD-14); a retry of the assembler is a repair turn."""
    if role == "chunk":
        return budget.a_read
    if attempt > 1:
        return budget.a_retry
    return budget.a_write if subject == "draft-1" else budget.a_revise


def opened_at(state: RunState, role: str, subject: str) -> str | None:
    """When the call that this reply answers was opened (design 7.5), or None.

    A retry opens when the earlier attempt of the subject was closed. A first chunk
    attempt opens with its wave: ``started_at`` for wave 1, else the last accept of
    the wave before. The first draft opens at the last accept of any attempt. The
    revised draft has no reliable opening (the review round between is not recorded
    here), so it is never late.
    """
    prior = [a for a in state.attempts if a["role"] == role and a["subject"] == subject]
    if prior:
        return prior[-1]["closed_at"]
    if role == "chunk":
        wave = next(c["wave"] for c in state.chunks if c["id"] == subject)
        if wave <= 1:
            return state.started_at
        before = {c["id"] for c in state.chunks if c["wave"] == wave - 1}
        closes = [
            a["closed_at"]
            for a in state.attempts
            if a["role"] == "chunk" and a["subject"] in before
        ]
        return max(closes, default=state.started_at)
    if subject == "draft-1":
        return max((a["closed_at"] for a in state.attempts), default=state.started_at)
    return None


def is_late(opened: str | None, seconds: int, now: datetime) -> bool:
    start = parse_stamp(opened) if opened else None
    return start is not None and (now - start).total_seconds() > seconds


def estimated_tokens(state: RunState) -> int:
    """Input tokens of the chunk calls so far, from their characters (a runaway guard)."""
    chars = {c["id"]: int(c.get("chars") or 0) for c in state.chunks}
    return sum(
        chars.get(a["subject"], 0) // TOKEN_CHARS
        for a in state.attempts
        if a["role"] == "chunk"
    )


def limit_hit(state: RunState, now: datetime) -> str | None:
    """``deadline`` or ``token_ceiling`` once either is reached, else None."""
    deadline = parse_stamp(state.deadline_at)
    if deadline is not None and now > deadline:
        return "deadline"
    ceiling = int(state.budget.get("token_ceiling") or 0)
    if ceiling and estimated_tokens(state) >= ceiling:
        return "token_ceiling"
    return None


# ---- waves and the ladder ------------------------------------------------------


def wave_blocked(state: RunState, chunk: dict[str, Any]) -> bool:
    """True while a chunk of an earlier wave is neither accepted nor failed."""
    return any(
        c["wave"] < chunk["wave"] and c["state"] not in SETTLED for c in state.chunks
    )


def wave_done(state: RunState, wave: int) -> bool:
    return all(c["state"] in SETTLED for c in state.chunks if c["wave"] == wave)


def next_wave_ids(state: RunState, wave: int) -> list[str]:
    """Chunk ids of the wave after ``wave``, newest first."""
    chunks = [c for c in state.chunks if c["wave"] == wave + 1]
    return [c["id"] for c in sorted(chunks, key=lambda c: c["ln_start"], reverse=True)]


def ladder(roles: Roles, role: str) -> list[str]:
    """The proven models of the role's seat list, in order."""
    return [m for m in roles.seats[SEAT_OF[role]] if route_ok(roles, m)]


def after_failure(roles: Roles, role: str, attempt: int, model: str) -> str:
    """Next action after a failed attempt: attempt 1 retries the same model, attempt
    2 the next proven model of the seat list, and then a stand-in."""
    if attempt == 1:
        return "retry_same"
    if attempt == 2:
        seats = ladder(roles, role)
        rest = seats[seats.index(model) + 1 :] if model in seats else seats
        if rest:
            return f"retry_next_model {agent_name(rest[0])}"
    return "stand_in"


# ---- the reply file ------------------------------------------------------------


def read_staged(run_dir: Path, reply_file: str) -> tuple[Path, bytes]:
    """Set the staged file to mode 0600 and read it. Only a plain file directly in
    ``<run>/staging/`` is accepted, so the verb can never delete another file."""
    path = Path(reply_file)
    try:
        plain = stat.S_ISREG(path.lstat().st_mode)
        inside = path.resolve().parent == (Path(run_dir) / STAGING_DIR).resolve()
        if not (plain and inside):
            raise StagingError
        os.chmod(path, 0o600)
        return path, path.read_bytes()
    except OSError as exc:
        raise StagingError from exc


def has_secret(text: str) -> bool:
    return bool(redact_text(text, source_label=LABEL).hits)


def discard(path: Path, *, zero: bool) -> None:
    """Delete the staged file; after a secret hit overwrite it with zero bytes first."""
    try:
        if zero:
            size = path.stat().st_size
            with path.open("r+b") as handle:
                handle.write(b"\x00" * size)
                handle.flush()
                os.fsync(handle.fileno())
    except OSError:
        pass
    finally:
        try:
            path.unlink(missing_ok=True)
        except OSError:
            pass


# ---- chunk summaries (schema chunk-summary/1) -----------------------------------


@functools.cache
def _validator() -> Draft202012Validator:
    ref = resources.files("superclaude.cli.review.handoff") / "data" / SCHEMA_FILE
    return Draft202012Validator(json.loads(ref.read_text(encoding="utf-8")))


def _path(parts: Any) -> str:
    return "$" + "".join(f"[{p}]" if isinstance(p, int) else f".{p}" for p in parts)


def schema_errors(obj: Any) -> list[str]:
    """Up to ``ERROR_LIMIT`` ``<json path>:<keyword>`` strings; never a value."""
    found = sorted(
        _validator().iter_errors(obj), key=lambda e: [str(p) for p in e.absolute_path]
    )
    return [f"{_path(e.absolute_path)}:{e.validator}" for e in found[:ERROR_LIMIT]]


def cut_to_cap(summary: dict[str, Any], cap: int) -> int:
    """Drop items in ``CUT_ORDER`` (oldest line first) until the summary fits ``cap``
    characters; returns how many were dropped."""
    dropped = 0
    while len(json.dumps(summary, ensure_ascii=False)) > cap:
        name = next((n for n in CUT_ORDER if summary[n]), None)
        if name is None:
            break
        items = summary[name]
        oldest = min(
            range(len(items)),
            key=lambda i: items[i]["ln"] if isinstance(items[i], dict) else 0,
        )
        del items[oldest]
        dropped += 1
    return dropped


@dataclass
class Checked:
    """Outcome of ``check_chunk_reply``: a summary, or the failure ``code``."""

    summary: dict[str, Any] | None = None
    code: str | None = None
    details: list[str] = field(default_factory=list)
    bad_ln: int = 0
    cut: int = 0
    warnings: list[str] = field(default_factory=list)

    @property
    def dropped(self) -> int:
        return self.bad_ln + self.cut


def check_chunk_reply(
    text: str,
    first: int,
    last: int,
    pages: list[dict[str, Any]],
    cap: int,
    chunk_text: Callable[[], str],
) -> Checked:
    """Parse and judge a chunk reply (the scan has already passed).

    Order: JSON, schema, ``ln`` outside the chunk dropped (``bad_ln``), a page of the
    model's summary without a citation (``coverage_missing``; a ``source: facts``
    stand-in is exempt and lists its uncited pages in ``uncovered``), the optional
    quote, then the character cap.
    """
    out = Checked()
    try:
        obj = json.loads(text)
    except (ValueError, RecursionError):
        out.code = "bad_json"
        return out
    errors = schema_errors(obj)
    if not errors and obj["range"] != [first, last]:
        errors = ["$.range:range"]
    if errors:
        out.code, out.details = "schema_invalid", errors
        return out
    summary = {"schema": SCHEMA_ID, "source": obj.get("source", "model")}
    summary.update({k: obj[k] for k in SUMMARY_KEYS[2:]})
    for name in ITEM_LISTS:
        keep = [i for i in summary[name] if first <= i["ln"] <= last]
        out.bad_ln += len(summary[name]) - len(keep)
        summary[name] = keep
    if summary["source"] != "facts":
        cited = [i["ln"] for name in ITEM_LISTS for i in summary[name]]
        bare = [
            f"L{p['ln_start']}-{p['ln_end']}"
            for p in pages
            if not any(p["ln_start"] <= ln <= p["ln_end"] for ln in cited)
        ]
        if bare:
            out.code, out.details = "coverage_missing", bare
            return out
    quote = obj.get("quote")
    if quote is not None:
        if quote in chunk_text():
            summary["quote"] = quote
        else:  # advisory (MR section 2.3): the summary stays, the quote is not kept
            out.warnings.append("quote_not_found")
    out.cut = cut_to_cap(summary, cap)
    out.summary = summary
    return out


def chunk_text(run_dir: Path, state: RunState, chunk_id: str) -> str:
    """The text of one chunk, rebuilt from ``frozen.jsonl`` by the chunking helpers.

    shortcut: the whole plan is recomputed on every call (only when a reply has a
    quote); cache it if a log with many quoted summaries makes this slow.
    """
    lines = chunking.load_lines(Path(run_dir) / FROZEN_FILE)
    plan = chunking.plan(lines, Budget(**state.budget))
    chunk = next(c for c in plan.chunks if c.id == chunk_id)
    meta = read_json(Path(run_dir) / chunking.CHUNKS_FILE, chunking.CHUNKS_SCHEMA)
    known = next(c for c in meta["chunks"] if c["id"] == chunk_id)
    if chunk.sha256 != known["sha256"]:
        raise ValueError("frozen lines no longer match chunks.json")
    return chunk.text


# ---- the assembler reply ---------------------------------------------------------

_FIXMAP_HEAD = re.compile(r"^(#{1,6})\s+Fix map\s*$", re.I)
_FENCE = re.compile(r"^\s{0,3}(`{3,}|~{3,})")
_HEADING = re.compile(r"^(#{1,6})\s")


def split_fixmap(text: str) -> tuple[str, str]:
    """``(draft without the fix map, the fix map section)``.

    The section runs from the ``## Fix map`` heading to the next heading of the same or
    a higher level outside a code fence, or to the end. The caller has already seen
    ``findings.parse_fixmap`` return ok, so the heading exists.
    """
    lines = text.splitlines()
    start = next(i for i, line in enumerate(lines) if _FIXMAP_HEAD.match(line))
    level = len(_FIXMAP_HEAD.match(lines[start]).group(1))  # type: ignore[union-attr]
    end, fence = len(lines), None
    for i in range(start + 1, len(lines)):
        mark = _FENCE.match(lines[i])
        if mark:
            fence = None if fence == mark.group(1)[0] else fence or mark.group(1)[0]
        head = _HEADING.match(lines[i])
        if not fence and head and len(head.group(1)) <= level:
            end = i
            break
    draft = "\n".join(lines[:start] + lines[end:]).rstrip("\n") + "\n"
    return draft, "\n".join(lines[start:end]).rstrip("\n") + "\n"


# ---- models.jsonl (design 6.5) ----------------------------------------------------


def model_row(
    *,
    state: RunState,
    roles: Roles,
    role: str,
    subject: str,
    attempt: int,
    model: str,
    completion: str,
    seconds: float | None,
) -> dict[str, Any]:
    """One call row: the 16 ``ROW_KEYS`` and ``identity_source: unknown`` (the agent
    route cannot see the served model)."""
    row_role = ROW_ROLE[role]
    values: dict[str, Any] = {
        "run_id": state.run_id,
        "config": f"handoff:{row_role}:{model}",
        "role": row_role,
        "call_id": f"{role}-{subject}-{attempt}",
        "requested_model": model,
        "launched_model": roles.launch_id(model),
        "served_model": None,
        "proof": "none",
        "status": "unknown",
        "effort": None,
        "proxy_slot": None,
        "seconds": seconds,
        "tokens_in": None,
        "tokens_out": None,
        "outcome": completion,
        "evidence_ref": None,
    }
    return {**{k: values[k] for k in ROW_KEYS}, IDENTITY_KEY: "unknown"}


def append_row(run_dir: Path, row: dict[str, Any]) -> None:
    path = Path(run_dir) / MODELS_FILE
    old = path.read_text(encoding="utf-8") if path.exists() else ""
    atomic_write(path, old + json.dumps(row, ensure_ascii=False) + "\n")


def read_rows(run_dir: Path) -> list[dict[str, Any]]:
    """The rows of ``models.jsonl`` as written, ``identity_source`` included."""
    path = Path(run_dir) / MODELS_FILE
    if not path.exists():
        return []
    return [
        json.loads(line)
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
