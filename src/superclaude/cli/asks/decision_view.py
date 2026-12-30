"""The shared read model of the outstanding-decision ledger (issue 989, requirements 8 and 10.2).

``build_view`` turns one ``Fold`` into the ``decisions-view/1`` dict that the coordinator's text
view, the dashboard and Decide's scorer all read (requirements 10.2); none of them folds files
itself. It is a pure function of the fold, the annotation events it is given and ``now``: it opens
no file. The fold holds no annotations (``flagged`` words, ``classified``, ``decided``,
``source_retired``), so the caller passes them in (``annotations_of`` pulls them out of the same
``read_source`` results the fold was built from).

Also here, so the command of Task 19 reuses them and nothing else prints these lines:

* ``fingerprint`` (requirements 8.2): SHA-256 over the identity-bearing fields of the open entries;
* ``LastShown`` (requirements 8.3): the one state file per Coordinator root, with its lock and the
  rename-invalid rule;
* the renderers and the sentinel lines of requirements 8.1 and 8.4.
"""

from __future__ import annotations

import contextlib
import hashlib
import json
import re
from collections import defaultdict
from collections.abc import Iterable, Iterator, Mapping
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any

from superclaude.cli.engine.clock import iso_utc, parse_time
from superclaude.cli.engine.state import (
    LOCK_TIMEOUT_SECONDS,
    locked,
    private_umask,
    root_key,
    state_base,
    write_atomic,
)
from superclaude.cli.sweep.report import sanitize

from .decision_fold import Fold, Resolved, Row
from .decision_record import PIPELINES
from .decision_store import ReadResult

SCHEMA = "decisions-view/1"
LAST_SHOWN_VERSION = 1
LOCK_NAME = "decisions-view.lock"
STATE_FOLDER = "decisions-view"
ANNOTATION_EVENTS = ("flagged", "classified", "decided", "source_retired")
QUESTION_CHARS = (
    160  # requirements 8.4: the question column keeps its first 160 characters
)

# ----------------------------------------------------- the lines (requirements 8.1, 8.4, 8.5)

# Reason tokens of ``outstanding: failed <reason>`` (requirements 8.1), in the order a damaged
# ledger is reported when several apply.
FAILURE_TOKENS = (
    "exception",
    "lock_timeout",
    "damaged_source",
    "newer_version",
    "missing_source",
    "coordinator_checkout_missing",
    "coordinator_checkout_ambiguous",
    "state_write_failed",
)
NO_OUTSTANDING_LINE = (
    "No outstanding decisions."  # the request path only (requirements 8.1)
)


def unchanged_line(fingerprint_hex: str) -> str:
    return f"outstanding: unchanged {fingerprint_hex[:8]}"


def empty_line(fingerprint_hex: str) -> str:
    return f"outstanding: empty {fingerprint_hex[:8]}"


def failed_line(reason: str) -> str:
    return f"outstanding: failed {reason}"


def damaged_line(count: int, path: object) -> str:
    """The first line of the request path on a damaged ledger (requirements 8.1)."""
    return f"ledger damaged: {count} unreadable lines in {path}"


def retired_line(count: int) -> str:
    return f"{count} open questions from retired worktrees"


def scan_line(view: dict) -> str:
    """``scan: <last complete scan time> <coverage labels>`` (requirements 8.4)."""
    return " ".join(["scan:", view["scan_at"] or "unknown", *view["coverage"]])


# ------------------------------------------------------------------------- the read model

_STATUS_OF_LABEL = {"ok": "ok", "damaged": "damaged", "newer_version": "newer_version"}


def _source_status(label: str, retired: bool) -> str:
    """``ok`` | ``missing`` | ``damaged`` | ``retired`` (requirements 10.2) or ``newer_version``.

    ``newer_version`` is added to the table's four values: a source with a line of a higher ``v``
    is neither damaged nor missing, and ``failure_reason`` must tell the three apart. A source that
    is unreadable for any other reason is ``missing``: it is readable in neither form (8.1).
    """
    status = _STATUS_OF_LABEL.get(label, "missing")
    return "retired" if retired and status == "ok" else status


