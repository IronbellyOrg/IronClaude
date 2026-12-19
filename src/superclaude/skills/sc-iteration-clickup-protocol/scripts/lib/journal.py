"""The journal, the mapping, the recovery line and the read side of the reconcile (design sections 5.4 and 7).

Standard library and ``lib/state.py`` only. No function here takes or calls a ClickUp client: the reconcile reads a
listing it is given, and the one read it needs after an adoption is a callable the caller passes (``read_back``). It
sends no request and never resends a create (the send side, ``failed`` with ``not-sent`` and ``recreate``, is a later
increment).

``journal.jsonl`` is the truth; ``mapping.json`` is a view that only ``rebuild`` writes. ``append`` writes the journal
line and nothing else, so the write-ahead path does as little as possible; the caller (or ``reconcile``, for the
iterations it changed) calls ``rebuild`` at the end of its step.

Every refusal that concerns one iteration's records is a ``state.StateError`` with code ``E-CLK-STATE-INVALID`` and the
iteration's folder name in ``iteration``. This module uses ``state._now``, ``state._iso``, ``state._dump`` and
``state._atomic_write`` of its sibling, so one fake clock serves both in the tests.
"""

import hashlib
import json
import os
from datetime import datetime, timezone
from pathlib import Path

from lib import state

SCHEMA = state.MAP_SCHEMA
VERSION = state.VERSION
STATE_INVALID = state.STATE_INVALID
AMBIGUOUS = "E-CLK-AMBIGUOUS"
UNMAPPED_MATCH = "E-CLK-UNMAPPED-MATCH"
IMPORT_UNMATCHED = "E-CLK-IMPORT-UNMATCHED"
# Every code this module raises or reports (a test checks each against the data file).
CODES = (STATE_INVALID, AMBIGUOUS, UNMAPPED_MATCH, IMPORT_UNMATCHED)

RECOVERY_PREFIX = "Sync reference: "
MARKER_PREFIX = "Sync record: "
MARKER_KINDS = ("close", "comment")
LINE_KINDS = ("feature", "task", "probe")
TORN = "torn"

with open(state.SKILL_BASE / "data" / "vocabulary.json", encoding="utf-8") as _fh:
    _VOCAB = json.load(_fh)
EVENTS = tuple(_VOCAB["journal_events"])
OPS = tuple(_VOCAB["op_words"])
CAUSES = ("intent", "created", "adopted", "imported")
# The fields two events of one action, item and kind must agree on (design 7, "A torn last line").
SAME_FIELDS = {
    "intent": ("op", "list", "parent_clickup_id", "name", "sent_sha256"),
    "created": ("clickup_id",),
    "adopted": ("clickup_id",),
    "imported": ("clickup_id",),
}
# Fields an event may carry that fill the mapping item (design 5.4; the design leaves their event names open).
ITEM_FIELDS = (
    "kind",
    "parent_key",
    "person_id",
    "issues",
    "due_ms",
    "recovery_line",
    "assignee_ids",
)
IMPORT_FIELDS = (
    "name",
    "parent_clickup_id",
    "live_name_sha256",
    "live_desc_sha256",
    "repo_sources",
    "unresolved_issues",
) + ITEM_FIELDS
IMPORT_PREFIX = "import:"
# What a ``read_task`` answer may be besides the task itself, and the event each word is journaled as.
LIVE_WORDS = {"not_found": "missing", "inaccessible": "inaccessible"}


def _stamp():
    return state._iso(state._now())


def _invalid(folder, message):
    return state.StateError(STATE_INVALID, message, iteration=Path(folder).name)


def _key_text(item_key):
    return json.dumps(item_key)


