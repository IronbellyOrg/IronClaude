"""Rulings: the append-only rulings.tsv (REQ 7.9, design sections 7.1 and 7.2).

A ruling is one row: id, time, kind, key, before, value, reason, source, by, supersedes. Rows are only appended; a
correction is a new row that names the one it supersedes. An approver-only kind carries the approver's own quoted words
as its source and the approver's id as `by`. A ruling clears
the waves that read its kind (the driver calls state.clear_from).

What the approval checks do not prove: they stop mistakes and stale previews, but they do not prove that a person
approved, because the calling agent supplies every value they compare. The protection is the skill's instructions and
the account that is allowed to write.
"""

from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path

from . import keys as keymod
from . import tables

with open(
    Path(__file__).resolve().parents[2] / "data" / "vocabulary.json", encoding="utf-8"
) as _fh:
    VOCAB = json.load(_fh)

KINDS = VOCAB["ruling_kinds"]
RETIRED = VOCAB["retired_ruling_kinds"]
APPROVER_ONLY = set(VOCAB["ruling_kinds_approver_only"])
APPROVER_OR_CITED = set(VOCAB["ruling_kinds_approver_or_cited"])
STATUS_WORDS = ["backlog", "research", "spec", "plan", "debug", "ready"]
RE_QUOTE = re.compile(r'["“][^"”]{3,}["”]')
FILE = "rulings.tsv"

PIPELINE_RULABLE = VOCAB["pipeline_levels_rulable"]
STORY_KEY_KINDS = {
    "include",
    "exclude",
    "move",
    "umbrella-real-work",
    "dependency",
    "gate",
    "route",
    "scope",
    "note",
    "start",
    "answer",
    "pipeline",
    "release-status",
    "launch",
    "assignee-remove",
    "person",
}


class RulingError(Exception):
    def __init__(self, message: str, exit_code: int = 2):
        self.code = "E-ITER-RULING-INVALID"
        self.message = message
        self.exit_code = exit_code
        super().__init__(f"{self.code}: {message}")


def _bad(msg: str, exit_code: int = 2):
    raise RulingError(msg, exit_code)


def _person(cfg: dict, pid: str) -> dict | None:
    return next((p for p in cfg["people"] if p["id"] == pid), None)


def _approver(cfg: dict) -> dict:
    return next(p for p in cfg["people"] if p["role"] == "approver")


def path_of(run) -> str:
    return str(run.p(FILE))


def read_all(run) -> list[dict]:
    p = run.p(FILE)
    return tables.read(p) if p.exists() else []


def effective(rows: list[dict]) -> list[dict]:
    """The rows still in force: those no other row names in `supersedes`. Of two corrections of the same row only the later stays.

    The file keeps every row for the record; a plan reads only these.
    """
    last_for: dict[str, str] = {}
    for r in rows:
        if r.get("supersedes"):
            last_for[r["supersedes"]] = r["id"]
    out = {r["id"] for r in rows if r["id"] in last_for}  # a row that was corrected
    out |= {  # an earlier correction of a row that a later one also corrects
        r["id"]
        for r in rows
        if r.get("supersedes") and last_for[r["supersedes"]] != r["id"]
    }
    return [r for r in rows if r["id"] not in out]


def read_effective(run) -> list[dict]:
    return effective(read_all(run))


def list_rulings(run, kind: str | None = None) -> list[dict]:
    return [r for r in read_all(run) if kind is None or r["kind"] == kind]


def latest(run, kind: str, key: str) -> dict | None:
    hit = None
    for r in read_effective(run):
        if r["kind"] == kind and r["key"] == key:
            hit = r
    return hit


