"""Assembler input and revision bundle of /sc:handoff (design sections 5.3 and C16).

Pure functions behind the ``assemble`` verb. ``build_draft_input`` makes the text of
``assembler-input.json``; ``build_revise_input`` makes ``revise-input.json``. Nothing
here opens the session log or a run file: the verb reads the run folder and passes the
data in.

Every string that reaches the output passes ``safety.redact_text`` first. A string that
is shortened is redacted in full and cut second, never the other way round.
"""

from __future__ import annotations

import json
from collections.abc import Mapping, Sequence
from typing import Any

from superclaude.cli.review.handoff.accept import CUT_ORDER
from superclaude.cli.review.handoff.safety import redact_text

LABEL = "assemble"
INPUT_FILE = "assembler-input.json"
REVISE_FILE = "revise-input.json"
INPUT_SCHEMA = "handoff-assembler-input/1"
REVISE_SCHEMA = "handoff-revise-input/1"
BRIEF_PATH = (
    "briefs",
    "assembler-brief.md",
)  # where the brief files of prepare will be
LAST_RECORDS = 30  # reduced records kept verbatim from the tail of the log
RECORD_CAP = 2000  # characters of one such record
RECORDS_TOTAL = 24000  # characters of all of them
FACTS_CAP = 30000  # characters of the facts object
CLAIM_CAP = 2000  # characters of one finding's claim in the revision bundle
RECORD_TYPES = ("user", "assistant", "text")  # the conversation records of frozen.jsonl
BLOCKING_STATUSES = ("open", "regressed")  # statuses of a row the reviser must handle
REVISE_INSTRUCTION = (
    "Revise the draft only where a finding names it. Return the whole revised draft "
    "(the nine model sections), then a `## Fix map` heading and one fenced block with "
    "the info string `fixmap-v1`: one JSON object per line, "
    '{"id": "<ledger row id>", "action": "applied" or "rejected", "reason": "..."}. '
    "Use exactly the ids listed in `ids`, one line each, and no other id."
)


class TooLarge(Exception):
    """Nothing is left to cut and the input still does not fit its character budget."""


# ---- redaction and size ------------------------------------------------------


def _redact(text: str) -> str:
    return redact_text(text, source_label=LABEL).text


def clean(value: Any) -> Any:
    """``redact_text`` over every string of a JSON-able value, keys included."""
    if isinstance(value, str):
        return _redact(value)
    if isinstance(value, list | tuple):
        return [clean(item) for item in value]
    if isinstance(value, dict):
        out: dict[str, Any] = {}
        for key, item in value.items():
            new = _redact(str(key))
            while new in out:  # two redacted keys must not overwrite each other
                new += "'"
            out[new] = clean(item)
        return out
    return value


def _dump(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, separators=(",", ":")) + "\n"


def _file(doc: Any) -> str:
    """The text of a file an agent reads: one value per line, because ``Read`` pages
    by lines and cannot page through one long line."""
    return json.dumps(doc, ensure_ascii=False, indent=1) + "\n"


# ---- the tail of the log -----------------------------------------------------


def recent_records(frozen: Sequence[str]) -> list[dict[str, Any]]:
    """The last ``LAST_RECORDS`` conversation lines of ``frozen.jsonl``, in line order.

    Each record is redacted in full, then cut to ``RECORD_CAP``; the walk from the newest
    line back stops when ``RECORDS_TOTAL`` characters are used.
    """
    kept: list[dict[str, Any]] = []
    total = 0
    for index in range(len(frozen) - 1, -1, -1):
        try:
            record = json.loads(frozen[index])
        except (ValueError, RecursionError):
            continue
        if not isinstance(record, dict) or record.get("type") not in RECORD_TYPES:
            continue
        text = _dump(clean(record)).rstrip("\n")[:RECORD_CAP]
        if len(kept) == LAST_RECORDS or total + len(text) > RECORDS_TOTAL:
            break
        kept.append({"ln": index + 1, "text": text})
        total += len(text)
    return kept[::-1]


# ---- cutting by priority -----------------------------------------------------

Candidate = tuple[int, int, list[Any], Any]  # (rank, ln, the list, the item)


def _ln(item: Any) -> int:
    ln = item.get("ln") if isinstance(item, dict) else None
    return ln if isinstance(ln, int) else 0


def _prune(candidates: list[Candidate], excess: int) -> bool:
    """Remove items, lowest rank then oldest line first, until ``excess`` characters
    are gone. True when something was removed."""
    removed = 0
    for _, _, items, item in sorted(candidates, key=lambda c: (c[0], c[1])):
        if removed >= excess:
            break
        for i, other in enumerate(items):
            if other is item:
                del items[i]
                break
        removed += len(json.dumps(item, ensure_ascii=False, separators=(",", ":"))) + 1
    return removed > 0


def _fact_ln(item: Any) -> int:
    """The log line a fact was last seen on; 0 for a fact without one (a URL)."""
    return _ln(item) or (item.get("last_ln") or 0 if isinstance(item, dict) else 0)