def _digest(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


# ---------------------------------------------------------------- the recovery line and the marker
def _text(value, what):
    if not isinstance(value, str) or not value.strip() or "\n" in value:
        raise ValueError(f"{what} must be one non-empty line of text")
    return value


def recovery_line(team_slug, iteration_key, kind, feature_id, person_id):
    """``Sync reference: [<team slug>, <iteration key>, <kind>, <feature id>, <person id or null>]`` (a JSON array).

    A task item names its person; a feature item and the probe's scratch task have ``null`` in that place.
    """
    for what, value in (
        ("team slug", team_slug),
        ("iteration key", iteration_key),
        ("feature id", feature_id),
    ):
        _text(value, what)
    if kind not in LINE_KINDS:
        raise ValueError(f"a recovery line is for one of {LINE_KINDS}, not {kind!r}")
    if kind == "task":
        _text(person_id, "person id")
    elif person_id is not None:
        raise ValueError("only a task item names a person in its recovery line")
    return RECOVERY_PREFIX + json.dumps(
        [team_slug, iteration_key, kind, feature_id, person_id]
    )


def _valid_array(value):
    return (
        isinstance(value, list)
        and len(value) == 5
        and all(isinstance(v, str) and v for v in value[:4])
        and value[2] in LINE_KINDS
        and (
            (value[2] == "task" and isinstance(value[4], str) and value[4])
            or (value[2] != "task" and value[4] is None)
        )
    )


def _parsed_lines(text):
    """Every valid recovery line of a text (one per line that starts with the prefix), as parsed arrays."""
    if not isinstance(text, str):
        return
    for line in text.splitlines():
        line = line.strip()
        if not line.startswith(RECOVERY_PREFIX):
            continue
        try:
            value = json.loads(line[len(RECOVERY_PREFIX) :])
        except ValueError:
            continue
        if _valid_array(value):
            yield value


def parse_recovery_line(text):
    """The array of the first valid ``Sync reference: [...]`` line of ``text``, or None."""
    return next(_parsed_lines(text), None)


def _item_key_of_line(parsed):
    kind = parsed[2]
    return ["task", parsed[3], parsed[4]] if kind == "task" else [kind, parsed[3]]


def marker(iteration_key, kind, task_id):
    """``Sync record: <iteration key> <kind> <task id>``, the last line of a close or comment text."""
    if kind not in MARKER_KINDS:
        raise ValueError(f"a marker is for one of {MARKER_KINDS}, not {kind!r}")
    for what, value in (("iteration key", iteration_key), ("task id", task_id)):
        if _text(value, what) != value.strip() or " " in value:
            raise ValueError(f"{what} must hold no space")
    return f"{MARKER_PREFIX}{iteration_key} {kind} {task_id}"


# ---------------------------------------------------------------- the journal: write
def _complete(event):
    """The event as written: ``v`` first, then the common keys, ``at`` filled in; a bad event is a ``ValueError``."""
    if not isinstance(event, dict):
        raise ValueError("an event is a dict")
    if event.get("v", VERSION) != VERSION:
        raise ValueError("an event has version 1")
    for key in ("ev", "run", "action", "item_key"):
        if key not in event:
            raise ValueError(f"an event needs {key!r}")
    ev, item_key = event["ev"], event["item_key"]
    if ev not in EVENTS:
        raise ValueError(f"unknown event word {ev!r}")
    for key in ("run", "action"):
        _text(event[key], key)
    if not (
        isinstance(item_key, list)
        and item_key
        and all(isinstance(part, str) and part for part in item_key)
    ):
        raise ValueError("an item key is a non-empty list of text")
    if ev == "duplicate":
        _text(event.get("duplicate_id"), "duplicate_id")
    if ev == "intent":
        if event.get("op") not in OPS:
            raise ValueError("an intent names one op word")
        if (
            event["op"] == "create"
            and parse_recovery_line(event.get("recovery_line")) is None
        ):
            raise ValueError("a create intent carries its recovery line")
    out = {"v": VERSION}
    for key in ("ev", "run", "action", "item_key"):
        out[key] = event[key]
    out["at"] = event.get("at") or _stamp()
    out.update({k: v for k, v in event.items() if k not in out})
    return out


def _torn_tail(path):
    """``(offset, length)`` of a last line that lacks its newline, else None. A missing file has none."""
    try:
        data = path.read_bytes()  # shortcut: whole file; read only the tail if a journal grows past a few thousand lines
    except FileNotFoundError:
        return None
    if not data or data.endswith(b"\n"):
        return None
    start = data.rfind(b"\n") + 1
    return start, len(data) - start


def _write(fd, data):
    """One write call, then a flush to disk."""
    if os.write(fd, data) != len(data):
        raise OSError("short write")
    os.fsync(fd)


def _line(obj):
    return (json.dumps(obj, ensure_ascii=False) + "\n").encode("utf-8")


def append(iter_dir, event):
    """Write ``event`` as one whole line with its newline, by one write call, synced to disk before returning.

    ``event`` has ``ev``, ``run``, ``action`` and ``item_key``; ``v`` and ``at`` are filled in. When the last line of the
    file lacks its newline (a host crash in an earlier append) a newline and a ``torn`` event with the fragment's byte
    offset and length are written first; the fragment itself stays in the file. A create ``intent`` also carries its
    ``recovery_line``. Nothing else is touched: ``mapping.json`` is made by ``rebuild``.
    """
    folder = Path(iter_dir)
    event = _complete(event)
    path = folder / "journal.jsonl"
    try:
        folder.mkdir(exist_ok=True)
        new_file = not path.exists()
        tail = _torn_tail(path)
        fd = os.open(path, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o600)
        try:
            if tail is not None:
                note = {
                    "v": VERSION,
                    "ev": TORN,
                    "run": event["run"],
                    "at": event["at"],
                    "offset": tail[0],
                    "length": tail[1],
                }
                _write(fd, b"\n" + _line(note))
            _write(fd, _line(event))
        finally:
            os.close(fd)
        if new_file:  # the new directory entry must survive a crash too
            dfd = os.open(folder, os.O_RDONLY)
            try:
                os.fsync(dfd)
            finally:
                os.close(dfd)
    except OSError:
        raise _invalid(folder, f"cannot write {path}") from None
    return event


# ---------------------------------------------------------------- the journal: read
def _parse(raw):
    try:
        obj = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, ValueError):
        return None
    return obj if isinstance(obj, dict) else None


def _whole(text):
    return isinstance(text, str) and bool(text)


def _well_formed(e):
    if e.get("v") != VERSION:
        return False
    if e.get("ev") == TORN:
        return all(type(e.get(k)) is int and e[k] >= 0 for k in ("offset", "length"))
    item_key = e.get("item_key")
    return (
        e.get("ev") in EVENTS
        and _whole(e.get("run"))
        and _whole(e.get("action"))
        and _whole(e.get("at"))
        and isinstance(item_key, list)
        and bool(item_key)
        and all(_whole(part) for part in item_key)
        and (e["ev"] != "duplicate" or _whole(e.get("duplicate_id")))
    )


