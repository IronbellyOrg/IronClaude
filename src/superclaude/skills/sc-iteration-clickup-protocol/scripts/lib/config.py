"""The team file loader and validator (design section 13). Pure: standard library only, no network, no clock.

Every refusal is a ``ConfigError`` that carries only the closed code and the key path of the
offending value, never the value itself: ``E-CLK-CONFIG-MISSING`` (no file at the path, or a
pointer whose target is missing) or ``E-CLK-CONFIG-INVALID`` (every other rule of 13.6 that the
loader can check without the network, the planning run or the end date).

A key path is built only from fixed field names, list positions and keys that are plain
identifiers, so a token-shaped or otherwise odd key shows as ``?`` and is never echoed.
"""

import copy
import json
import math
import os
import re
from datetime import date
from pathlib import Path

SCHEMA = "iteration-clickup/1"
POINTER_SCHEMA = "iteration-clickup-pointer/1"
DEFAULT_PATH = "~/.config/superclaude/iteration-clickup.json"
MAX_BYTES = 64 * 1024
MISSING = "E-CLK-CONFIG-MISSING"
INVALID = "E-CLK-CONFIG-INVALID"
WRITE_KINDS = ("create", "update", "reassign", "close", "comment", "move")

# Every default of design 13.2, held once. This is the only place in the skill that names the
# planning skill's agent and driver.
DEFAULTS = {
    "receipt_imports": [],
    "max_pages": 20,
    "min_interval_seconds": 1.0,
    "writes": {
        "create": True,
        "update": True,
        "reassign": True,
        "close": True,
        "comment": True,
        "move": False,
    },
    "text_worker": "iterplan-worker",
    "planning_scripts": "sc-iteration-plan-protocol/scripts/iterplan.py",
}

_TOP_REQUIRED = (
    "schema",
    "team_slug",
    "item_prefix",
    "workspace_id",
    "folder_id",
    "list_id",
    "department",
    "priority",
    "status_open",
    "status_closed",
    "tags",
    "due_local_time",
    "approver",
    "writer",
    "people",
    "state_root",
)
_TOP_OPTIONAL = tuple(DEFAULTS)

_UUID = r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}"
RE_SLUG = re.compile(r"[a-z][a-z0-9-]{0,31}")
RE_DIGITS = re.compile(r"[0-9]{1,32}")
RE_UUID = re.compile(_UUID)
RE_PERSON = re.compile(r"[a-z][a-z0-9-]{0,23}")
RE_TIME = re.compile(r"([01][0-9]|2[0-3]):[0-5][0-9]")
RE_DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
RE_REPO = re.compile(r"[A-Za-z0-9][A-Za-z0-9-]{0,38}/[A-Za-z0-9._-]{1,100}")
RE_WORKER = re.compile(r"[a-z][a-z0-9-]{0,63}")
RE_SCRIPTS = re.compile(r"[a-z][a-z0-9-]{0,63}/scripts/[a-z][a-z0-9_]{0,63}\.py")
RE_PLAIN_KEY = re.compile(r"[A-Za-z0-9_-]{1,40}")
RE_CONTROL = re.compile(r"[\x00-\x1f\x7f]")


class ConfigError(Exception):
    """A refusal: the key path and the code, never the offending value."""

    exit_code = 2

    def __init__(self, key_path, code):
        self.key_path = key_path
        self.code = code
        super().__init__(f"{code}: {key_path}")


def _bad(path):
    raise ConfigError(path, INVALID)


def _k(key):
    """A key as it may appear in a key path: plain identifiers only, never a token-shaped one."""
    plain = isinstance(key, str) and RE_PLAIN_KEY.fullmatch(key)
    return key if plain and not key.startswith("pk_") else "?"


def _join(path, key):
    return f"{path}.{key}" if path else key


# ---------------------------------------------------------------- reading
def _expand(text, home):
    """Expand a leading ``~`` with ``home`` (when given) instead of the real home folder."""
    text = os.fspath(text)
    if text != "~" and not text.startswith("~/"):
        return text
    base = os.fspath(home) if home is not None else os.path.expanduser("~")
    return base if text == "~" else os.path.join(base, text[2:])


def _no_constant(_name):
    raise ValueError("not JSON")