# Cut after commands, edited files and URLs: where the work is, then what was asked.
FACTS_RANK = {"branches": 1, "cwds": 1, "human_prompts": 2}


def _facts_candidates(facts: dict[str, Any], base: int) -> list[Candidate]:
    """Every list of the facts except ``critical``, in ``FACTS_RANK`` order."""
    return [
        (base + FACTS_RANK.get(key, 0), _fact_ln(item), items, item)
        for key, items in facts.items()
        if isinstance(items, list) and key != "critical"
        for item in items
    ]


def _candidates(doc: dict[str, Any]) -> list[Candidate]:
    """Summary arrays in ``CUT_ORDER`` (the standing instructions last), then the
    recent records, then the facts lists."""
    out: list[Candidate] = []
    for entry in doc["summaries"]:
        for rank, name in enumerate(CUT_ORDER):
            items = entry["summary"].get(name)
            if isinstance(items, list):
                out += [(rank, _ln(item), items, item) for item in items]
    rank = len(CUT_ORDER)
    out += [(rank, r["ln"], doc["recent_records"], r) for r in doc["recent_records"]]
    return out + _facts_candidates(doc["facts"], rank + 1)


# ---- the draft step ----------------------------------------------------------


def _coverage(
    chunks: Sequence[Mapping[str, Any]],
    summaries: Mapping[str, Mapping[str, Any]],
    skeleton: Mapping[str, Any] | None,
) -> list[dict[str, Any]]:
    """One row per range of the log: the skeleton, then every chunk in line order."""
    rows: list[dict[str, Any]] = []
    if skeleton:
        rows.append(
            {
                "id": "skeleton",
                "ln_start": skeleton["ln_start"],
                "ln_end": skeleton["ln_end"],
                "fidelity": "skeleton",
                "source": "code",
            }
        )
    rows += [
        {
            "id": c["id"],
            "ln_start": c["ln_start"],
            "ln_end": c["ln_end"],
            "fidelity": c.get("fidelity"),
            "source": summaries[c["id"]].get("source", "model"),
        }
        for c in chunks
    ]
    return rows


def build_draft_input(
    *,
    run_id: str,
    frozen_lines: int,
    chunks: Sequence[Mapping[str, Any]],
    summaries: Mapping[str, Mapping[str, Any]],
    skeleton: Mapping[str, Any] | None,
    facts: Mapping[str, Any],
    frozen: Sequence[str],
    cap: int,
) -> str:
    """The text of ``assembler-input.json``, at most ``cap`` characters.

    ``summaries`` holds an accepted summary or a stand-in for every chunk id. The facts
    are cut to ``FACTS_CAP`` first; if the whole still exceeds ``cap``, items are removed
    by priority (``_candidates``) and ``TooLarge`` is raised when none is left.
    """
    ordered = sorted(chunks, key=lambda c: c["ln_start"])
    doc: dict[str, Any] = {
        "schema": INPUT_SCHEMA,
        "step": "draft",
        "run_id": _redact(run_id),
        "frozen_lines": frozen_lines,
        "coverage": clean(_coverage(ordered, summaries, skeleton)),
        "facts": clean(dict(facts)),
        "summaries": [
            {
                "chunk": c["id"],
                "ln_start": c["ln_start"],
                "ln_end": c["ln_end"],
                "summary": clean(dict(summaries[c["id"]])),
            }
            for c in ordered
        ],
        "recent_records": recent_records(frozen),
    }
    while (over := len(_dump(doc["facts"])) - FACTS_CAP) > 0:
        if not _prune(_facts_candidates(doc["facts"], 0), over):
            break
    while (over := len(_file(doc)) - cap) > 0:
        if not _prune(_candidates(doc), over):
            raise TooLarge
    return _file(doc)


# ---- the revise step ---------------------------------------------------------


def blocking_rows(ledger: Mapping[str, Any]) -> list[dict[str, Any]]:
    """Ledger rows that block and are still open or regressed (the ids of the fix map)."""
    return [
        r
        for r in ledger.get("rows") or []
        if r.get("blocking") and r.get("status") in BLOCKING_STATUSES
    ]


def build_revise_input(
    *,
    run_id: str,
    draft_name: str,
    draft_text: str,
    rows: Sequence[Mapping[str, Any]],
) -> str:
    """The text of ``revise-input.json``: blocking findings keyed by ledger row id, the
    draft, and the instruction to return a ``fixmap-v1`` block keyed by those ids."""
    findings = [
        {
            "id": r["lid"],
            "status": r["status"],
            "severity": r.get("severity_max"),
            "category": r.get("category"),
            "claim": _redact(str(r.get("claim") or ""))[:CLAIM_CAP],
            "anchor": r.get("anchor"),
            "anchor2": r.get("anchor2"),
            "refs": r.get("refs") or [],
        }
        for r in rows
    ]
    doc = {
        "schema": REVISE_SCHEMA,
        "step": "revise",
        "run_id": run_id,
        "ids": [f["id"] for f in findings],
        "findings": findings,
        "draft": {"name": draft_name, "text": draft_text},
        "instruction": REVISE_INSTRUCTION,
    }
    return _file(clean(doc))