def _check(evs, folder):
    """The rules of design 5.4 and 7 that make a journal unusable; the first one broken is refused."""
    shown = {}  # (action, item, ev, attempt, other task) -> the fields its first event named
    named = {}  # item -> the ClickUp id its events name, since its last released or duplicate event
    caused = set()  # items with an intent, created, adopted or imported event
    for e in evs:
        item, ev = _key_text(e["item_key"]), e["ev"]
        fields = SAME_FIELDS.get(ev)
        if fields:
            ident = (
                e["action"],
                item,
                ev,
                e.get("attempt") if ev == "intent" else None,
                e.get("duplicate_id"),
            )
            values = tuple(e.get(f) for f in fields)
            if shown.setdefault(ident, values) != values:
                raise _invalid(
                    folder, f"two {ev} events of action {e['action']} disagree"
                )
        if e.get("duplicate_id"):
            if ev == "duplicate":
                named.pop(item, None)
            continue
        if ev == "released":
            named.pop(item, None)
        cid = e.get("clickup_id")
        if cid is not None and named.setdefault(item, cid) != cid:
            raise _invalid(
                folder,
                f"item {item} names two ClickUp ids with no released or duplicate event between",
            )
        if ev in CAUSES:
            caused.add(item)
        elif ev == "verified" and item not in caused:
            raise _invalid(
                folder,
                f"item {item} is verified with no intent, created, adopted or imported",
            )


def events(iter_dir):
    """Every event of ``<iter_dir>/journal.jsonl`` in order; an absent file is an empty journal.

    A last line without its newline is skipped, and so is a line a later ``torn`` event records by offset and length
    (``torn`` events themselves are not returned). Any other line that does not read, two events of one action that
    disagree, an item that names two ClickUp ids with no ``released`` or ``duplicate`` event between, and a ``verified``
    after no ``intent``, ``created``, ``adopted`` or ``imported`` raise ``E-CLK-STATE-INVALID`` for this iteration.
    """
    folder = Path(iter_dir)
    path = folder / "journal.jsonl"
    try:
        data = path.read_bytes()
    except FileNotFoundError:
        return []
    except OSError:
        raise _invalid(folder, f"cannot read {path}") from None
    chunks = data.split(b"\n")
    chunks.pop()  # b"" when the file ends with a newline, else the torn last line
    lines, offset = [], 0
    for number, raw in enumerate(chunks, 1):
        lines.append((number, offset, len(raw), _parse(raw)))
        offset += len(raw) + 1
    recorded = {
        (o["offset"], o["length"])
        for _, _, _, o in lines
        if o is not None and o.get("ev") == TORN and _well_formed(o)
    }
    found = []
    for number, start, length, obj in lines:
        if (start, length) in recorded:
            continue
        if obj is None or not _well_formed(obj):
            raise _invalid(folder, f"{path} cannot be read at line {number}")
        if obj["ev"] != TORN:
            found.append(obj)
    _check(found, folder)
    return found


# ---------------------------------------------------------------- the mapping
def _new_item(e):
    head = e["item_key"][0]
    return {
        "item_key": e["item_key"],
        "kind": e.get("kind") or (head if head in _VOCAB["item_kinds"] else None),
        "parent_key": None,
        "state": None,
        "clickup_id": None,
        "url": None,
        "name": None,
        "parent_clickup_id": None,
        "person_id": None,
        "assignee_ids": [],
        "issues": [],
        "due_ms": None,
        "sent_sha256": None,
        "live_name_sha256": None,
        "live_desc_sha256": None,
        "recovery_line": None,
        "duplicates": [],
        "last_action": None,
        "run": None,
        "closed": None,
    }


def _take(item, e, names):
    for name in names:
        if name in e:
            item[name] = e[name]


def _fold_item(item, e, pending):
    """Apply one event without ``duplicate_id`` to its item; ``pending`` is the op of the item's last intent."""
    ev = e["ev"]
    item["last_action"], item["run"] = e["action"], e["run"]
    if ev == "intent":
        item["state"] = "intent"
        pending[_key_text(e["item_key"])] = e.get("op")
        if e.get("op") == "create":
            _take(item, e, ("name", "parent_clickup_id", "sent_sha256") + ITEM_FIELDS)
    elif ev == "released":
        item["state"] = "intent"
    elif ev in ("created", "adopted"):
        item["state"] = "created"
        _take(item, e, ("clickup_id", "url"))
    elif ev in ("verified", "already-correct"):
        key = _key_text(e["item_key"])
        item["state"] = "verified"
        if ev == "verified":
            if pending.pop(key, None) == "close":
                item["state"] = "closed"
                item["closed"] = {
                    "at": e["at"],
                    "reason": e.get("reason") or "close",
                    "run": e["run"],
                }
            _take(item, e, ("live_name_sha256", "live_desc_sha256", "assignee_ids"))
    elif ev in ("unknown", "missing", "inaccessible"):
        item["state"] = ev
    elif ev == "imported":
        item["state"] = "verified"
        _take(item, e, ("clickup_id", "url") + IMPORT_FIELDS)
    elif ev == "deleted-probe":
        item["state"] = "deleted-probe"
        _take(item, e, ("clickup_id",))


def _fold_other(item, e):
    """An event with a ``duplicate_id`` is about that other task: it never changes the item's state."""
    if e["ev"] == "duplicate":
        if all(d["clickup_id"] != e["duplicate_id"] for d in item["duplicates"]):
            item["duplicates"].append(
                {
                    "clickup_id": e["duplicate_id"],
                    "ruling": e["action"],
                    "quoted": e.get("quoted"),
                    "closed_at": None,
                }
            )
    elif e["ev"] == "verified":
        for d in item["duplicates"]:
            if d["clickup_id"] == e["duplicate_id"] and d["closed_at"] is None:
                d["closed_at"] = e["at"]