def _read(path, label):
    try:
        p = Path(path)
        if not p.exists():
            raise ConfigError(label, MISSING)
        if not p.is_file():
            _bad(label)
        with p.open("rb") as fh:
            raw = fh.read(MAX_BYTES + 1)
    except OSError:
        _bad(label)
    if len(raw) > MAX_BYTES:
        _bad(label)
    try:
        obj = json.loads(raw.decode("utf-8"), parse_constant=_no_constant)
    except (ValueError, RecursionError):
        _bad(label)
    if not isinstance(obj, dict):
        _bad(label)
    return obj


def load(path=None, home=None):
    """Load and validate the team file at ``path`` (else the default path), following one pointer level.

    ``home`` replaces the home folder used to expand ``~`` (tests pass a temporary one).
    Returns the validated team file with every default filled.
    """
    obj = _read(_expand(path or DEFAULT_PATH, home), "config")
    if obj.get("schema") == POINTER_SCHEMA:
        if set(obj) != {"schema", "config_path"}:
            _bad("config")
        target = obj["config_path"]
        if not isinstance(target, str) or not (
            target.startswith("/") or target.startswith("~/")
        ):
            _bad("config_path")
        obj = _read(_expand(target, home), "config_path")
        if obj.get("schema") == POINTER_SCHEMA:
            _bad("config_path")
    return validate(obj)


def resolve(path=None, home=None):
    """``(team file path, pointer path or None)`` of a file that ``load`` accepted.

    The team file path is the file whose bytes ``config.lock.json`` copies (never the pointer's). Call it after ``load``
    has accepted the same ``path`` and ``home``; it follows the same one pointer level."""
    first = Path(_expand(path or DEFAULT_PATH, home))
    obj = _read(first, "config")
    if obj.get("schema") != POINTER_SCHEMA:
        return first, None
    return Path(_expand(obj["config_path"], home)), first


# ---------------------------------------------------------------- checks
def _no_tokens(value, path):
    if isinstance(value, dict):
        for key, item in value.items():
            child = _join(path, _k(key))
            if isinstance(key, str) and key.lstrip().startswith("pk_"):
                _bad(child)
            _no_tokens(item, child)
    elif isinstance(value, list):
        for index, item in enumerate(value):
            _no_tokens(item, f"{path}[{index}]")
    elif isinstance(value, str) and value.lstrip().startswith("pk_"):
        _bad(path)


def _obj(value, path, required, optional=()):
    if not isinstance(value, dict):
        _bad(path)
    allowed = set(required) | set(optional)
    for key in value:
        if key not in allowed:
            _bad(_join(path, _k(key)))
    for key in required:
        if key not in value:
            _bad(_join(path, key))
    return value


def _list(value, path):
    if not isinstance(value, list):
        _bad(path)
    return value


def _text(value, path, hi=200):
    """A non-blank one-line string of at most ``hi`` characters."""
    ok = isinstance(value, str) and 0 < len(value) <= hi and value.strip()
    if not ok or RE_CONTROL.search(value):
        _bad(path)
    return value


def _pat(value, path, rx):
    if not isinstance(value, str) or not rx.fullmatch(value):
        _bad(path)
    return value


def _int(value, path, lo, hi=None):
    ok = isinstance(value, int) and not isinstance(value, bool) and value >= lo
    if not ok or (hi is not None and value > hi):
        _bad(path)
    return value


def _positive(value, path):
    ok = isinstance(value, (int, float)) and not isinstance(value, bool)
    if not ok or not math.isfinite(value) or value <= 0:
        _bad(path)
    return value


def _abs_path(value, path):
    _text(value, path, 4096)
    if not value.startswith("/"):
        _bad(path)
    return value


def _day(value, path):
    _pat(value, path, RE_DATE)
    try:
        return date.fromisoformat(value)
    except ValueError:
        _bad(path)


def _people(value):
    if not isinstance(value, dict) or not value:
        _bad("people")
    users, aliases, out = set(), set(), {}
    for pid, entry in value.items():
        path = f"people.{_k(pid)}"
        if not isinstance(pid, str) or not RE_PERSON.fullmatch(pid):
            _bad(path)
        e = _obj(entry, path, ("clickup_user_id", "aliases"))
        uid = _int(e["clickup_user_id"], f"{path}.clickup_user_id", 1)
        if uid in users:
            _bad(f"{path}.clickup_user_id")
        users.add(uid)
        names = []
        for i, alias in enumerate(_list(e["aliases"], f"{path}.aliases")):
            apath = f"{path}.aliases[{i}]"
            key = _text(alias, apath).strip().casefold()
            if key in aliases:
                _bad(apath)
            aliases.add(key)
            names.append(alias)
        out[pid] = {"clickup_user_id": uid, "aliases": names}
    return out


