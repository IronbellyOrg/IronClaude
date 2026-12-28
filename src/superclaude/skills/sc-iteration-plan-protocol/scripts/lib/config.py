"""Team file loader and validator. Pure: standard library only, no network, no GitHub.

Every refusal is a ConfigError that carries the error code and the key path of the offending value:
E-ITER-CONFIG-MISSING (the file does not exist) or E-ITER-CONFIG-INVALID (not JSON, wrong schema, a leftover placeholder, a
token-shaped value, a bad login, or a key later waves read that is missing). There are no built-in team values.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import zoneinfo
from pathlib import Path

SCHEMA = "iteration-plan/1"
DEFAULT_CONFIG_PATH = "~/.config/superclaude/iteration-plan.json"
DEFAULT_RUN_ROOT = "~/.local/state/superclaude/iteration-plan/runs"
DEFAULT_CLICKUP_SKILL = "iteration-clickup"

with open(
    Path(__file__).resolve().parents[2] / "data" / "vocabulary.json", encoding="utf-8"
) as _fh:
    VOCAB = json.load(_fh)
with open(
    Path(__file__).resolve().parents[2] / "data" / "release-pieces.json",
    encoding="utf-8",
) as _fh:
    STATUS_WORDS = tuple(json.load(_fh)["status_words"])
ACCESS_WORDS = ("none", "read", "write")  # the words the selection ranks
LOADS = ("normal", "light")
WRITE_KINDS = VOCAB["write_kinds"]
LINK_KINDS = VOCAB["write_kinds_default_off"]
RE_LOGIN = re.compile(r"^[A-Za-z0-9](?:[A-Za-z0-9-]{0,38})$")
RE_TOKEN = re.compile(
    r"(gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|xox[abprs]-[A-Za-z0-9-]{10,}|sk-[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16})"
)
RE_PLACEHOLDER = re.compile(
    r"(<[^<>\s][^<>]*>|CHANGE[-_ ]?ME|REPLACE[-_ ]?ME|\bTODO\b)", re.IGNORECASE
)

TOP = {
    "schema": 1,
    "organization": 1,
    "project_number": 1,
    "iteration_field": 1,
    "time_zone": 1,
    "repositories": 1,
    "people": 1,
    "writer": 1,
    "capability_tags": 1,
    "areas": 1,
    "features": 0,
    "tasks": 0,
    "light_profile": 0,
    "minimum_stories": 0,
    "writes": 0,
    "release": 0,
    "run_root": 0,
    "branch_issue_pattern": 0,
    "clickup_skill": 0,
}  # fmt: skip  (1 = required)
PERSON_KEYS = {
    "id",
    "name",
    "login",
    "role",
    "status",
    "since",
    "load",
    "share",
    "access",
    "capabilities",
    "launch",
}
RELEASE_REQUIRED = (
    "trigger_label",
    "status_field",
    "pipeline_field",
    "approved_field",
    "approved_option",
)


class ConfigError(Exception):
    def __init__(self, code: str, key_path: str, message: str):
        self.code = code
        self.key_path = key_path
        self.message = message
        self.exit_code = 2
        super().__init__(
            f"{code}: {key_path}: {message}" if key_path else f"{code}: {message}"
        )


def _bad(path: str, msg: str):
    raise ConfigError("E-ITER-CONFIG-INVALID", path, msg)


def load(path: str | None = None) -> dict:
    """Load and validate the team file named by path (else the install default).

    Returns {"config": <normalized config>, "path": <team file>, "sha256": <hex>}.
    """
    first = os.path.expanduser(path or DEFAULT_CONFIG_PATH)
    p = Path(first)
    if not p.is_file():
        raise ConfigError("E-ITER-CONFIG-MISSING", "config", f"file not found: {first}")
    try:
        obj = json.loads(p.read_text(encoding="utf-8"))
    except (ValueError, UnicodeDecodeError) as exc:
        _bad("config", f"not valid JSON: {exc.__class__.__name__}")
    return {
        "config": validate(obj),
        "path": first,
        "sha256": hashlib.sha256(p.read_bytes()).hexdigest(),
    }


def _walk_strings(obj, path=""):
    if isinstance(obj, str):
        yield path, obj
    elif isinstance(obj, dict):
        for k, v in obj.items():
            yield from _walk_strings(v, f"{path}.{k}" if path else str(k))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from _walk_strings(v, f"{path}[{i}]")


def _obj(v, path, allowed, required=()):
    """`v` as an object with no key outside `allowed` and every key of `required`."""
    if not isinstance(v, dict):
        _bad(path, "must be an object")
    for k in v:
        if k not in allowed:
            _bad(f"{path}.{k}" if path else k, "unknown key")
    for k in required:
        if k not in v:
            _bad(f"{path}.{k}" if path else k, "required key is missing")
    return v


def _rows(c: dict, key: str, allowed, required) -> list:
    rows = c.get(key, [])
    if not isinstance(rows, list):
        _bad(key, "must be a list")
    return [_obj(r, f"{key}[{i}]", allowed, required) for i, r in enumerate(rows)]


def _login(v, path):
    if not isinstance(v, str) or not RE_LOGIN.match(v):
        _bad(path, "is not a GitHub login")
    return v


def _one_of(v, path, words):
    if v not in words:
        _bad(path, f"must be one of {', '.join(words)}")


def _positive(v, path):
    if isinstance(v, bool) or not isinstance(v, int) or v < 1:
        _bad(path, "must be a positive whole number")


def _no_repeat(rows: list, table: str, field: str):
    seen: list = []
    for i, r in enumerate(rows):
        if not isinstance(r[field], str) or not r[field].strip():
            _bad(f"{table}[{i}].{field}", "must be a non-empty text")
        if r[field] in seen:
            _bad(f"{table}[{i}].{field}", "is used twice")
        seen.append(r[field])


def validate(raw: dict) -> dict:
    """Validate a parsed team file and return it with every default filled. Refuses with the key path."""
    if not isinstance(raw, dict):
        _bad("config", "the top level must be an object")
    for path, s in _walk_strings(raw):
        if RE_TOKEN.search(s):
            _bad(path, "holds a token-shaped value (the value is not shown)")
        if RE_PLACEHOLDER.search(s):
            _bad(path, "is a leftover placeholder; fill in your team's value")
    c = _obj(raw, "", set(TOP), [k for k, need in TOP.items() if need])
    if c["schema"] != SCHEMA:
        _bad("schema", f"must be exactly {SCHEMA}")
    org = _login(c["organization"], "organization")
    _positive(c["project_number"], "project_number")
    try:
        zoneinfo.ZoneInfo(c["time_zone"])
    except Exception:
        _bad("time_zone", "is not an IANA time zone")

    repos = _rows(
        c,
        "repositories",
        {"key", "repo", "in_scope", "watched"},
        ("key", "repo", "in_scope"),
    )
    for i, r in enumerate(repos):
        if not re.fullmatch(r"[^/\s]+/[^/\s]+", str(r["repo"])):
            _bad(f"repositories[{i}].repo", "must be owner/name")
        if str(r["repo"]).split("/")[0].lower() != org.lower():
            _bad(f"repositories[{i}].repo", "the owner must equal organization")
        r.setdefault("watched", False)
    _no_repeat(repos, "repositories", "key")
    keys = {r["key"] for r in repos}
    people = _rows(
        c,
        "people",
        PERSON_KEYS,
        ("id", "name", "login", "role", "status", "access", "capabilities"),
    )
    for i, p in enumerate(people):
        _login(p["login"], f"people[{i}].login")
        _obj(p["access"], f"people[{i}].access", keys, keys)
        for key, word in p["access"].items():
            _one_of(word, f"people[{i}].access.{key}", ACCESS_WORDS)
        p.setdefault("load", "normal")
        p.setdefault("share", 1)
        p.setdefault("launch", "watcher")
        if not isinstance(p["role"], str) or not p["role"].strip():
            _bad(f"people[{i}].role", "must be a non-empty text")
        _one_of(p["status"], f"people[{i}].status", VOCAB["person_status"])
        _one_of(p["launch"], f"people[{i}].launch", VOCAB["launch_routes"])
        _one_of(p["load"], f"people[{i}].load", LOADS)
        if p["status"] == "active":  # only an active person's share divides
            _positive(p["share"], f"people[{i}].share")
    _no_repeat(people, "people", "id")
    approvers = [p for p in people if p["role"] == "approver"]
    if len(approvers) != 1 or approvers[0]["status"] != "active":
        _bad("people", "exactly one person must have role approver, and be active")
    if c["writer"] != approvers[0]["id"]:
        _bad("writer", "must be the person id of the approver")
    if any(p["load"] == "light" for p in people) and "light_profile" not in c:
        _bad("light_profile", "required when anyone has load light")
    lp = c.get("light_profile")
    if lp is not None:
        _obj(lp, "light_profile", {"sizes", "max_share_percent", "max_stories", "exclude"}, ("sizes", "max_share_percent", "max_stories", "exclude"))  # fmt: skip

    tags = _rows(c, "capability_tags", {"tag", "meaning"}, ("tag", "meaning"))
    areas = _rows(
        c,
        "areas",
        {"id", "owner", "meaning", "title_words"},
        ("id", "owner", "meaning", "title_words"),
    )
    features = _rows(
        c,
        "features",
        {"id", "name", "meaning", "themes"},
        ("id", "name", "meaning", "themes"),
    )
    if any(f["id"] == VOCAB["feature_other_id"] for f in features):
        _bad("features", "the id other is reserved for the fixed Other feature")
    tasks = _obj(c.get("tasks", {}), "tasks", {"min_stories"})
    writes_in = _obj(c.get("writes", {}), "writes", set(WRITE_KINDS))
    writes = {k: writes_in.get(k, k not in LINK_KINDS) for k in WRITE_KINDS}

    release = c.get("release")
    if release is not None:
        _obj(release, "release", {*RELEASE_REQUIRED, "status_word"}, RELEASE_REQUIRED)
        release = {**release, "status_word": release.get("status_word", "ready")}
        _one_of(release["status_word"], "release.status_word", STATUS_WORDS)
    elif any(r["watched"] for r in repos):
        _bad("release", "required when any repository has watched true")
    pattern = c.get("branch_issue_pattern")
    if pattern is not None and "{number}" not in str(pattern):
        _bad("branch_issue_pattern", "must hold {number}")

    return {
        "schema": SCHEMA,
        "organization": org,
        "project_number": c["project_number"],
        "iteration_field": c["iteration_field"],
        "time_zone": c["time_zone"],
        "repositories": repos,
        "people": people,
        "writer": c["writer"],
        "capability_tags": tags,
        "areas": areas,
        "features": features,
        "tasks": {"min_stories": tasks.get("min_stories", 0)},
        "light_profile": lp,
        "minimum_stories": c.get("minimum_stories"),
        "writes": writes,
        "release": release,
        "run_root": c.get("run_root", DEFAULT_RUN_ROOT),
        "branch_issue_pattern": pattern,
        "clickup_skill": c.get("clickup_skill", DEFAULT_CLICKUP_SKILL),
    }


# ---------------------------------------------------------------- derived views (pure)
def person(cfg: dict, person_id: str) -> dict:
    return next(p for p in cfg["people"] if p["id"] == person_id)


def approver(cfg: dict) -> dict:
    return next(p for p in cfg["people"] if p["role"] == "approver")


def task_id(feature_id: str, person_id: str) -> str:
    return f"{feature_id}-{person_id}"