def _iteration_block(folder):
    found = {}
    for entry in state.read_index(folder.parent):
        if entry["key"] == folder.name:
            found = entry
    return {
        "key": folder.name,
        "id": found.get("iteration_id"),
        "title": found.get("title"),
        "start": found.get("start"),
        "end": found.get("end"),
    }


def _mapping_of(folder, evs):
    items, pending = {}, {}
    list_id = workspace = imported_from = None
    for e in evs:
        key = _key_text(e["item_key"])
        if list_id is None and e.get("list"):
            list_id = e["list"]
        if workspace is None and e.get("workspace_id"):
            workspace = e["workspace_id"]
        if e["ev"] == "imported" and imported_from is None:
            imported_from = {
                "path": e.get("receipt_path"),
                "sha256": e.get("receipt_sha256"),
            }
        if e.get("duplicate_id"):
            if key in items:
                _fold_other(items[key], e)
            continue
        if e["ev"] in ("drift", "failed"):
            if key in items:  # these two leave the state as it was
                items[key]["last_action"], items[key]["run"] = e["action"], e["run"]
            continue
        item = items.setdefault(key, _new_item(e))
        _fold_item(item, e, pending)
    issue_index = {}
    for item in items.values():
        if item["state"] != "closed":
            for story in item["issues"]:
                issue_index.setdefault(
                    story, {"item_key": item["item_key"], "earlier": []}
                )
    return {
        "schema": SCHEMA,
        "iteration": _iteration_block(folder),
        "list": {"id": list_id, "workspace_id": workspace},
        "origin": "imported" if imported_from else "skill",
        "imported_from": imported_from,
        "items": list(items.values()),
        "issue_index": issue_index,
    }


def _read_mapping(folder):
    """The existing ``mapping.json`` as a dict, or None when there is none; an unreadable one or another schema is refused."""
    path = Path(folder) / "mapping.json"
    try:
        found = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return None
    except (OSError, ValueError):
        raise _invalid(folder, f"cannot read {path}") from None
    if not isinstance(found, dict) or found.get("schema") != SCHEMA:
        raise _invalid(folder, f"{path} is not a mapping this skill knows")
    return found


def rebuild(iter_dir):
    """Write the whole ``mapping.json`` from the journal (temporary file, then rename) and return it.

    An existing ``mapping.json`` of another schema word, or one that cannot be read, is refused and left alone. An
    item's state is that of its last event without a ``duplicate_id`` (the table of design 5.4). The probe's journal has
    no mapping.
    """
    folder = Path(iter_dir)
    if folder.name.startswith("_"):
        raise ValueError("the probe's journal has no mapping")
    _read_mapping(folder)
    if not (folder / "journal.jsonl").exists():
        raise _invalid(folder, f"{folder} has no journal")
    mapping = _mapping_of(folder, events(folder))
    try:
        state._atomic_write(folder / "mapping.json", state._dump(mapping))
    except OSError:
        raise _invalid(folder, f"cannot write {folder / 'mapping.json'}") from None
    return mapping


# ---------------------------------------------------------------- the probe's scratch task
def probe_task(probe_journal, probe_run_id):
    """The one scratch task probe run ``probe_run_id`` created: ``clickup_id``, ``list``, ``url`` and ``state``.

    ``probe_journal`` is the probe journal file or its folder. None when there is no journal, no create, or more than
    one task created by that run.
    """
    path = Path(probe_journal)
    folder = path if path.is_dir() or path.suffix == "" else path.parent
    item_key = ["probe", probe_run_id]
    mine = [e for e in events(folder) if e["item_key"] == item_key]
    ids = {
        e["clickup_id"]
        for e in mine
        if e["ev"] == "created" and not e.get("duplicate_id") and e.get("clickup_id")
    }
    if len(ids) != 1:
        return None
    mapping = _mapping_of(folder, mine)
    item = mapping["items"][0]
    return {
        "clickup_id": item["clickup_id"],
        "list": next((e["list"] for e in mine if e.get("list")), None),
        "url": item["url"],
        "state": item["state"],
    }


# ---------------------------------------------------------------- what the state root already maps
def _iteration_folders(state_root):
    try:
        names = sorted(Path(state_root).iterdir())
    except OSError:
        raise state.StateError(
            STATE_INVALID, f"cannot read the state root {state_root}"
        ) from None
    return [
        p
        for p in names
        if p.is_dir()
        and not p.name.startswith("_")
        and ((p / "journal.jsonl").exists() or (p / "mapping.json").exists())
    ]


def _event_ids(evs):
    ids = set()
    for e in evs:
        for name in ("clickup_id", "duplicate_id"):
            if e.get(name):
                ids.add(str(e[name]))
    return ids


def _mapping_ids(folder):
    found = _read_mapping(folder)
    ids = set()
    for item in (found or {}).get("items") or []:
        if isinstance(item, dict):
            if item.get("clickup_id"):
                ids.add(str(item["clickup_id"]))
            for dup in item.get("duplicates") or []:
                if isinstance(dup, dict) and dup.get("clickup_id"):
                    ids.add(str(dup["clickup_id"]))
    return ids


def _mapped_ids(state_root, loaded):
    """Every ClickUp id any iteration's journal or mapping names, a duplicate's included, and the probe's."""
    ids = set()
    for folder in _iteration_folders(state_root):
        ids |= _event_ids(loaded[folder] if folder in loaded else events(folder))
        ids |= _mapping_ids(folder)
    ids |= _event_ids(events(Path(state_root) / "_probe"))
    return ids


def _task_lines(task):
    lines = list(
        _parsed_lines(task.get("markdown_description") or task.get("description"))
    )
    lines += _parsed_lines(task.get("recovery_line"))
    return lines