def annotations_of(sources: Iterable[tuple[str, ReadResult]]) -> list[dict]:
    """The annotation events of the sources a fold was built from (pure; no I/O)."""
    return [
        event
        for _, result in sources
        for event in result.events
        if event.get("event") in ANNOTATION_EVENTS
    ]


@dataclass
class _Notes:
    """What the annotations say about one ask."""

    flags: set
    words: list
    category: str | None = None
    complexity: str | None = None
    decided: list | None = None
    retired: bool = False


def _notes(annotations: Iterable[dict]) -> tuple[dict[str, _Notes], set[str]]:
    """Per-ask notes, and the file names a ``source_retired`` line names. Deterministic: events
    are taken once per ``event_id`` (a mirror repeats its source's lines) in ``(at, event_id)`` order."""
    seen: dict[str, dict] = {}
    for event in annotations:
        if event.get("event") in ANNOTATION_EVENTS and isinstance(
            event.get("event_id"), str
        ):
            seen.setdefault(event["event_id"], event)
    notes: dict[str, _Notes] = defaultdict(lambda: _Notes(set(), [], decided=[]))
    retired_sources: set[str] = set()
    for event in sorted(seen.values(), key=lambda e: (str(e.get("at")), e["event_id"])):
        name, ask_id = event["event"], event.get("ask_id")
        if name == "source_retired" and isinstance(event.get("source"), str):
            retired_sources.add(event["source"])
        if not isinstance(ask_id, str):  # a source-level line, for example torn_tail
            continue
        note = notes[ask_id]
        if name == "flagged":
            note.flags.add(event["reason"])
            words = event.get("words")
            if isinstance(words, str) and words and words not in note.words:
                note.words.append(words)
        elif name == "classified":
            note.category, note.complexity = event["category"], event["complexity"]
        elif name == "decided":
            note.decided.append(
                {
                    k: event.get(k)
                    for k in (
                        "pipeline",
                        "config",
                        "attempt",
                        "status",
                        "answer",
                        "tokens",
                        "seconds",
                        "result_ref",
                        "at",
                        "by",
                        "event_id",
                    )
                }
            )
        elif name == "source_retired":
            note.retired = True
    for note in notes.values():
        note.decided.sort(
            key=lambda d: (
                PIPELINES.index(d["pipeline"]) if d["pipeline"] in PIPELINES else 99,
                d["config"],
                d["attempt"],
                str(d["at"]),
                d["event_id"],
            )
        )
    return notes, retired_sources


def _answer(resolved: Resolved) -> dict:
    return {
        "channel": resolved.channel,
        "answer": resolved.answer,
        "evidence_at": resolved.evidence_at,
        "match": resolved.match,
        "evidence": resolved.evidence,
        "time_to_answer_s": resolved.seconds,
        "time_to_answer_reason": resolved.seconds_reason,
        "by": resolved.by,
        "via": resolved.via,
        "event_id": resolved.event_id,
    }


def _age_s(row: Row, now: datetime) -> int | None:
    asked = parse_time(row.asked_at)
    if row.status != "open" or asked is None:
        return None
    return max(
        0, int((now - asked).total_seconds())
    )  # display only, so a clock skew shows 0


def _item(
    row: Row,
    now: datetime,
    note: _Notes | None,
    resolved: Resolved | None,
    twins: list[str],
    with_decided: bool,
) -> dict:
    note = note or _Notes(set(), [], decided=[])
    closed = row.status != "open"
    flags = (
        set(row.flags) | note.flags | ({"source_retired"} if note.retired else set())
    )
    return {
        "code": row.code,
        "ask_id": row.ask_id,
        "worktree": row.worktree,
        "session": row.session,
        "run": row.run,
        "dispatch": row.dispatch,
        "kind": row.kind,
        "question": row.question,
        "options": row.options,
        "payload_hash": row.payload_hash,
        "source": row.source,
        "asked_at": row.asked_at,
        "age_s": _age_s(row, now),
        "status": row.status,
        "flags": sorted(flags),
        "flag_words": list(note.words),
        "possible_duplicates": list(twins),
        "source_retired": note.retired,
        "category": note.category,
        "complexity": note.complexity,
        "answer": _answer(resolved) if resolved is not None else None,
        "decided": list(note.decided) if (with_decided or closed) else [],
    }


