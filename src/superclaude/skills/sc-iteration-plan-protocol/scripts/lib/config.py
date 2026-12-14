"""Team file loader and validator (design section 6). Pure: standard library only, no network, no GitHub.

Every refusal is a ConfigError that carries the error code and the key path of the offending value:
E-ITER-CONFIG-MISSING (a file or a pointer target does not exist) or E-ITER-CONFIG-INVALID (any other rule).
There are no built-in team values: a missing file is an error, never a default team.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import zoneinfo
from pathlib import Path

SCHEMA = "iteration-plan/1"
POINTER_SCHEMA = "iteration-plan-pointer/1"
MAX_BYTES = 64 * 1024
DEFAULT_CONFIG_PATH = "~/.config/superclaude/iteration-plan.json"
DEFAULT_RUN_ROOT = "~/.local/state/superclaude/iteration-plan/runs"
# The two skill defaults live here and nowhere else (design section 6: "defaults held in one constant").
DEFAULT_CLICKUP_SKILL = "iteration-clickup"
DEFAULT_PUBLISH_SKILL = "pr-submit"
DEFAULT_PUBLISH_MONITOR = 3

_DATA = Path(__file__).resolve().parents[2] / "data" / "vocabulary.json"
with open(_DATA, encoding="utf-8") as _fh:
    VOCAB = json.load(_fh)

WRITE_KINDS = VOCAB["write_kinds"]
LINK_KINDS = VOCAB["write_kinds_default_off"]
BRANCH_ROLES = VOCAB["branch_roles"]
STATUS_WORDS = ["backlog", "research", "spec", "plan", "debug", "ready"]
CARD_SIZES = VOCAB["card_sizes"]

RE_LOGIN = re.compile(r"^[A-Za-z0-9](?:[A-Za-z0-9-]{0,38})$")
RE_REPO_KEY = re.compile(r"^[A-Z][A-Z0-9]{1,7}$")
RE_REPO = re.compile(r"^[A-Za-z0-9][A-Za-z0-9-]{0,38}/[A-Za-z0-9._-]{1,100}$")
RE_PERSON_ID = re.compile(r"^[a-z][a-z0-9-]{0,23}$")
RE_FEATURE_ID = re.compile(r"^[a-z][a-z0-9-]{0,47}$")
RE_SKILL = re.compile(r"^[a-z][a-z0-9-]{0,63}$")
RE_DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
RE_TOKEN = re.compile(
    r"(gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|xox[abprs]-[A-Za-z0-9-]{10,}|sk-[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16})"
)
RE_PLACEHOLDER = re.compile(
    r"(<[^<>\s][^<>]*>|CHANGE[-_ ]?ME|REPLACE[-_ ]?ME|\bTODO\b)", re.IGNORECASE
)

TOP_KEYS = {
    "schema",
    "organization",
    "project_number",
    "iteration_field",
    "time_zone",
    "repositories",
    "people",
    "writer",
    "capability_tags",
    "areas",
    "features",
    "tasks",
    "light_profile",
    "minimum_stories",
    "handoff",
    "writes",
    "release",
    "run_root",
    "branch_issue_pattern",
    "clickup_skill",
    "publish_skill",
    "publish_monitor",
}
REQUIRED_TOP = [
    "schema",
    "organization",
    "project_number",
    "iteration_field",
    "time_zone",
    "repositories",
    "people",
    "writer",
    "capability_tags",
    "areas",
    "handoff",
]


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


# ---------------------------------------------------------------- loading
def _read_json(path: str, label: str) -> dict:
    p = Path(path)
    if not p.exists():
        raise ConfigError("E-ITER-CONFIG-MISSING", label, f"file not found: {path}")
    if not p.is_file():
        _bad(label, f"not a regular file: {path}")
    if p.stat().st_size > MAX_BYTES:
        _bad(label, f"larger than {MAX_BYTES} bytes")
    try:
        obj = json.loads(p.read_text(encoding="utf-8"))
    except (ValueError, UnicodeDecodeError) as exc:
        _bad(label, f"not valid JSON: {exc.__class__.__name__}")
    if not isinstance(obj, dict):
        _bad(label, "the top level must be an object")
    return obj


def load(path: str | None = None) -> dict:
    """Load and validate the team file named by path (else the install default), following one pointer level.

    Returns {"config": <normalized config>, "path": <team file>, "pointer": <pointer file or None>, "sha256": <hex>}.
    """
    first = os.path.expanduser(path or DEFAULT_CONFIG_PATH)
    obj = _read_json(first, "config")
    pointer = None
    resolved = first
    if obj.get("schema") == POINTER_SCHEMA:
        if set(obj) != {"schema", "config_path"}:
            _bad("config", "a pointer file holds only schema and config_path")
        target = obj["config_path"]
        if not isinstance(target, str) or not (
            target.startswith("/") or target.startswith("~/")
        ):
            _bad("config_path", "must be an absolute path or begin with ~/")
        pointer = first
        resolved = os.path.expanduser(target)
        obj = _read_json(resolved, "config_path")
        if obj.get("schema") == POINTER_SCHEMA:
            _bad("config_path", "a pointer may not name another pointer")
        if obj.get("schema") != SCHEMA:
            _bad("config_path", "the target is not a team file")
    sha = hashlib.sha256(Path(resolved).read_bytes()).hexdigest()
    return {
        "config": validate(obj),
        "path": resolved,
        "pointer": pointer,
        "sha256": sha,
    }


# ---------------------------------------------------------------- validation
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
    if not isinstance(v, dict):
        _bad(path, "must be an object")
    for k in v:
        if k not in allowed:
            _bad(f"{path}.{k}" if path else k, "unknown key")
    for k in required:
        if k not in v:
            _bad(f"{path}.{k}" if path else k, "required key is missing")
    return v


def _str(v, path):
    if not isinstance(v, str) or not v.strip():
        _bad(path, "must be a non-empty string")
    return v


def _int(v, path, lo=None, hi=None):
    if isinstance(v, bool) or not isinstance(v, int):
        _bad(path, "must be an integer")
    if (lo is not None and v < lo) or (hi is not None and v > hi):
        _bad(
            path,
            f"must be an integer from {lo} to {hi}"
            if hi is not None
            else f"must be an integer of {lo} or more",
        )
    return v


def _bool(v, path):
    if not isinstance(v, bool):
        _bad(path, "must be true or false")
    return v


def _list(v, path, minimum=0):
    if not isinstance(v, list):
        _bad(path, "must be a list")
    if len(v) < minimum:
        _bad(path, f"must hold {minimum} or more entries")
    return v


def _pat(v, path, rx, what):
    _str(v, path)
    if not rx.match(v):
        _bad(path, f"is not {what}")
    return v


def validate(raw: dict) -> dict:
    """Validate a parsed team file and return it with every default filled. Refuses with the key path."""
    if not isinstance(raw, dict):
        _bad("config", "the top level must be an object")
    for path, s in _walk_strings(raw):
        if RE_TOKEN.search(s):
            _bad(path, "holds a token-shaped value (the value is not shown)")
    for path, s in _walk_strings(raw):
        if RE_PLACEHOLDER.search(s):
            _bad(path, "is a leftover placeholder; fill in your team's value")
    c = _obj(raw, "", TOP_KEYS, REQUIRED_TOP)
    if c["schema"] != SCHEMA:
        _bad("schema", f"must be exactly {SCHEMA}")
    org = _pat(c["organization"], "organization", RE_LOGIN, "a GitHub login")
    _int(c["project_number"], "project_number", 1)
    _str(c["iteration_field"], "iteration_field")
    tz = _str(c["time_zone"], "time_zone")
    try:
        zoneinfo.ZoneInfo(tz)
    except Exception:
        _bad("time_zone", "is not an IANA time zone")

    # repositories
    repos = _list(c["repositories"], "repositories", 1)
    keys, seen_repos, handoff_homes = set(), set(), 0
    out_repos = []
    for i, r in enumerate(repos):
        p = f"repositories[{i}]"
        _obj(
            r,
            p,
            {"key", "repo", "in_scope", "handoff_home", "branches", "watched"},
            ("key", "repo", "in_scope", "handoff_home"),
        )
        key = _pat(
            r["key"],
            f"{p}.key",
            RE_REPO_KEY,
            "an upper-case key of 2 to 8 letters or digits that starts with a letter",
        )
        if key in keys:
            _bad(f"{p}.key", "is not unique")
        keys.add(key)
        repo = _pat(r["repo"], f"{p}.repo", RE_REPO, "owner/name")
        if repo.split("/")[0].lower() != org.lower():
            _bad(f"{p}.repo", "the owner must equal organization")
        # GitHub names are case-insensitive, and the snapshot refuses two keys on one repository node
        if repo.lower() in seen_repos:
            _bad(f"{p}.repo", "is not unique")
        seen_repos.add(repo.lower())
        _bool(r["in_scope"], f"{p}.in_scope")
        _bool(r["handoff_home"], f"{p}.handoff_home")
        if r["handoff_home"]:
            handoff_homes += 1
            if not r["in_scope"]:
                _bad(f"{p}.handoff_home", "the handoff home must be in scope")
        if "branches" in r:
            b = _obj(r["branches"], f"{p}.branches", set(BRANCH_ROLES))
            for role, name in b.items():
                _str(name, f"{p}.branches.{role}")
        watched = _bool(r.get("watched", False), f"{p}.watched")
        out_repos.append({**r, "watched": watched})
    if handoff_homes != 1:
        _bad("repositories", "exactly one repository must have handoff_home true")
    any_watched = any(r["watched"] for r in out_repos)

    # capability tags
    tags = _list(c["capability_tags"], "capability_tags")
    tag_names = []
    for i, t in enumerate(tags):
        p = f"capability_tags[{i}]"
        _obj(t, p, {"tag", "meaning"}, ("tag", "meaning"))
        _str(t["tag"], f"{p}.tag")
        _str(t["meaning"], f"{p}.meaning")
        if t["tag"] in tag_names:
            _bad(f"{p}.tag", "is not unique")
        tag_names.append(t["tag"])

    # people
    people = _list(c["people"], "people", 1)
    ids, logins, approvers = set(), set(), []
    out_people = []
    for i, pr in enumerate(people):
        p = f"people[{i}]"
        _obj(
            pr,
            p,
            {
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
            },
            ("id", "name", "login", "role", "status", "access", "capabilities"),
        )
        pid = _pat(
            pr["id"], f"{p}.id", RE_PERSON_ID, "a lower-case id of up to 24 characters"
        )
        if pid in ids:
            _bad(f"{p}.id", "is not unique")
        ids.add(pid)
        _str(pr["name"], f"{p}.name")
        login = _pat(pr["login"], f"{p}.login", RE_LOGIN, "a GitHub login")
        if login.lower() in logins:
            _bad(f"{p}.login", "is not unique")
        logins.add(login.lower())
        if pr["role"] not in ("approver", "member"):
            _bad(f"{p}.role", "must be approver or member")
        if pr["status"] not in VOCAB["person_status"]:
            _bad(f"{p}.status", "must be active, leaving or left")
        if pr["status"] in ("leaving", "left"):
            if "since" not in pr:
                _bad(
                    f"{p}.since",
                    "a date is required for a person who is leaving or left",
                )
            if not RE_DATE.match(str(pr["since"])):
                _bad(f"{p}.since", "must be a date as YYYY-MM-DD")
        load = pr.get("load", "normal")
        if load not in VOCAB["person_profile"]:
            _bad(f"{p}.load", "must be normal or light")
        share = _int(pr.get("share", 1), f"{p}.share", 1, 10)
        acc = _obj(pr["access"], f"{p}.access", keys)
        for k in keys:
            if k not in acc:
                _bad(f"{p}.access.{k}", "the access map must name every repository key")
            if acc[k] not in ("write", "read", "none"):
                _bad(f"{p}.access.{k}", "must be write, read or none")
        caps = _list(pr["capabilities"], f"{p}.capabilities")
        for j, cap in enumerate(caps):
            if cap not in tag_names:
                _bad(f"{p}.capabilities[{j}]", "is not in capability_tags")
        launch = pr.get("launch", "watcher")
        if launch not in VOCAB["launch_routes"]:
            _bad(f"{p}.launch", "must be watcher or manual")
        if pr["role"] == "approver":
            approvers.append(pr)
        out_people.append({**pr, "load": load, "share": share, "launch": launch})
    if len(approvers) != 1:
        _bad("people", "exactly one person must have role approver")
    if approvers[0]["status"] != "active":
        _bad("people", "the approver must be active")
    active = {p["id"] for p in out_people if p["status"] == "active"}
    by_id = {p["id"]: p for p in out_people}

    writer = _str(c["writer"], "writer")
    if writer not in by_id:
        _bad("writer", "must be a person id")
    if by_id[writer]["role"] != "approver":
        _bad("writer", "the writer must be the approver")
    held = {
        cap for p in out_people if p["status"] == "active" for cap in p["capabilities"]
    }
    for i, t in enumerate(tags):
        if t["tag"] not in held:
            _bad(f"capability_tags[{i}].tag", "no active person holds this capability")

    # areas
    areas = _list(c["areas"], "areas")
    area_ids = set()
    for i, a in enumerate(areas):
        p = f"areas[{i}]"
        _obj(
            a,
            p,
            {"id", "owner", "meaning", "title_words"},
            ("id", "owner", "meaning", "title_words"),
        )
        _str(a["id"], f"{p}.id")
        if a["id"] in area_ids:
            _bad(f"{p}.id", "is not unique")
        area_ids.add(a["id"])
        if a["owner"] not in active:
            _bad(f"{p}.owner", "must name an active person")
        _str(a["meaning"], f"{p}.meaning")
        for j, w in enumerate(_list(a["title_words"], f"{p}.title_words")):
            _str(w, f"{p}.title_words[{j}]")

    # features and tasks
    features = _list(c.get("features", []), "features")
    feature_ids, theme_owner = [], {}
    for i, f in enumerate(features):
        p = f"features[{i}]"
        _obj(
            f,
            p,
            {"id", "name", "meaning", "themes"},
            ("id", "name", "meaning", "themes"),
        )
        fid = _pat(f["id"], f"{p}.id", RE_FEATURE_ID, "a lower-case id")
        if fid == VOCAB["feature_other_id"]:
            _bad(f"{p}.id", "the id other is reserved for the fixed Other feature")
        if fid in feature_ids:
            _bad(f"{p}.id", "is not unique")
        feature_ids.append(fid)
        _str(f["name"], f"{p}.name")
        _str(f["meaning"], f"{p}.meaning")
        for j, th in enumerate(_list(f["themes"], f"{p}.themes")):
            _str(th, f"{p}.themes[{j}]")
            if th in theme_owner and theme_owner[th] != fid:
                _bad(
                    f"{p}.themes[{j}]",
                    f"the theme is already listed in feature {theme_owner[th]}",
                )
            theme_owner[th] = fid
    tasks = _obj(c.get("tasks", {}), "tasks", {"min_stories"})
    min_stories = _int(tasks.get("min_stories", 0), "tasks.min_stories", 0)
    seen = {}
    for fid in feature_ids + [VOCAB["feature_other_id"]]:
        for pid in by_id:
            joined = f"{fid}-{pid}"
            if joined in seen and seen[joined] != (fid, pid):
                _bad(
                    "features",
                    f"task id {joined} would be made by two different (feature, person) pairs: {seen[joined]} and {(fid, pid)}",
                )
            seen[joined] = (fid, pid)

    # light profile
    lp = None
    if any(p["load"] == "light" for p in out_people):
        if "light_profile" not in c:
            _bad("light_profile", "required when anyone has load light")
    if "light_profile" in c:
        lp = _obj(
            c["light_profile"],
            "light_profile",
            {"sizes", "max_share_percent", "max_stories", "exclude"},
            ("sizes", "max_share_percent", "max_stories", "exclude"),
        )
        for j, s in enumerate(_list(lp["sizes"], "light_profile.sizes", 1)):
            if s not in CARD_SIZES:
                _bad(f"light_profile.sizes[{j}]", "must be XS, S, M, L or XL")
        _int(lp["max_share_percent"], "light_profile.max_share_percent", 1, 100)
        _int(lp["max_stories"], "light_profile.max_stories", 1)
        for j, s in enumerate(_list(lp["exclude"], "light_profile.exclude")):
            _str(s, f"light_profile.exclude[{j}]")
    minimum = c.get("minimum_stories")
    if minimum is not None:
        _int(minimum, "minimum_stories", 0)

    # handoff
    h = _obj(
        c["handoff"],
        "handoff",
        {"folder", "pr_role", "read_role"},
        ("folder", "pr_role", "read_role"),
    )
    if "{iteration}" not in _str(h["folder"], "handoff.folder"):
        _bad("handoff.folder", "must hold {iteration}")
    for k in ("pr_role", "read_role"):
        if h[k] not in BRANCH_ROLES:
            _bad(f"handoff.{k}", "must be daily, staging or release")

    # writes: one boolean per kind; the two link kinds default to false and stay false until increment I-3
    wr_in = _obj(c.get("writes", {}), "writes", set(WRITE_KINDS))
    writes = {}
    for k in WRITE_KINDS:
        v = _bool(wr_in.get(k, k not in LINK_KINDS), f"writes.{k}")
        if k in LINK_KINDS and v:
            _bad(
                f"writes.{k}", "link writes cannot be switched on before increment I-3"
            )
        writes[k] = v

    # release
    release = None
    if any_watched and "release" not in c:
        _bad("release", "required when any repository has watched true")
    if "release" in c:
        rel = _obj(
            c["release"],
            "release",
            {
                "trigger_label",
                "status_field",
                "status_word",
                "pipeline_field",
                "approved_field",
                "approved_option",
            },
            (
                "trigger_label",
                "status_field",
                "pipeline_field",
                "approved_field",
                "approved_option",
            ),
        )
        for k in (
            "trigger_label",
            "status_field",
            "pipeline_field",
            "approved_field",
            "approved_option",
        ):
            _str(rel[k], f"release.{k}")
        word = rel.get("status_word", "ready")
        if word not in STATUS_WORDS:
            _bad(
                "release.status_word",
                "must be backlog, research, spec, plan, debug or ready",
            )
        release = {**rel, "status_word": word}

    run_root = _str(c.get("run_root", DEFAULT_RUN_ROOT), "run_root")
    pattern = c.get("branch_issue_pattern")
    if pattern is not None and (
        "{number}" not in _str(pattern, "branch_issue_pattern")
    ):
        _bad("branch_issue_pattern", "must hold {number}")
    skills = {}
    for k, default in (
        ("clickup_skill", DEFAULT_CLICKUP_SKILL),
        ("publish_skill", DEFAULT_PUBLISH_SKILL),
    ):
        v = c.get(k, default)
        if v != "none":
            _pat(
                v,
                k,
                RE_SKILL,
                "none or a skill name of lower-case letters, digits and hyphens",
            )
        skills[k] = v
    monitor = _int(
        c.get("publish_monitor", DEFAULT_PUBLISH_MONITOR), "publish_monitor", 0, 3
    )

    return {
        "schema": SCHEMA,
        "organization": org,
        "project_number": c["project_number"],
        "iteration_field": c["iteration_field"],
        "time_zone": tz,
        "repositories": out_repos,
        "people": out_people,
        "writer": writer,
        "capability_tags": tags,
        "areas": areas,
        "features": features,
        "tasks": {"min_stories": min_stories},
        "light_profile": lp,
        "minimum_stories": minimum,
        "handoff": h,
        "writes": writes,
        "release": release,
        "run_root": run_root,
        "branch_issue_pattern": pattern,
        "clickup_skill": skills["clickup_skill"],
        "publish_skill": skills["publish_skill"],
        "publish_monitor": monitor,
    }


# ---------------------------------------------------------------- derived views (pure)
def person(cfg: dict, person_id: str) -> dict:
    return next(p for p in cfg["people"] if p["id"] == person_id)


def approver(cfg: dict) -> dict:
    return next(p for p in cfg["people"] if p["role"] == "approver")


def task_id(feature_id: str, person_id: str) -> str:
    return f"{feature_id}-{person_id}"