def _created_ms(task):
    try:
        return int(task.get("date_created"))
    except (TypeError, ValueError):
        return None


def _created(task):
    ms = _created_ms(task)
    if ms is None:
        return None
    try:
        return datetime.fromtimestamp(ms / 1000, timezone.utc).strftime(
            "%Y-%m-%dT%H:%M:%SZ"
        )
    except (OverflowError, OSError, ValueError):
        return None


def _summary(task):
    return {
        "clickup_id": str(task["id"]),
        "url": task.get("url"),
        "name": task.get("name"),
        "created": _created(task),
    }


def unmapped_matches(listing, state_root, imports, desired, team_slug):
    """The tasks of ``listing`` that look like this skill's items but that no record names.

    A task matches when it carries a recovery line with ``team_slug`` (any iteration key), or has the exact planned name
    of a create row of ``desired`` under its planned parent. ``desired`` is the list of create rows, each a dict with
    ``name``, ``parent_clickup_id`` (None when the parent is itself a create row, or for a feature: no parent
    condition) and optionally ``item_key``. A task whose id is in no iteration's journal or mapping, in no ``duplicates``
    list, not a probe item's id and not in ``imports`` (the ClickUp ids the imported receipts name) is returned as a dict
    of ``clickup_id``, ``url``, ``name``, ``created``, ``found_by`` (``recovery-line`` or ``name``) and ``item_key``.
    """
    mapped = _mapped_ids(state_root, {}) | {str(i) for i in imports}
    found = []
    for task in listing:
        if task.get("id") is None or str(task["id"]) in mapped:
            continue
        line = next((p for p in _task_lines(task) if p[0] == team_slug), None)
        if line is not None:
            found.append(
                dict(
                    _summary(task),
                    found_by="recovery-line",
                    item_key=_item_key_of_line(line),
                )
            )
            continue
        for row in desired:
            same_parent = row.get("parent_clickup_id") is None or str(
                task.get("parent") or ""
            ) == str(row["parent_clickup_id"])
            if task.get("name") == row["name"] and same_parent:
                found.append(
                    dict(_summary(task), found_by="name", item_key=row.get("item_key"))
                )
                break
    return found


# ---------------------------------------------------------------- the reconcile, read side
def _event(ev, run, action, item_key, **extra):
    return dict({"ev": ev, "run": run, "action": action, "item_key": item_key}, **extra)


def _open_creates(evs):
    """For each item whose last event (without a ``duplicate_id``) is an ``intent`` or an ``unknown`` of a create that no
    ``created``, ``adopted`` or ``imported`` event settled: ``(last event, the create intent)``."""
    seen = {}
    for e in evs:
        if e.get("duplicate_id"):
            continue
        row = seen.setdefault(
            _key_text(e["item_key"]), {"intent": None, "settled": False}
        )
        row["last"] = e
        if e["ev"] == "intent":
            row["intent"], row["settled"] = e, False
        elif e["ev"] in ("created", "adopted", "imported"):
            row["settled"] = True
    return [
        (row["last"], row["intent"])
        for row in seen.values()
        if row["last"]["ev"] in ("intent", "unknown")
        and row["intent"] is not None
        and row["intent"].get("op") == "create"
        and not row["settled"]
    ]


def _adopt_ruling(rows, item_key):
    """The latest ``adopt`` ruling for this item key: a row of ``state.read_rulings``."""
    hit = None
    for row in rows or []:
        if row.get("kind") != "adopt":
            continue
        try:
            same = json.loads(row.get("key")) == item_key
        except (TypeError, ValueError):
            same = False
        if same:
            hit = row
    return hit


def _status_word(task):
    status = task.get("status")
    return status.get("status") if isinstance(status, dict) else status


def _verify(folder, run, action, item_key, task_id, read_back):
    """Read the task back and, only when it comes back, append ``verified``; say whether it did."""
    task = read_back(task_id)
    if not isinstance(task, dict) or str(task.get("id")) != task_id:
        return False
    text = task.get("markdown_description") or task.get("description") or ""
    append(
        folder,
        _event(
            "verified",
            run,
            action,
            item_key,
            live_name_sha256=_digest(str(task.get("name") or "")),
            live_desc_sha256=_digest(text if isinstance(text, str) else ""),
            status=_status_word(task),
            assignee_ids=[
                a.get("id") if isinstance(a, dict) else a
                for a in task.get("assignees") or []
            ],
        ),
    )
    return True