def build_view(
    fold: Fold,
    now: datetime,
    *,
    history: bool = False,
    decided: bool = False,
    annotations: Iterable[dict] = (),
    scan_at: str | None = None,
    labels: Iterable[str] = (),
    locations: Mapping[str, tuple[str, str]] | None = None,
) -> dict:
    """The ``decisions-view/1`` read model of ``fold`` at ``now`` (requirements 10.2). Pure.

    ``history`` adds answered and withdrawn entries (resolved history); without it ``items`` holds
    open entries only. ``decided`` adds the Decide results of open entries; the results of a
    closed entry are always carried. ``annotations`` are the annotation events (``annotations_of``),
    ``scan_at`` the time of the last complete scan the view rests on, ``labels`` the coverage labels
    that are not source problems (for example ``cursor_behind``), and ``locations`` maps a source
    file name to ``(path, read_from)`` with ``read_from`` ``source`` or ``mirror`` (default
    ``(None, "source")``). ``complete`` is the fold's own flag and no label set.
    """
    notes, retired_sources = _notes(annotations)
    resolved = {r.ask_id: r for r in fold.resolved}
    twins = {
        f.ask_id: list(f.detail) for f in fold.flags if f.name == "possible_duplicate"
    }
    coverage = sorted(set(labels))
    where = locations or {}
    return {
        "schema": SCHEMA,
        "generated_at": iso_utc(now),
        "scan_at": scan_at,
        "coverage": coverage,
        "sources": [
            {
                "name": name,
                "path": where.get(name, (None, "source"))[0],
                "read_from": where.get(name, (None, "source"))[1],
                "status": _source_status(label, name in retired_sources),
            }
            for name, label in fold.coverage.items()
        ],
        "problems": [
            {"source": p.source, "offset": p.offset, "reason": p.reason}
            for p in fold.problems
        ],
        "skipped_newer": fold.skipped_newer,
        "complete": fold.complete and not coverage,
        "items": [
            _item(
                row,
                now,
                notes.get(row.ask_id),
                resolved.get(row.ask_id),
                twins.get(row.ask_id, []),
                decided,
            )
            for row in fold.rows
            if history or row.status == "open"
        ],
    }


def failure_reason(view: dict) -> str | None:
    """The ``outstanding: failed`` token a view of an unreadable ledger must give, or None.

    ``damaged_source``, ``newer_version`` and ``missing_source`` are read from the per-source
    status, so a label such as ``cursor_behind`` is not a failure (requirements 8.1, 8.2).
    """
    statuses = {s["status"] for s in view["sources"]}
    if "damaged" in statuses:
        return "damaged_source"
    if "newer_version" in statuses or view["skipped_newer"]:
        return "newer_version"
    if "missing" in statuses:
        return "missing_source"
    return None


# ------------------------------------------------------------ the fingerprint (requirements 8.2)


def fingerprint(view: dict) -> str:
    """SHA-256 hex of the canonical JSON of ``[ask_id, payload_hash, status, flag kinds]`` per open entry.

    Entries are sorted by ``ask_id`` and flag kinds are a sorted set. Age, scan time, coverage
    labels, flag counts, candidate words, classification and Decide results are not read, so a
    second candidate of an existing flag kind changes nothing; answered and withdrawn entries are
    not in it, so answering removes one entry and changes it once. It is pure: a damaged source
    cannot be told from this value, so ``LastShown.store`` refuses a view ``failure_reason`` names.
    """
    entries = [
        [
            item["ask_id"],
            item["payload_hash"],
            item["status"],
            sorted(set(item["flags"])),
        ]
        for item in view["items"]
        if item["status"] == "open"
    ]
    entries.sort(key=lambda entry: entry[0])
    text = json.dumps(
        entries, sort_keys=True, separators=(",", ":"), ensure_ascii=False
    )
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def change_state(view: dict, shown: "Shown | None") -> str:
    """``list`` (changed, nonempty: print it and store), ``empty`` (print the empty sentinel and
    store) or ``unchanged`` (print the unchanged sentinel), requirements 8.1 cases 1 to 3."""
    if shown is not None and shown.fingerprint == fingerprint(view):
        return "unchanged"
    return "list" if any(i["status"] == "open" for i in view["items"]) else "empty"