def _receipts(value):
    seen, out = set(), []
    for i, entry in enumerate(_list(value, "receipt_imports")):
        path = f"receipt_imports[{i}]"
        e = _obj(
            entry,
            path,
            ("path", "iteration_id", "title", "start", "end", "handoff"),
            ("default_repo",),
        )
        item = {"path": _abs_path(e["path"], f"{path}.path")}
        norm = os.path.normpath(item["path"])
        if norm in seen:
            _bad(f"{path}.path")
        seen.add(norm)
        item["iteration_id"] = _text(e["iteration_id"], f"{path}.iteration_id", 80)
        item["title"] = _text(e["title"], f"{path}.title")
        start = _day(e["start"], f"{path}.start")
        end = _day(e["end"], f"{path}.end")
        if start > end:
            _bad(f"{path}.start")
        item["start"], item["end"] = e["start"], e["end"]
        item["handoff"] = _abs_path(e["handoff"], f"{path}.handoff")
        if "default_repo" in e:
            item["default_repo"] = _pat(
                e["default_repo"], f"{path}.default_repo", RE_REPO
            )
        out.append(item)
    return out


def _writes(value):
    w = _obj(value, "writes", (), WRITE_KINDS)
    out = {}
    for kind in WRITE_KINDS:
        flag = w.get(kind, DEFAULTS["writes"][kind])
        if not isinstance(flag, bool):
            _bad(f"writes.{kind}")
        out[kind] = flag
    if out["move"]:
        _bad("writes.move")
    return out


def validate(raw):
    """Validate a parsed team file and return it with every default filled; refuse with the key path."""
    if not isinstance(raw, dict):
        _bad("config")
    _no_tokens(raw, "")
    c = _obj(raw, "", _TOP_REQUIRED, _TOP_OPTIONAL)
    if c["schema"] != SCHEMA:
        _bad("schema")
    out = {"schema": SCHEMA}
    out["team_slug"] = _pat(c["team_slug"], "team_slug", RE_SLUG)
    out["item_prefix"] = _text(c["item_prefix"], "item_prefix", 40)
    for key in ("workspace_id", "folder_id", "list_id"):
        out[key] = _pat(c[key], key, RE_DIGITS)
    d = _obj(c["department"], "department", ("field_id", "option_id", "name"))
    out["department"] = {
        "field_id": _pat(d["field_id"], "department.field_id", RE_UUID),
        "option_id": _pat(d["option_id"], "department.option_id", RE_UUID),
        "name": _text(d["name"], "department.name"),
    }
    out["priority"] = _int(c["priority"], "priority", 1, 4)
    out["status_open"] = _text(c["status_open"], "status_open", 100)
    out["status_closed"] = _text(c["status_closed"], "status_closed", 100)
    t = _obj(c["tags"], "tags", ("common", "feature", "task"))
    out["tags"] = {
        "common": [
            _text(tag, f"tags.common[{i}]", 100)
            for i, tag in enumerate(_list(t["common"], "tags.common"))
        ],
        "feature": _text(t["feature"], "tags.feature", 100),
        "task": _text(t["task"], "tags.task", 100),
    }
    out["due_local_time"] = _pat(c["due_local_time"], "due_local_time", RE_TIME)
    out["approver"] = _pat(c["approver"], "approver", RE_PERSON)
    out["people"] = _people(c["people"])
    out["writer"] = _pat(c["writer"], "writer", RE_PERSON)
    if out["writer"] not in out["people"]:
        _bad("writer")
    out["state_root"] = _abs_path(c["state_root"], "state_root")
    out["receipt_imports"] = _receipts(
        c.get("receipt_imports", copy.deepcopy(DEFAULTS["receipt_imports"]))
    )
    out["max_pages"] = _int(c.get("max_pages", DEFAULTS["max_pages"]), "max_pages", 1)
    out["min_interval_seconds"] = _positive(
        c.get("min_interval_seconds", DEFAULTS["min_interval_seconds"]),
        "min_interval_seconds",
    )
    out["writes"] = _writes(c.get("writes", {}))
    out["text_worker"] = _pat(
        c.get("text_worker", DEFAULTS["text_worker"]), "text_worker", RE_WORKER
    )
    scripts = _pat(
        c.get("planning_scripts", DEFAULTS["planning_scripts"]),
        "planning_scripts",
        RE_SCRIPTS,
    )
    if scripts.split("/")[0] == "src":  # a source-tree path, never an installed skill
        _bad("planning_scripts")
    out["planning_scripts"] = scripts
    return out