def _settle(folder, last, intent, ctx):
    item_key, action, run = intent["item_key"], intent["action"], ctx["run"]
    parsed = parse_recovery_line(intent.get("recovery_line"))
    if parsed is None:
        raise _invalid(
            folder, f"the create of {_key_text(item_key)} has no readable recovery line"
        )
    by_id = ctx["by_id"]
    matches = [t for t in ctx["listing"] if parsed in _task_lines(t)]
    base = {"iteration": folder.name, "item_key": item_key}
    ruling = _adopt_ruling(ctx["rulings"][folder], item_key)
    if ruling is not None:
        chosen = by_id.get(str(ruling["value"]))
        if chosen is None:
            return dict(
                base, outcome="ruling-task-not-found", clickup_id=str(ruling["value"])
            )
        quoted, ruled = ruling["quoted"], f"ruling:{ruling['n']}"
        tid = str(chosen["id"])
        append(
            folder,
            _event(
                "adopted",
                run,
                ruled,
                item_key,
                clickup_id=tid,
                url=chosen.get("url"),
                quoted=quoted,
            ),
        )
        others = [str(t["id"]) for t in matches if str(t["id"]) != tid]
        for other in others:
            append(
                folder,
                _event(
                    "duplicate", run, ruled, item_key, duplicate_id=other, quoted=quoted
                ),
            )
        verified = _verify(folder, run, ruled, item_key, tid, ctx["read_back"])
        ctx["changed"].add(folder)
        return dict(
            base,
            outcome="adopted",
            clickup_id=tid,
            found_by="adopt",
            verified=verified,
            duplicates=others,
        )
    if len(matches) == 1:
        task = matches[0]
        tid = str(task["id"])
        append(
            folder,
            _event(
                "created",
                run,
                action,
                item_key,
                clickup_id=tid,
                url=task.get("url"),
                found_by="recovery-line",
            ),
        )
        verified = _verify(folder, run, action, item_key, tid, ctx["read_back"])
        ctx["changed"].add(folder)
        return dict(
            base,
            outcome="adopted",
            clickup_id=tid,
            found_by="recovery-line",
            verified=verified,
            duplicates=[],
        )
    if len(matches) > 1:
        tasks = sorted(
            matches,
            key=lambda t: (_created_ms(t) is None, _created_ms(t) or 0, str(t["id"])),
        )
        return dict(
            base,
            outcome="ambiguous",
            code=AMBIGUOUS,
            tasks=[_summary(t) for t in tasks],
            ruling=f"adopt {_key_text(item_key)} <task id>",
        )
    if (
        last["ev"] == "intent"
    ):  # an intent with no later event is `unknown` on resume (design 7)
        append(
            folder,
            _event("unknown", run, action, item_key, reason="intent-without-result"),
        )
        ctx["changed"].add(folder)
    wanted_parent = intent.get("parent_clickup_id") or None
    candidates = [
        _summary(t)
        for t in ctx["listing"]
        if t.get("name") == intent.get("name")
        and (t.get("parent") or None) == wanted_parent
        and str(t["id"]) not in ctx["mapped"]
    ]
    return dict(
        base,
        outcome="unknown",
        candidates=candidates,
        search={
            "scope": ctx["scope"],
            "at": _stamp(),
            "matches": 0,
            "candidates": len(candidates),
        },
    )


def reconcile(iter_dir, listing, rulings, facts, read_back):
    """Settle the open creates of every iteration under ``iter_dir``'s state root against ``listing``; return one dict each.

    ``listing`` is the complete task listing of the search scope (the caller refuses a partial one). ``rulings`` are
    the rows of ``state.read_rulings`` for ``iter_dir``'s iteration (other iterations' own ``rulings.tsv`` are read
    here). ``facts`` holds ``run`` (the run id) and may hold ``scope`` (the list ids searched). ``read_back(task_id)``
    returns the task as ClickUp now has it, or None.

    For each item whose last event is an ``intent`` or an ``unknown`` of a create: exactly one task with the item's
    recovery line is adopted (``created`` with ``found_by: recovery-line``, then ``verified`` when ``read_back``
    returns the task); two or more are an ``ambiguous`` result (code ``E-CLK-AMBIGUOUS``, each task's id, link and
    creation time) and nothing is appended; none leaves the item ``unknown`` with the tasks of its exact name and parent
    as ``candidates``. An ``adopt`` ruling adopts the task it names and journals every other task with the line
    ``duplicate``. Nothing is sent and no create is repeated. A journal that cannot be read raises
    ``E-CLK-STATE-INVALID`` for its iteration before anything is appended. The caller holds ``writer.lock``.
    """
    own = Path(iter_dir)
    root = own.parent
    folders = _iteration_folders(root)
    loaded = {folder: events(folder) for folder in folders}
    rulings_of = {
        folder: (rulings if folder == own else state.read_rulings(folder))
        for folder in folders
    }
    mapped = _mapped_ids(root, loaded)
    tasks = [t for t in listing if t.get("id") is not None]
    scope = facts.get("scope")
    if scope is None:
        scope = sorted(
            {
                str(
                    t["list"].get("id")
                    if isinstance(t.get("list"), dict)
                    else t.get("list")
                )
                for t in tasks
                if t.get("list")
            }
        )
    ctx = {
        "run": facts["run"],
        "listing": tasks,
        "by_id": {str(t["id"]): t for t in tasks},
        "rulings": rulings_of,
        "read_back": read_back,
        "mapped": mapped,
        "scope": scope,
        "changed": set(),
    }
    results = []
    for folder in folders:
        for last, intent in _open_creates(loaded[folder]):
            results.append(_settle(folder, last, intent, ctx))
    for folder in sorted(ctx["changed"]):
        rebuild(folder)
    return results


# ---------------------------------------------------------------- importing a receipt made by hand
def _norm(name):
    return " ".join(str(name).split()).casefold()


def _person_for(name, people):
    """The one person id whose names (planning name and team-file aliases) include ``name``, else None."""
    want = _norm(name)
    hits = [
        pid
        for pid, person in people.items()
        if want in {_norm(n) for n in person.get("names", ())}
    ]
    return hits[0] if len(hits) == 1 else None


def _live_ids(task):
    ids = []
    for found in task.get("assignees") or []:
        try:
            ids.append(int(found.get("id") if isinstance(found, dict) else found))
        except (TypeError, ValueError):
            pass
    return ids