# ---------------------------------------------------------- the last-shown state (requirements 8.3)

_HEX64 = re.compile(r"[0-9a-f]{64}")


@dataclass(frozen=True)
class Shown:
    fingerprint: str
    shown_at: str


class ViewIncomplete(Exception):
    """A view of a damaged, newer-format or missing source may not be stored."""

    def __init__(self, reason: str):
        super().__init__(reason)
        self.reason = reason


class LastShown:
    """The fingerprint last printed for one Coordinator checkout root.

    One file per root at ``state_base()/superclaude/decisions-view/<root_key>.json`` (requirements
    8.3); ``state_home`` replaces ``state_base``'s default (a test points it at ``tmp_path``). The
    caller holds ``lock()`` across its read, its print and its write; ``read`` and ``write`` take no
    lock themselves, because a second ``flock`` in one process would wait for the first.
    """

    def __init__(self, root: str | Path, state_home: str | Path | None = None):
        self.root = Path(root).resolve()
        self.path = (
            state_base(state_home)
            / "superclaude"
            / STATE_FOLDER
            / f"{root_key(self.root)}.json"
        )

    @contextlib.contextmanager
    def lock(self, timeout: float = LOCK_TIMEOUT_SECONDS) -> Iterator[None]:
        """``decisions-view.lock`` beside the state file; ``LockTimeout`` after ``timeout`` s.

        The private umask is entered first: ``locked`` makes the folder under the process umask.
        """
        with private_umask(), locked(self.path, LOCK_NAME, timeout):
            yield

    def _usable(self, data: Any) -> bool:
        return (
            isinstance(data, dict)
            and data.get("v") == LAST_SHOWN_VERSION
            and data.get("root") == str(self.root)
            and isinstance(data.get("fingerprint"), str)
            and _HEX64.fullmatch(data["fingerprint"]) is not None
            and isinstance(data.get("shown_at"), str)
        )

    def read(self, now: datetime) -> Shown | None:
        """The stored fingerprint, or None for a first run.

        An unreadable, wrong-version or wrong-root file is renamed ``<name>.invalid-<UTC time>``
        (``-<n>`` is added when that name exists, as ``store._set_aside_damaged`` does, so an
        earlier invalid file is never overwritten) and None is returned: it is a first run, never
        "unchanged". A rename that fails raises ``OSError`` and the caller reports
        ``state_write_failed``.
        """
        try:
            data = json.loads(self.path.read_text(encoding="utf-8"))
        except FileNotFoundError:
            return None
        except (OSError, ValueError, RecursionError):
            data = None
        if self._usable(data):
            return Shown(data["fingerprint"], data["shown_at"])
        stamp = iso_utc(now).replace("-", "").replace(":", "")
        target = self.path.with_name(f"{self.path.name}.invalid-{stamp}")
        n = 0
        while target.exists():
            n += 1
            target = self.path.with_name(f"{self.path.name}.invalid-{stamp}-{n}")
        self.path.rename(target)
        return None

    def write(self, fingerprint_hex: str, now: datetime) -> None:
        """Store ``fingerprint_hex`` with ``write_atomic`` inside ``private_umask`` (mode 0600)."""
        with private_umask():
            write_atomic(
                self.path,
                {
                    "v": LAST_SHOWN_VERSION,
                    "root": str(self.root),
                    "fingerprint": fingerprint_hex,
                    "shown_at": iso_utc(now),
                },
            )

    def store(self, view: dict, now: datetime) -> None:
        """Store the fingerprint of ``view``; raise ``ViewIncomplete`` instead when a source is
        damaged, newer or missing, so a damaged source never advances the stored value."""
        reason = failure_reason(view)
        if reason is not None:
            raise ViewIncomplete(reason)
        self.write(fingerprint(view), now)


