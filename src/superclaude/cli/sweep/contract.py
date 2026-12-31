"""The sweep's JSON as the ask relay reads it: the contract between the two modules (issue 1210).

``superclaude asks relay`` (``cli/asks/relay.py``) reads a few paths of the JSON that
``superclaude sweep run`` prints. This module is the one place that names them, so a change to
either side shows up in ``tests/sweep/test_relay_contract.py``. It imports only ``report`` (which
imports only ``models``) and the note constant of ``classify`` (which imports only ``models``), so
``cli/asks/relay.py`` can import it at load time without a cycle.
"""

from __future__ import annotations

import hashlib
import json

from .classify import NOTE_FUTURE

# The constant stays defined in ``report``: ``tests/sweep/test_classify.py`` allows ``report.py``
# to import only ``models`` from this package, so ``report`` cannot import it back from here, and
# that test is not edited. This is the same object. Follow-up FU-5 (section 11 of the issue 1210 design) moves the definition here.
from .report import ASK_SOURCE_PREFIXES  # noqa: F401  (a re-export)

# The ``--json-version`` the relay asks ``sweep run`` for, and the only one it accepts (issue 939).
# A literal, so a later builder version cannot move the relay by accident.
RELAY_JSON_VERSION = 1

# The paths of the sweep JSON that ``cli/asks/relay.py`` reads. ``[]`` means "each entry of this
# list"; every other step is an object key.
CONSUMED_FIELDS = (
    "schema_version",
    "asks[].ask_id",
    "asks[].kind",
    "asks[].row_id",
    "asks[].question",
    "asks[].options",
    "asks[].project_key",
    "asks[].project_folder",  # issue 1238: the transcript's real folder; an older sweep omits it
    "asks[].source_path",  # issue 1298: the file a file ask was written to
    "asks[].quality",
    "asks[].repairs",
    "asks[].fields",
    "asks[].expired",  # issue 1452: the session was idle over 72 hours; the relay skips the ask
    "ask_coverage.complete",
    "ask_coverage.unknown_rows",
    "ask_coverage.excluded_rows",  # issue 1285: row ids left out of ask coverage
    "report_path",
    "sources[].name",
    "sources[].unscanned",
    "scope.root",
    "scope.runs",
)

# The paths of the sweep JSON that the change watcher module (``cli/coord_watch``) reads from the
# in-process payload of the sweep module (issue 1347). Same path syntax as ``CONSUMED_FIELDS``.
# ``tests/sweep/test_watch_contract.py`` pins each name against ``report.to_json``.
WATCH_CONSUMED_FIELDS = (
    "schema_version",
    "observed_at",  # the observation identity of the watcher; it changes on every scan
    "window",
    "scope.root",
    "scope.runs",
    "rows[].row_id",
    "rows[].class",
    "rows[].waiting_kind",
    "rows[].rule",
    "rows[].policy",
    "rows[].person_started",
    "rows[].notes",
    "rows[].detail.dimensions.result",
    "rows[].detail.dimensions.progress",  # a row going quiet must publish a report (issue 1599)
    "rows[].detail.dimensions.retry",  # the request-loop mark the watcher compares (issue 1264)
    "rows[].detail.dimensions.lifecycle",  # "settled" lets the watcher read a finished row (1443)
    "sources[].name",
    "sources[].unscanned",
    "ask_coverage.complete",
)

# What decides whether a tick is quiet (no new report pair): the watcher's paths without
# ``observed_at``, which differs on every tick. The stability test of Task 5 may remove a path
# that also varies between two scans of one unchanged state; the pin only says this list is a
# subset of ``WATCH_CONSUMED_FIELDS`` without ``observed_at``.
QUIET_FINGERPRINT_FIELDS = tuple(p for p in WATCH_CONSUMED_FIELDS if p != "observed_at")

# The paths the sender (``cli/unstick``, issue 1264) reads besides the watched ones. In neither list
# above: a request time that moves every few minutes must not publish a report or wake anyone.
UNSTICK_CONSUMED_FIELDS = tuple(
    f"rows[].detail.request_loop.{name}"
    for name in (
        "session_id",
        "log_path",
        "terminals",
        "kind",
        "log_complete",
        "first_request_at",
        "newest_request_at",
        "last_reply_at",
        "helper_newest_write_at",
        "helpers_complete",
        "replaced",
    )
)


def field_values(data: object, path: str) -> list:
    """Every value the path points at, in document order; ``[]`` in a step means "each entry"."""
    nodes: list = [data]
    for step in path.split("."):
        found: list = []
        for node in nodes:
            if step.endswith("[]"):
                items = node.get(step[:-2]) if isinstance(node, dict) else None
                if isinstance(items, list):
                    found.extend(items)
            elif isinstance(node, dict) and step in node:
                found.append(node[step])
        nodes = found
    return nodes


def _text(value: object) -> str:
    return value if isinstance(value, str) else ""


def _normalized(data: object) -> object:
    """A copy of ``data`` in a fixed order, so the order of the scan never decides the fingerprint.

    ``rows`` are stably sorted by ``row_id``, each row's ``notes`` are sorted without ``NOTE_FUTURE``
    (the note "timestamp in the future" moves between rows from scan to scan, and the watcher acts on
    no such note), and ``sources`` are stably sorted by ``(name, unscanned)``. Whole rows and whole
    sources are sorted, never one path alone, so two rows that swap their classes still change the
    hash. The sort keys read only fields that are in ``QUIET_FINGERPRINT_FIELDS``. A value that is
    not a list, or a row that is not a dict, passes through unchanged; the input is not changed.
    """
    if not isinstance(data, dict):
        return data
    out = dict(data)
    rows = data.get("rows")
    if isinstance(rows, list):
        out["rows"] = sorted(
            (_normal_row(row) for row in rows),
            key=lambda row: _text(row.get("row_id")) if isinstance(row, dict) else "",
        )
    sources = data.get("sources")
    if isinstance(sources, list):
        out["sources"] = sorted(
            sources,
            key=lambda src: (
                (_text(src.get("name")), _text(src.get("unscanned")))
                if isinstance(src, dict)
                else ("", "")
            ),
        )
    return out


def _normal_row(row: object) -> object:
    notes = row.get("notes") if isinstance(row, dict) else None
    if not isinstance(notes, list):
        return row
    kept = [note for note in notes if note != NOTE_FUTURE]
    # str() as the key: a malformed, non-text note sorts by its text and never raises
    return {**row, "notes": sorted(kept, key=str)}


def fingerprint(data: object, paths: tuple[str, ...] = QUIET_FINGERPRINT_FIELDS) -> str:
    """The SHA-256 of the values at ``paths``: equal for two scans that differ only elsewhere.

    The values are read from ``_normalized(data)``: the order of ``rows``, of each row's ``notes``
    and of ``sources``, and the note "timestamp in the future", do not change the result.
    """
    data = _normalized(data)
    values = {path: field_values(data, path) for path in paths}
    text = json.dumps(values, sort_keys=True, separators=(",", ":"), default=str)
    return hashlib.sha256(text.encode("utf-8")).hexdigest()