def _persons(entry, live, people):
    """``(matched person ids, names left over)`` for one receipt entry.

    A name is matched when it names exactly one person and, once the task could be read, that person's ClickUp user id
    is among the task's live assignee ids.
    """
    ids = _live_ids(live) if isinstance(live, dict) else None
    matched, left = [], []
    for name in entry["assignees"]:
        pid = _person_for(name, people)
        if pid is not None and (ids is None or people[pid]["clickup_user_id"] in ids):
            if pid not in matched:
                matched.append(pid)
        else:
            left.append(name)
    return matched, left


def _entry_issues(entry, bare_files):
    """``(refs, unresolved numbers, repo sources)`` of a receipt entry.

    A bare number that took its repository from ``default_repo`` keeps it only when the handoff holds an unprefixed
    story file of that number (``bare_files``); otherwise it stays an unresolved number.
    """
    refs, unresolved, sources = [], [], {}
    for issue in entry["issues"]:
        ref = issue["ref"]
        if issue["repo_source"] == "default-repo" and issue["number"] not in bare_files:
            ref = None
        if ref is None:
            if issue["number"] not in unresolved:
                unresolved.append(issue["number"])
            continue
        if ref not in refs:
            refs.append(ref)
        if issue["repo_source"] == "default-repo":
            sources[ref] = "default-repo"
    return refs, unresolved, sources


def _match_own(entries, info, plan):
    """Join the entries of a receipt of the run's own iteration to the planned items by issue set and children.

    Names are never compared. Returns ``(placed, problems)``: ``placed`` maps a ClickUp id to ``(item key, kind,
    parent key, person id)``; ``problems`` is a list of plain sentences, one per entry that matches nothing.
    """
    by_set = {}
    for planned in plan.get("tasks") or []:
        by_set.setdefault(frozenset(planned["stories"]), planned)
    problems, tasks, used = [], {}, {}
    for e in entries:
        cid = e["clickup_id"]
        if e["type"] != "subtask":
            continue
        i = info[cid]
        if i["unresolved"] or not i["refs"]:
            problems.append(
                f"{cid} lists an issue with no repository, or no issue at all"
            )
            continue
        planned = by_set.get(frozenset(i["refs"]))
        if planned is None:
            problems.append(f"{cid} holds the issue set of no planned task")
        elif i["matched"] != [planned["person"]] or i["left"]:
            problems.append(f"{cid} is not assigned to the person of the planned task")
        elif planned["id"] in used:
            problems.append(
                f"{cid} holds the same issue set as {used[planned['id']]}, which came first"
            )
        else:
            used[planned["id"]] = cid
            tasks[cid] = planned
    placed, features = {}, {}
    for cid, planned in tasks.items():
        fid = planned["feature"]
        placed[cid] = (
            ["task", fid, planned["person"]],
            "task",
            ["feature", fid],
            planned["person"],
        )
    for e in entries:
        cid = e["clickup_id"]
        if e["type"] != "story":
            continue
        kids = [k["clickup_id"] for k in entries if k["parent"] == cid]
        belong = {tasks[k]["feature"] for k in kids if k in tasks}
        if not kids or not all(k in tasks for k in kids) or len(belong) != 1:
            problems.append(
                f"{cid} is not the parent of task items that all belong to one planned feature"
            )
            continue
        fid = belong.pop()
        if fid in features:
            problems.append(
                f"{cid} is a second item for the planned feature of {features[fid]}"
            )
            continue
        features[fid] = cid
        placed[cid] = (["feature", fid], "feature", None, None)
    return placed, problems


def _match_legacy(entries, info):
    """An earlier iteration's items: ``["legacy", <ClickUp id>]``, whatever the shape, with no person required."""
    ids = {e["clickup_id"] for e in entries}
    placed = {}
    for e in entries:
        cid = e["clickup_id"]
        kind = "legacy-parent" if e["type"] == "story" else "legacy-task"
        parent = ["legacy", e["parent"]] if e["parent"] in ids else None
        matched = info[cid]["matched"]
        placed[cid] = (
            ["legacy", cid],
            kind,
            parent,
            matched[0] if len(matched) == 1 else None,
        )
    return placed


def _read_live(read_task, entries):
    live = {}
    for e in entries:
        answer = read_task(e["clickup_id"])
        if isinstance(answer, str):
            if answer not in LIVE_WORDS:
                raise ValueError(f"read_task answered {answer!r}")
        elif not isinstance(answer, dict):
            raise ValueError("read_task answers a task, 'not_found' or 'inaccessible'")
        live[e["clickup_id"]] = answer
    return live


def _due_ms(task):
    try:
        return int(task.get("due_date"))
    except (TypeError, ValueError):
        return None


def _imported_event(run, action, receipt, e, i, place, task, workspace_id):
    key, kind, parent_key, person = place
    ok = isinstance(task, dict)
    desc = (
        (task.get("markdown_description") or task.get("description") or "")
        if ok
        else ""
    )
    event = _event(
        "imported",
        run,
        action,
        key,
        clickup_id=e["clickup_id"],
        url=(task.get("url") if ok else None) or e["url"],
        name=(task.get("name") if ok else None) or e["name"],
        parent_clickup_id=task.get("parent")
        if ok and "parent" in task
        else e["parent"],
        kind=kind,
        parent_key=parent_key,
        person_id=person,
        assignee_ids=_live_ids(task) if ok else [],
        issues=i["refs"],
        due_ms=_due_ms(task) if ok else None,
        live_name_sha256=_digest(str(task.get("name") or "")) if ok else None,
        live_desc_sha256=_digest(desc if isinstance(desc, str) else "") if ok else None,
        list=receipt.get("list_id"),
        receipt_path=receipt["path"],
        receipt_sha256=receipt["sha256"],
        live="ok" if ok else task,
        entry=e["raw"],
    )
    if i["sources"]:
        event["repo_sources"] = i["sources"]
    if i["unresolved"]:
        event["unresolved_issues"] = i["unresolved"]
    if workspace_id:
        event["workspace_id"] = workspace_id
    return event