def _check_value(
    cfg: dict, kind: str, key: str, value: str, reason: str, ctx: dict
) -> None:
    people = {p["id"]: p for p in cfg["people"]}
    if kind in STORY_KEY_KINDS:
        try:
            keymod.parse_key(key)
        except keymod.KeysError as exc:
            _bad(f"{kind}: key {key!r} is not a story key ({exc.message})")
    if kind == "pipeline":
        if value == "None":
            _bad(
                "pipeline: the level None is refused: a Ready item with no level never starts"
            )
        if value not in PIPELINE_RULABLE:
            _bad(f"pipeline: {value!r} is not one of {PIPELINE_RULABLE}")
    elif kind == "release-status":
        if value not in STATUS_WORDS:
            _bad(f"release-status: {value!r} is not one of {STATUS_WORDS}")
    elif kind == "launch":
        if value not in VOCAB["launch_routes"]:
            _bad("launch: the value must be watcher or manual")
    elif kind == "assignee-remove":
        assigned = [a.lower() for a in ctx.get("assignees", {}).get(key, [])]
        if value.lower() not in assigned:
            _bad(
                f"assignee-remove: {value!r} is not a login assigned to the issue {key} names"
            )
    elif kind == "feature":
        ids = [f["id"] for f in cfg["features"]] + [VOCAB["feature_other_id"]]
        if not key.strip():
            _bad("feature: the key must name a theme")
        if value not in ids:
            _bad(f"feature: {value!r} is not a configured feature id or other")
        if reason != "approver-choice":
            _bad("feature: the closed reason of this ruling is approver-choice")
    elif kind == "task-merge":
        hosts = ctx.get("proposed_merges", {})
        if hosts.get(key) != value:
            _bad(
                f"task-merge: {value!r} is not the host the brief proposed for task {key}"
            )
        if reason != "small-task":
            _bad("task-merge: the one closed reason of this ruling is small-task")
    elif kind == "person":
        p = people.get(value)
        if p is None or p["status"] != "active":
            _bad(f"person: {value!r} is not an active person")
        cands = ctx.get("candidates", {}).get(key)
        if cands is not None and value not in cands:
            why = ctx.get("candidate_why", {}).get(key, {}).get(value)
            _bad(
                f"person: {value!r} is not a candidate for {key}"
                + (f" ({why})" if why else "")
            )
    elif kind == "theme-owner":
        if not key.strip():
            _bad("theme-owner: the key must name a theme")
        if value not in people or people[value]["status"] != "active":
            _bad(f"theme-owner: {value!r} is not an active person")
    elif kind == "goal":
        if key not in people:
            _bad("goal: the key is a person id")
        if not value.strip():
            _bad("goal: the value is the goal text")
    elif kind == "gate":
        head = value.split(":", 1)[0].strip()
        if head not in VOCAB["card_gate_kinds"]:
            _bad(f"gate: the value starts with one of {VOCAB['card_gate_kinds']}")
    elif kind == "card":
        story, _, field = key.partition(":")
        m = keymod.RE_KEY.fullmatch(story)
        repos = {r["key"] for r in cfg["repositories"]}
        if not m or m.group(1) not in repos or field not in VOCAB["card_fields"]:
            _bad("card: the key is <story key>:<card field>")
        if field == "gate":
            word, allowed = value.split(":", 1)[0].strip(), "card_gate_kinds"
        else:
            word, allowed = value, VOCAB["card_field_words"].get(field)
        if allowed and word not in VOCAB[allowed]:
            _bad(f"card: {field} takes one of {VOCAB[allowed]}")
    elif kind == "move":
        if not value.strip():
            _bad("move: the value names the iteration or person the story moves to")
    elif kind in (
        "dependency",
        "route",
        "scope",
        "note",
        "start",
        "answer",
        "include",
        "exclude",
    ):
        if (
            kind
            in (
                "dependency",
                "route",
                "scope",
                "note",
                "start",
                "answer",
            )
            and not value.strip()
        ):
            _bad(f"{kind}: a value is required")


def add(
    run,
    cfg: dict,
    kind: str,
    key: str,
    value: str,
    reason: str,
    source: str,
    by: str | None = None,
    ctx: dict | None = None,
    supersedes: str = "",
    now: datetime | None = None,
    before_append=None,
) -> dict:
    """Append one ruling; returns the row. Refuses with E-ITER-RULING-INVALID (exit 2; exit 4 for a missing approver quote)."""
    ctx = ctx or {}
    if kind in RETIRED:
        _bad(f"{kind} is retired: nothing is removed without an assignee-remove ruling")
    if kind not in KINDS:
        _bad(f"{kind!r} is not a ruling kind")
    for name, val in (("key", key), ("reason", reason), ("source", source)):
        if not (val or "").strip():
            _bad(f"a ruling needs a {name}")
    approver = _approver(cfg)["id"]
    who = by or (approver if kind in APPROVER_ONLY else "session")
    if who != "session" and _person(cfg, who) is None:
        _bad(f"--by {who!r} is not a person in the config")
    if kind in APPROVER_ONLY:
        if who != approver:
            _bad(f"{kind} is an approver-only ruling and --by is not the approver")
        if not RE_QUOTE.search(source):
            _bad(f"{kind} needs the approver's quoted words as its source", exit_code=4)
    elif kind in APPROVER_OR_CITED and who == approver and not RE_QUOTE.search(source):
        _bad(
            f"{kind} recorded as the approver's needs the approver's quoted words as its source",
            exit_code=4,
        )
    _check_value(cfg, kind, key, value or "", reason, ctx)
    rows = read_all(run)
    if supersedes and supersedes not in {r["id"] for r in rows}:
        _bad(f"supersedes {supersedes!r} names no earlier ruling")
    again = next(
        (r["id"] for r in rows if supersedes and r.get("supersedes") == supersedes),
        None,
    )
    if again:
        _bad(
            f"{supersedes} was already corrected by {again}; correct the ruling still in force instead"
        )
    row = {
        "id": f"R{len(rows) + 1}",
        "time": (now or datetime.now(timezone.utc))
        .astimezone(timezone.utc)
        .strftime("%Y-%m-%dT%H:%M:%SZ"),
        "kind": kind,
        "key": key,
        "before": ctx.get("before", ""),
        "value": value or "",
        "reason": reason,
        "source": source,
        "by": who,
        "supersedes": supersedes,
    }
    tables.check_row(FILE, row)  # a refused row unfinishes nothing
    if before_append:
        before_append()
    tables.append(run.p(FILE), row)
    return row