# ---------------------------------------------------------------- the renderers (requirements 8.4)


def age_text(seconds: int | None) -> str:
    """``45s``, ``12m``, ``3h`` or ``2d``; ``-`` when the ask has no time."""
    if seconds is None:
        return "-"
    for limit, size, unit in ((60, 1, "s"), (3600, 60, "m"), (86400, 3600, "h")):
        if seconds < limit:
            return f"{seconds // size}{unit}"
    return f"{seconds // 86400}d"


_SWEEP_ESCAPES = re.compile(r"\\([\\|\[\]])|&(lt|gt);")


def _unescape(text: Any) -> Any:
    """Undo the six escapes of ``sweep.report.sanitize`` in one left-to-right pass.

    Both ledger writers store question and option text in the sweep's cleaned form (so their payload
    hashes agree), and ``sanitize`` is not idempotent: running it again doubles every backslash it
    added. Display undoes the escapes first and cleans once. The result is always passed through
    ``sanitize`` before it is shown, so text that was never cleaned stays cell-safe (it loses one
    backslash level where it held a backslash before ``\\ | [ ]``).
    """
    if not isinstance(text, str):
        return text
    return _SWEEP_ESCAPES.sub(
        lambda m: m.group(1) or ("<" if m.group(2) == "lt" else ">"), text
    )


def _option_lines(options: list | None) -> list[str]:
    lines = []
    for i, option in enumerate(options or [], 1):  # numbered as in the relay body
        label = _unescape(option.get("label", ""))
        description = _unescape(option.get("description", ""))
        lines.append(
            sanitize(f"{i}. {label}" + (f" - {description}" if description else ""))
        )
    return lines


def render_outstanding(view: dict) -> str:
    """The outstanding list (requirements 8.4), or ``No outstanding decisions.`` when none is open.

    First line ``scan: ...``; then, oldest ``asked_at`` first, ``<code> | <worktree> | <age> |
    <question, first 160 characters> | <flags or ->`` and the options numbered; a flagged entry adds
    its candidate words on an indented line; entries that name each other in ``possible_duplicates``
    share one line naming every code; asks of retired worktrees are one counted last line. No header,
    no table border, no DONE / NEXT table. Only open entries appear, whatever the view holds.
    """
    open_items = [i for i in view["items"] if i["status"] == "open"]
    if not open_items:
        return NO_OUTSTANDING_LINE
    shown = [i for i in open_items if not i["source_retired"]]
    by_id = {i["ask_id"]: i for i in shown}
    out = [scan_line(view)]
    done: set[str] = set()
    for item in shown:
        if item["ask_id"] in done:
            continue
        group = [by_id[a] for a in item["possible_duplicates"] if a in by_id] or [item]
        done.update(i["ask_id"] for i in group)
        flags = [f for f in item["flags"] if f != "source_retired"]
        out.append(
            " | ".join(
                [
                    ", ".join(i["code"] or i["ask_id"] for i in group),
                    sanitize(item["worktree"] or "-"),
                    age_text(item["age_s"]),
                    # undone before the cut, so the cut never lands inside an escape
                    sanitize(_unescape(item["question"] or "-")[:QUESTION_CHARS]),
                    ",".join(flags) or "-",
                ]
            )
        )
        out += _option_lines(item["options"])
        if item["flag_words"]:
            out.append(
                "  words: " + " / ".join(sanitize(w) for w in item["flag_words"])
            )
    retired = len(open_items) - len(shown)
    if retired:
        out.append(retired_line(retired))
    return "\n".join(out)
