"""The team file loader and validator. Pure: standard library only, no network, no clock.

A refusal is a ``ConfigError`` that carries only the key path of the offending value, never the value itself
(a key path is built from fixed field names, list positions and plain identifiers; anything else shows as ``?``).
"""

import json
import os
import re
from pathlib import Path

SCHEMA = "iteration-clickup/1"
DEFAULT_PATH = "~/.config/superclaude/iteration-clickup.json"
MAX_BYTES = 64 * 1024

_TOP = (
    "schema",
    "item_prefix",
    "workspace_id",
    "list_id",
    "department",
    "priority",
    "status_open",
    "status_closed",
    "tags",
    "due_local_time",
    "approver",
    "people",
    "state_root",
)
_OPTIONAL = {"max_pages": 20, "min_interval_seconds": 1.0}

RE_DIGITS = re.compile(r"[0-9]{1,32}")
RE_UUID = re.compile(
    r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}"
)
RE_PERSON = re.compile(r"[a-z][a-z0-9-]{0,23}")
RE_TIME = re.compile(r"([01][0-9]|2[0-3]):[0-5][0-9]")
RE_KEY = re.compile(r"[A-Za-z0-9_-]{1,40}")
RE_CONTROL = re.compile(r"[\x00-\x1f\x7f]")


class ConfigError(Exception):
    """A refusal: the key path, never the value."""

    def __init__(self, key_path, missing=False):
        self.key_path = key_path
        self.missing = missing
        super().__init__(f"{'missing' if missing else 'invalid'}: {key_path}")


def _bad(path):
    raise ConfigError(path)


def _k(key):
    ok = isinstance(key, str) and RE_KEY.fullmatch(key) and not key.startswith("pk_")
    return key if ok else "?"


def _join(path, key):
    return f"{path}.{key}" if path else key


def _text(value, path, hi=200):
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


def _obj(value, path, required, optional=()):
    if not isinstance(value, dict):
        _bad(path)
    for key in value:
        if key not in set(required) | set(optional):
            _bad(_join(path, _k(key)))
    for key in required:
        if key not in value:
            _bad(_join(path, key))
    return value


def _no_tokens(value, path=""):
    """A value that looks like a ClickUp token (``pk_``) is refused wherever it stands."""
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


def validate(raw):
    """Validate a parsed team file; return it with the defaults filled, or raise ``ConfigError``."""
    if not isinstance(raw, dict):
        _bad("config")
    _no_tokens(raw)
    c = _obj(raw, "", _TOP, _OPTIONAL)
    if c["schema"] != SCHEMA:
        _bad("schema")
    out = {"schema": SCHEMA, "item_prefix": _text(c["item_prefix"], "item_prefix", 40)}
    for key in ("workspace_id", "list_id"):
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
    if not isinstance(t["common"], list):
        _bad("tags.common")
    out["tags"] = {
        "common": [
            _text(x, f"tags.common[{i}]", 100) for i, x in enumerate(t["common"])
        ],
        "feature": _text(t["feature"], "tags.feature", 100),
        "task": _text(t["task"], "tags.task", 100),
    }
    out["due_local_time"] = _pat(c["due_local_time"], "due_local_time", RE_TIME)
    out["approver"] = _pat(c["approver"], "approver", RE_PERSON)
    people = c["people"]
    if not isinstance(people, dict) or not people:
        _bad("people")
    out["people"], users, aliases = {}, set(), set()
    for pid, entry in people.items():
        path = f"people.{_k(pid)}"
        if not isinstance(pid, str) or not RE_PERSON.fullmatch(pid):
            _bad(path)
        e = _obj(entry, path, ("clickup_user_id", "aliases"))
        uid = _int(e["clickup_user_id"], f"{path}.clickup_user_id", 1)
        if uid in users or not isinstance(e["aliases"], list):
            _bad(path)
        users.add(uid)
        for i, alias in enumerate(e["aliases"]):
            key = _text(alias, f"{path}.aliases[{i}]").strip().casefold()
            if key in aliases:
                _bad(f"{path}.aliases[{i}]")
            aliases.add(key)
        out["people"][pid] = {"clickup_user_id": uid, "aliases": list(e["aliases"])}
    if out["approver"] not in out["people"]:
        _bad("approver")
    root = _text(c["state_root"], "state_root", 4096)
    if not root.startswith("/"):
        _bad("state_root")
    out["state_root"] = root
    out["max_pages"] = _int(c.get("max_pages", _OPTIONAL["max_pages"]), "max_pages", 1)
    pace = c.get("min_interval_seconds", _OPTIONAL["min_interval_seconds"])
    if (
        isinstance(pace, bool)
        or not isinstance(pace, (int, float))
        or not 0 < pace < 3600
    ):
        _bad("min_interval_seconds")
    out["min_interval_seconds"] = pace
    return out


def _no_constant(_name):
    raise ValueError("not JSON")


def expand(path, home=None):
    """Expand a leading ``~`` with ``home`` (when given) instead of the real home folder."""
    text = os.fspath(path or DEFAULT_PATH)
    if text != "~" and not text.startswith("~/"):
        return Path(text)
    base = os.fspath(home) if home is not None else os.path.expanduser("~")
    return Path(base if text == "~" else os.path.join(base, text[2:]))


def load(path=None, home=None):
    """Load and validate the team file at ``path`` (else the default path)."""
    target = expand(path, home)
    if not target.is_file():
        raise ConfigError("config", missing=True)
    try:
        raw = target.read_bytes()
        if len(raw) > MAX_BYTES:
            _bad("config")
        obj = json.loads(raw.decode("utf-8"), parse_constant=_no_constant)
    except (OSError, ValueError, RecursionError):
        _bad("config")
    return validate(obj)