def import_receipt(
    iter_dir,
    receipt,
    run,
    people,
    read_task,
    plan=None,
    bare_files=(),
    workspace_id=None,
):
    """Journal every item of one receipt made by hand as an ``imported`` event of ``iter_dir`` (design 7).

    ``receipt`` is what ``lib/inputs.py`` ``read_receipt`` returns. ``people`` maps a person id to ``names`` (the planning
    name and the team-file aliases) and ``clickup_user_id``. ``read_task(id)`` is the caller's one read of a task: it
    returns the task as ClickUp has it (``name``, ``markdown_description`` or ``description``, ``assignees``, ``parent``,
    ``url``, ``due_date``), or the word ``not_found`` or ``inaccessible``; it sends nothing but a read, and a failure to
    read at all is its own exception. ``plan`` is the plan projection when the receipt is the run's own iteration (each
    receipt task must then hold exactly the issue set of one planned task with the same person, each receipt feature
    must be the parent of such tasks that all belong to one planned feature; otherwise ``E-CLK-IMPORT-UNMATCHED`` and
    nothing is written); None for an earlier iteration, whose items become ``legacy-parent`` and ``legacy-task`` items
    keyed ``["legacy", <ClickUp id>]`` and whose unknown people keep a null ``person_id``. ``bare_files`` holds the
    numbers of the unprefixed story files of the receipt's published handoff.

    An id that already holds an ``imported`` event of this receipt's SHA-256 is skipped, so a repeat writes nothing and
    a half-done import finishes without repeating an event. A task read as ``not_found`` or ``inaccessible`` is journaled
    ``missing`` or ``inaccessible`` after its ``imported`` event and does not stop the import. The caller holds
    ``writer.lock``. Returns ``action``, ``receipt_sha256``, ``imported``, ``skipped``, ``missing``, ``inaccessible``,
    ``recorded`` (every listed id has its event) and ``items`` (each ``clickup_id`` with its ``item_key`` and ``kind``).
    """
    folder = Path(iter_dir)
    sha = receipt["sha256"]
    action = IMPORT_PREFIX + sha[:12]
    entries = receipt["entries"]
    evs = events(folder)
    done = {
        e["clickup_id"]: e
        for e in evs
        if e["ev"] == "imported"
        and e.get("receipt_sha256") == sha
        and not e.get("duplicate_id")
    }
    followed = {
        (_key_text(e["item_key"]), e["ev"])
        for e in evs
        if e["ev"] in LIVE_WORDS.values() and e["action"] == action
    }

    def owed(cid):
        was = done[cid].get("live")
        return (
            was in LIVE_WORDS
            and (
                _key_text(done[cid]["item_key"]),
                LIVE_WORDS[was],
            )
            not in followed
        )

    if all(e["clickup_id"] in done and not owed(e["clickup_id"]) for e in entries):
        return _import_summary(action, sha, entries, done, 0, [])

    live = _read_live(read_task, entries)
    bare = set(bare_files)
    info = {}
    for e in entries:
        refs, unresolved, sources = _entry_issues(e, bare)
        matched, left = _persons(e, live[e["clickup_id"]], people)
        info[e["clickup_id"]] = {
            "refs": refs,
            "unresolved": unresolved,
            "sources": sources,
            "matched": matched,
            "left": left,
        }
    if plan is None:
        placed = _match_legacy(entries, info)
    else:
        placed, problems = _match_own(entries, info, plan)
        if problems:
            raise state.StateError(
                IMPORT_UNMATCHED,
                "a receipt item matches nothing the plan wants: " + "; ".join(problems),
                iteration=folder.name,
                detail={"problems": problems},
            )

    written, answered = 0, []
    for e in entries:
        cid = e["clickup_id"]
        was = done.get(cid)
        if was is None:
            append(
                folder,
                _imported_event(
                    run,
                    action,
                    receipt,
                    e,
                    info[cid],
                    placed[cid],
                    live[cid],
                    workspace_id,
                ),
            )
            written += 1
            key = placed[cid][0]
            word = None if isinstance(live[cid], dict) else live[cid]
        else:
            key, word = was["item_key"], was.get("live")
        if word in LIVE_WORDS and (_key_text(key), LIVE_WORDS[word]) not in followed:
            append(
                folder,
                _event(LIVE_WORDS[word], run, action, key, clickup_id=cid, answer=word),
            )
            answered.append((cid, word))
    rebuild(folder)
    done = {
        e["clickup_id"]: {
            "item_key": placed[e["clickup_id"]][0],
            "kind": placed[e["clickup_id"]][1],
        }
        for e in entries
    }
    return _import_summary(action, sha, entries, done, written, answered)


def _import_summary(action, sha, entries, done, written, answered):
    return {
        "action": action,
        "receipt_sha256": sha,
        "imported": written,
        "skipped": len(entries) - written,
        "missing": [c for c, w in answered if w == "not_found"],
        "inaccessible": [c for c, w in answered if w == "inaccessible"],
        "recorded": True,
        "items": [
            {
                "clickup_id": e["clickup_id"],
                "item_key": done[e["clickup_id"]]["item_key"],
                "kind": done[e["clickup_id"]].get("kind"),
            }
            for e in entries
        ],
    }
