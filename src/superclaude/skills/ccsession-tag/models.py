#!/usr/bin/env python3
"""Curated model data for ccsession: profiles, tiers, and the shim's picker rules.

The data changes whenever models are added or retired, far more often than
the code, so it lives in ccsession-models.json instead of in the scripts.
Every ccsession launch asks GitHub whether a newer copy exists (a
conditional request that returns "not modified" when nothing changed) and
caches it, so existing installs get new models and profiles without a
reinstall. The file is data only: it is validated and never executed.

Active copy = the newest valid one of the downloaded cache and the copy
shipped with this skill; if neither is usable, a minimal built-in default.

Tier mode (Coder workspaces): the model names and context windows of each tier
live in the workspace env file (`export T2Model01=...`, `T2_WINDOW=...`), read
on every launch so a changed file applies without a new shell. This file names
only which env variables make up each tier. Tier mode is on when a tier window
variable (`T<N>_WINDOW`) exists; the Mac has none and keeps the profiles.
CCSESSION_TIER_RULES in the same file (or the older CCSESSION_ACCESS) sets,
per Coder username or role, the start tier and the tiers that user is offered
(see user_access).

Commands (used by the ccsession script):
  refresh [--wait SECONDS]  fetch a newer copy if one exists; prints one line
                            when the active data changed; never fails
  resolve PROFILE           print a profile's settings as KEY=value lines
  profiles                  print name, aliases, label, needs-shim per profile
  status                    print where the active data came from
  tier-mode                 exit 0 when tier mode is on, 1 when off
  tier-resolve TIER         print a tier's launch settings as KEY=value lines
  model-resolve MODEL       print launch settings for one named model
  compact-settings [MODEL WINDOW]
                            print Claude Code settings JSON with a per-tier and
                            per-model auto-compact window (tier mode); MODEL is
                            the launched model when no tier has it
  tiers                     print name, label, models per tier (for --help)
  shim-port BASE            print the shim port for this session's settings
  shim-upstream-check URL BASE
                            exit 1 with a reason when URL is a ccsession shim
                            address (loopback, on a port a shim with base port
                            BASE can take); exit 0 for any other gateway
  code-digest SHIM          print the fingerprint of the shim code (SHIM + this file)
"""

import hashlib
import json
import os
import re
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

SUPPORTED_SCHEMA = 2
DEFAULT_URL = (
    "https://raw.githubusercontent.com/IronbellyOrg/IronClaude/master/"
    "src/superclaude/skills/ccsession-tag/ccsession-models.json"
)
BUNDLED = Path(__file__).resolve().parent / "ccsession-models.json"
_MAX_BYTES = 256 * 1024
_ID = re.compile(r"^[A-Za-z0-9._/:\-\[\]]{1,128}$")
_NAME = re.compile(r"^[A-Za-z0-9._-]{1,32}$")
_LABEL = re.compile(r"^[^\x00-\x1f`$\\]{0,80}$")
# A tier is a number with an optional letter: tier0, tier1a, tier1b, tier12.
_TIER = re.compile(r"^tier([0-9]{1,2}[a-z]?)$")
_SLOT = re.compile(r"^T([0-9]{1,2}[a-z]?)Model[0-9]{2}$")
# Only these names are taken from the workspace env file; nothing is executed.
_ENV_NAME = re.compile(
    r"^(T[0-9]{1,2}[a-z]?Model[0-9]{2}(_WINDOW)?|T[0-9]{1,2}[a-z]?_WINDOW"
    r"|CCSESSION_DEFAULT_TIER|CCSESSION_ACCESS|CCSESSION_TIER_RULES|CCSESSION_MODEL_ORDER)$"
)
_ENV_LINE = re.compile(r"^\s*export\s+([A-Za-z_][A-Za-z0-9_]*)=(.*?)\s*$")
# One access entry: <who>=<start tier>[:<tier>,...][+models]. <who> is a Coder
# username, role:<coder role> for everyone holding that role, or * for everyone
# else; +models also lists each model of those tiers in the picker. The tier
# names themselves are checked once the owner's entry is found.
_ACCESS_ENTRY = re.compile(
    r"^(\*|(role:)?[A-Za-z0-9._-]{1,64})=[A-Za-z0-9]*(:[A-Za-z0-9,]*)?(\+models)?$"
)
ROLE_PREFIX = "role:"
MODELS_FLAG = "+models"
# Older ccsession reads only CCSESSION_ACCESS and refuses a line naming any
# other CCSESSION_..ACCESS, so the newer rules (roles, *, +models) live in
# CCSESSION_TIER_RULES, which older copies ignore. When that line exists it
# replaces CCSESSION_ACCESS.
RULES = "CCSESSION_TIER_RULES"
# Set by read_defaults_file whenever a line names CCSESSION_TIER_RULES, even one
# it could not read, so a broken rules line still counts as present (its `*`
# entry would have limited a terminal that does not know its owner).
RULES_SEEN = "CCSESSION_TIER_RULES seen"
# The one guarded form of the CCSESSION_ACCESS line, read like a plain export;
# and the key read_defaults_file uses to report an unreadable setting.
ACCESS_PROBLEM = "CCSESSION_ACCESS problem"
_ACCESS_START = re.compile(r"(?<![A-Za-z0-9_])CCSESSION_")
_ACCESS_END = re.compile(r"ACCESS(?![A-Za-z0-9_])")
_ACCESS_GUARD = re.compile(
    r'^\s*\[\s+-z\s+"\$\{CCSESSION_ACCESS:-\}"\s+\]\s+&&\s+(export\s+CCSESSION_ACCESS=.*)$'
)
# CCSESSION_TIER_RULES gets the same one-line rule: a line naming it anywhere,
# built from pieces as bash allows, counts.
_RULES_NAME = re.compile(r"(?<![A-Za-z0-9_])CCSESSION_.*TIER_RULES(?![A-Za-z0-9_])")
_RULES_GUARD = re.compile(
    r'^\s*\[\s+-z\s+"\$\{CCSESSION_TIER_RULES:-\}"\s+\]\s+&&\s+(export\s+CCSESSION_TIER_RULES=.*)$'
)
DEFAULTS_FILE = "/etc/aidev02/aienv.d/defaults.sh"
DEFAULT_WINDOW = 200000  # what Claude Code assumes for a model it does not know
ONE_MILLION = 1000000
_MINIMAL = {
    "schema": SUPPORTED_SCHEMA,
    "version": "0",
    "profiles": {
        "claude": {
            "aliases": [],
            "model": "claude-opus-5-6[1m]",
            "context": 1000000,
            "compact_window": 1000000,
            "requires_shim": False,
            "label": "Opus 5.6 and 1M context",
        }
    },
    "tiers": {},
    "picker": {
        "show": ["claude-opus-5-6"],
        "one_million_context": [],
        "display_overrides": {},
    },
}


def cache_dir() -> Path:
    base = os.environ.get("XDG_CACHE_HOME") or str(Path.home() / ".cache")
    return Path(base) / "ccsession"


def _ids(value, limit=500):
    return (
        isinstance(value, list)
        and len(value) <= limit
        and all(isinstance(v, str) and _ID.match(v) for v in value)
    )


def validate(data) -> str:
    """Return an empty string for valid data, else the first problem found."""
    if not isinstance(data, dict):
        return "not a JSON object"
    if data.get("schema") != SUPPORTED_SCHEMA:
        return f"unsupported schema {data.get('schema')!r}"
    if not isinstance(data.get("version"), str) or not _NAME.match(data["version"]):
        return "missing or invalid version"
    profiles = data.get("profiles")
    if not isinstance(profiles, dict) or not profiles or len(profiles) > 100:
        return "profiles must be a non-empty object"
    seen = set()
    for name, p in profiles.items():
        if not _NAME.match(name) or not isinstance(p, dict):
            return f"invalid profile {name!r}"
        names = [name] + list(p.get("aliases", []))
        if not _ids(p.get("aliases", []), 10) or seen & set(names):
            return f"profile {name!r} has invalid or duplicate aliases"
        seen.update(names)
        if not isinstance(p.get("model"), str) or not _ID.match(p["model"]):
            return f"profile {name!r} has an invalid model"
        for key in ("context", "compact_window"):
            v = p.get(key)
            if (
                not isinstance(v, int)
                or isinstance(v, bool)
                or not 1000 <= v <= 2000000
            ):
                return f"profile {name!r} has an invalid {key}"
        if not isinstance(p.get("requires_shim"), bool):
            return f"profile {name!r} needs requires_shim true or false"
        if not isinstance(p.get("label", ""), str) or not _LABEL.match(
            p.get("label", "")
        ):
            return f"profile {name!r} has an invalid label"
    tiers = data.get("tiers")
    if not isinstance(tiers, dict) or len(tiers) > 20:
        return "tiers must be an object"
    for name, t in tiers.items():
        if not _TIER.match(name) or not isinstance(t, dict):
            return f"invalid tier {name!r}"
        slots = t.get("models_env")
        if (
            not isinstance(slots, list)
            or not 1 <= len(slots) <= 10
            or not all(isinstance(v, str) and _SLOT.match(v) for v in slots)
        ):
            return f"tier {name!r} needs models_env: 1-10 names like T2Model01"
        if not isinstance(t.get("label", ""), str) or not _LABEL.match(
            t.get("label", "")
        ):
            return f"tier {name!r} has an invalid label"
        if "order_env" in t:
            order, number = t["order_env"], _TIER.match(name)[1]
            if (
                not isinstance(order, list)
                or not len(slots) < len(order) <= 10
                or not all(
                    isinstance(v, str) and (m := _SLOT.match(v)) and m[1] == number
                    for v in order
                )
                or len(set(order)) != len(order)
                or [v for v in order if v in slots] != slots
            ):
                return (
                    f"tier {name!r} has an invalid order_env: models_env in order "
                    "plus at least one optional slot of the tier, 10 at most"
                )
    picker = data.get("picker")
    if not isinstance(picker, dict):
        return "picker must be an object"
    for key in ("remove", "pinned", "tail"):
        if key in picker:
            return f"picker.{key} was replaced by picker.show"
    for key in ("show", "one_million_context"):
        if not _ids(picker.get(key)):
            return f"picker.{key} must be a list of model ids"
    labels = picker.get("display_overrides")
    if not isinstance(labels, dict) or not all(
        _ID.match(k) and isinstance(v, str) and _LABEL.match(v)
        for k, v in labels.items()
    ):
        return "picker.display_overrides must map model ids to labels"
    return ""


def _read(path: Path):
    try:
        if path.stat().st_size > _MAX_BYTES:
            return None
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return data if not validate(data) else None


def _version_key(version: str) -> list:
    # Numeric runs compare as numbers, so "2026-10-02.10" beats "2026-10-02.9".
    # re.split with a group alternates text/digits, so positions never mix types.
    return [int(t) if t.isdigit() else t for t in re.split(r"(\d+)", version)]


def load():
    """Return (data, source) for the active copy."""
    candidates = []
    cached = _read(cache_dir() / "models.json")
    if cached:
        candidates.append((cached, "downloaded"))
    bundled = _read(BUNDLED)
    if bundled:
        candidates.append((bundled, "bundled"))
    if not candidates:
        return _MINIMAL, "built-in minimum"
    return max(candidates, key=lambda c: _version_key(c[0]["version"]))


def _summary(data) -> set:
    names = set(data["profiles"])
    return {f"profile {n}" for n in names} | {f"{m}" for m in data["picker"]["show"]}


def _change_line(old, new) -> str:
    added = sorted(_summary(new) - _summary(old))
    removed = sorted(_summary(old) - _summary(new))
    parts = [f"+{a}" for a in added] + [f"-{r}" for r in removed]
    detail = ": " + ", ".join(parts) if parts else ""
    return f"[ccsession] model list updated to {new['version']}{detail}"


def _fetch(url: str, result: dict) -> None:
    directory = cache_dir()
    etag_file = directory / "models.etag"
    headers = {"User-Agent": "ccsession"}
    try:
        if (directory / "models.json").is_file() and etag_file.is_file():
            headers["If-None-Match"] = etag_file.read_text().strip()
    except OSError:
        pass
    try:
        with urllib.request.urlopen(
            urllib.request.Request(url, headers=headers), timeout=10
        ) as response:
            body = response.read(_MAX_BYTES + 1)
            etag = response.headers.get("ETag", "")
        if len(body) > _MAX_BYTES:
            result["status"] = "too large"
            return
        data = json.loads(body)
        problem = validate(data)
        if problem:
            result["status"] = f"rejected: {problem}"
            return
        cached = _read(directory / "models.json")
        if cached and _version_key(data["version"]) < _version_key(cached["version"]):
            # A server rollback must not discard the newer copy we already have.
            result["status"] = "older than cached"
            return
        directory.mkdir(parents=True, exist_ok=True)
        for name, content in (("models.json", body), ("models.etag", etag.encode())):
            fd, tmp = tempfile.mkstemp(dir=directory, prefix=f".{name}.")
            with os.fdopen(fd, "wb") as handle:
                handle.write(content)
            os.replace(tmp, directory / name)
        result["status"] = "downloaded"
    except urllib.error.HTTPError as exc:
        result["status"] = "not modified" if exc.code == 304 else f"HTTP {exc.code}"
    except (OSError, ValueError) as exc:
        result["status"] = f"failed: {exc.__class__.__name__}"


def refresh(wait: float) -> str:
    """Fetch a newer copy within `wait` seconds; return the status text."""
    url = os.environ.get("CCSESSION_MODELS_URL", DEFAULT_URL)
    before, _ = load()
    result = {"status": "timed out"}
    worker = threading.Thread(target=_fetch, args=(url, result), daemon=True)
    worker.start()
    worker.join(wait)
    try:
        (cache_dir() / "models.checked").parent.mkdir(parents=True, exist_ok=True)
        (cache_dir() / "models.checked").write_text(
            f"{time.strftime('%Y-%m-%dT%H:%M:%S%z')} {result['status']}\n"
        )
    except OSError:
        pass
    after, _ = load()
    if after["version"] != before["version"]:
        print(_change_line(before, after))
    return result["status"]


# --- tier mode ---------------------------------------------------------------


def defaults_path() -> Path:
    # Absolute, so two launches with the same relative path from different
    # directories never share a shim (abspath, not resolve: symlinks kept).
    value = os.environ.get("AIDEV_AI_DEFAULTS_PATH")
    return (
        Path(os.path.abspath(os.path.expanduser(value)))
        if value
        else Path(DEFAULTS_FILE)
    )


def gateway_alias(model: str) -> str:
    """The picker id the shim shows for a gateway model (claude-gw-...)."""
    return "claude-gw-" + re.sub(r"[^A-Za-z0-9.]+", "-", model).strip("-").lower()


def is_native_model(model: str) -> bool:
    """Claude models keep their own id in the picker (no claude-gw- alias)."""
    return model.startswith(("claude", "anthropic"))


def canonical_claude_name(model: str) -> str:
    """The modelSettings key Claude Code uses for a Claude model id, or "".

    anthropic/claude-opus-5-5, us.anthropic.claude-opus-5-5-v1:0,
    claude-opus-5-5@20260101 and claude-sonnet-4-5-20250929 all reduce to
    the plain name (claude-opus-5-5, claude-sonnet-4-5).
    """
    at = model.find("claude-")
    if at < 0:
        return ""
    name = re.sub(r"\[1m\]$", "", model[at:])
    name = re.sub(r"(@\d{8}|-\d{8})?(-v\d+(:\d+)?)?$", "", name)
    return name


def assign_aliases(model_ids) -> dict:
    """The picker id the shim shows for each gateway model, in the given order.

    Models whose names sanitize alike get -2, -3, ... in that order. The shim
    and compact_settings both call this with the tier models first, so the
    window map always names the same ids the picker shows.
    """
    alias_of, used = {}, set()
    for model in model_ids:
        if model in alias_of or is_native_model(model):
            continue
        alias = base = gateway_alias(model)
        k = 2
        while alias in used:
            alias, k = f"{base}-{k}", k + 1
        used.add(alias)
        alias_of[model] = alias
    return alias_of


def read_defaults_file(path: Path) -> dict:
    """Parse tier settings from the workspace env file. Never sources it.

    Takes only `export NAME=value` lines whose NAME is a tier setting; quotes
    around the value and a trailing ` # comment` are dropped, as in bash.
    Returns {} when the file cannot be read. Lines end at newlines only, as in
    bash; a byte that is not UTF-8 never discards the file.

    CCSESSION_ACCESS limits users, so a line about it that is misread could
    open every tier. Its name may therefore appear on one line only, comments
    included: `export CCSESSION_ACCESS=...`, or the allowlist's
    `[ -z "${CCSESSION_ACCESS:-}" ] && export CCSESSION_ACCESS=...`. Anything
    else (a second line, `+=`, `eval`, a mention in another value or in any
    comment) is recorded as a problem, and user_access stops every launch that
    has an owner name. Comments count because telling a real one apart from a
    quoted `#` or a string spanning lines needs a full shell parser. Bash also
    builds the name from pieces (`CCSESSION_""ACCESS`, `CCSESSION_ACCES\\S`,
    `CCSESSION_${UNSET}ACCESS`), so a line counts when, with quotes and `\\`
    removed, `CCSESSION_` is followed anywhere later by `ACCESS` ending a word;
    NUL bytes are dropped first, as bash drops them. ccsession does not run the
    shell, so a name assembled in other ways (split inside `CCSESSION_` or
    `ACCESS`, or from pieces on different lines) is not caught; the central
    file is reviewed, and the limit is advisory anyway.
    """
    try:
        text = path.read_bytes().decode("utf-8", errors="replace")
    except OSError:
        return {}
    out, access_lines, rules_lines = {}, [], []
    for line in text.replace("\0", "").split("\n"):
        bare = re.sub(r"[\"'\\]", "", line)
        if _names_access(bare):
            access_lines.append(line.strip())
            continue
        if _RULES_NAME.search(bare):
            rules_lines.append(line.strip())
            continue
        m = _ENV_LINE.match(line)
        if m and _ENV_NAME.match(m.group(1)):
            out[m.group(1)] = _env_value(m.group(2))
    for name, lines, guard_re in (
        ("CCSESSION_ACCESS", access_lines, _ACCESS_GUARD),
        (RULES, rules_lines, _RULES_GUARD),
    ):
        if not lines:
            continue
        if name == RULES:
            out[RULES_SEEN] = "1"
        guard = guard_re.match(lines[0])
        m = _ENV_LINE.match(guard.group(1) if guard else lines[0])
        if len(lines) == 1 and m and m.group(1) == name:
            out[name] = _env_value(m.group(2))
        else:
            out[ACCESS_PROBLEM] = (
                f"{name} must be set by one line, "
                f'export {name}="...", and named nowhere else, '
                f"comments included (found: {lines})"
            )
    return out


def _names_access(line: str) -> bool:
    """`CCSESSION_` starting a word, then `ACCESS` ending a word later on."""
    start = _ACCESS_START.search(line)
    return bool(start and _ACCESS_END.search(line, start.end()))


def _env_value(value: str) -> str:
    """An export's value as bash reads it: quotes and a trailing comment dropped.

    A `#` starts a comment only after whitespace, as in bash: in `"a"#b` the
    `#b` is part of the value, so that value is kept as written (quotes and
    all) and CCSESSION_ACCESS refuses it rather than silently dropping `#b`.
    """
    quoted = re.match(r"""^(["'])(.*?)\1(?:\s+#.*)?\s*$""", value)
    return quoted.group(2) if quoted else re.sub(r"\s+#.*$", "", value)


def tier_env(env=None) -> dict:
    """Tier settings: the workspace env file when present, else the environment.

    The file is read fresh on every call, so a file pushed into a running
    workspace applies to the next launch (and the next shim request) without a
    new shell. Orca does not pass these variables to its terminals, so the
    file is also how Orca sessions see them.
    """
    path = defaults_path()
    if path.is_file():
        return read_defaults_file(path)
    env = os.environ if env is None else env
    return {k: v for k, v in env.items() if _ENV_NAME.match(k)}


def tier_mode(env=None, tenv=None) -> bool:
    """Tier mode is on when a tier window variable exists (T<N>_WINDOW).

    Not keyed on T0Model01: the Coder env set that long before tier windows
    existed, and keying on it would switch tier mode on with no windows.
    """
    env = os.environ if env is None else env
    if env.get("CCSESSION_TIERS", "1") == "0":
        return False
    tenv = tier_env(env) if tenv is None else tenv
    return any(re.match(r"^T[0-9]{1,2}[a-z]?_WINDOW$", k) for k in tenv)


def _window(tenv, name):
    raw = tenv.get(name, "")
    if not raw.isdigit() or not 1000 <= int(raw) <= 2000000:
        raise ValueError(f"{name} is missing or not a number of tokens (got {raw!r})")
    return int(raw)


def tier_slots(t: dict, tenv: dict) -> tuple:
    """(slots to read in failover order, warnings).

    models_env slots are required. A slot only in order_env is optional: it is
    read when its model and window are both valid, so data that names a new slot
    never stops a launch in a workspace that has not set it.
    """
    required = t["models_env"]
    slots, warnings = [], []
    for slot in t.get("order_env", required):
        if slot not in required:
            model, window = tenv.get(slot, ""), tenv.get(f"{slot}_WINDOW", "")
            if not model and not window:
                continue
            try:
                if not _ID.match(model):
                    raise ValueError(f"{slot} is missing or not a model name")
                _window(tenv, f"{slot}_WINDOW")
            except ValueError as exc:
                warnings.append(f"{exc}; optional slot skipped")
                continue
        slots.append(slot)
    return slots, warnings


def tier_number(name: str) -> str:
    name = name.strip().lower()
    m = _TIER.match(name) or re.match(r"^([0-9]{1,2}[a-z]?)$", name)
    if not m:
        raise ValueError(
            f"unknown tier {name!r} (use tier0, tier1a, ... or 0, 1a, ...)"
        )
    return m.group(1)


def owner_name(env=None) -> str:
    """The Coder username of the workspace owner ("" outside Coder).

    The Coder agent sets CODER_WORKSPACE_OWNER_NAME for every process it
    starts; Orca terminals get it from the template's Orca launcher.
    """
    env = os.environ if env is None else env
    return env.get("CODER_WORKSPACE_OWNER_NAME", "").strip()


def owner_roles(env=None) -> list:
    """The workspace owner's Coder roles, lowercase ([] outside Coder).

    The Coder template sets CODER_WORKSPACE_OWNER_ROLES to the comma-separated
    role names it reads from the owner (for example `auditor,user-admin`).
    Coder also sends the built-in `member` and `organization-member` roles, so
    a plain member's list holds those; outside Coder it is empty.
    """
    env = os.environ if env is None else env
    raw = env.get("CODER_WORKSPACE_OWNER_ROLES", "")
    return [r.strip().lower() for r in raw.split(",") if r.strip()]


def user_access(defined, tenv, env=None) -> dict:
    """Which tiers the workspace owner may use, and the tier they start on.

    The rules are space-separated entries `<who>=<start tier>[:<tier>,...][+models]`
    in CCSESSION_TIER_RULES, or in CCSESSION_ACCESS when that line is absent
    (older form; older ccsession reads only username entries there and stops
    on any other). <who> is a Coder username, `role:<coder role>`
    for everyone holding that role (roles come from CODER_WORKSPACE_OWNER_ROLES),
    or `*` for everyone else, including a terminal that does not know its owner.
    For example
    `role:owner=tier1a+models *=tier2:tier2,tier3,tier4`. No tier list means
    every tier; `+models` also lists each model of those tiers in the picker.
    The owner's username entry wins, then the first role entry matching one of
    their roles, then `*`. With no match the owner starts on
    CCSESSION_DEFAULT_TIER with every tier. Anything that may have been meant
    to limit this owner raises ValueError, so the launch stops rather than
    opening every tier: a broken or repeated entry that applies to them, or any
    piece of the value that is not a `who=...` entry (a stray space splits an
    entry, and the leftover could be anyone's).
    """
    defined = list(defined)
    user = owner_name(env)
    roles = owner_roles(env)
    has_rules = RULES in tenv or RULES_SEEN in tenv
    setting = RULES if has_rules else "CCSESSION_ACCESS"
    out = {
        "user": user,
        "listed": False,
        "via": "",
        "start": "",
        "models": False,
        "allowed": defined,
        "defined": defined,
        "setting": setting,
    }
    # A broken rules line stops even an ownerless terminal: its * entry was
    # meant to limit exactly that terminal.
    if tenv.get(ACCESS_PROBLEM) and (user or has_rules):
        raise ValueError(tenv[ACCESS_PROBLEM])
    if not user and setting != RULES:
        return out
    mine, by_role, anyone = [], [], []
    for entry in tenv.get(setting, "").split():
        if not _ACCESS_ENTRY.match(entry):
            raise ValueError(
                f"{setting}: {entry!r} is not <username>=<start tier>[:<tier>,...],"
                f" role:<coder role>=... or *=..."
            )
        name = entry.partition("=")[0].lower()
        if name == "*":
            anyone.append(entry)
        elif name.startswith(ROLE_PREFIX):
            if user and name[len(ROLE_PREFIX) :] in roles:
                by_role.append(entry)
        elif user and name == user.lower():
            mine.append(entry)
    if len(mine) > 1:
        raise ValueError(f"{setting} has {len(mine)} entries for {user}")
    if len(anyone) > 1:
        raise ValueError(f"{setting} has {len(anyone)} entries for *")
    # A username entry is the most specific; then the first matching role entry,
    # so the order of role entries in the file decides between roles; then *.
    for entry in (mine or by_role or anyone)[:1]:
        rule = entry.partition("=")[2]
        models = rule.endswith(MODELS_FLAG)
        if models:
            rule = rule[: -len(MODELS_FLAG)]
        start, colon, listed = rule.partition(":")
        try:
            if colon and not listed:
                raise ValueError("empty tier list after ':'")
            start = f"tier{tier_number(start)}"
            allowed = (
                [f"tier{tier_number(t)}" for t in listed.split(",")]
                if listed
                else defined
            )
        except ValueError as exc:
            raise ValueError(f"{setting} entry {entry!r}: {exc}") from None
        for t in (start, *allowed):
            if t not in defined:
                raise ValueError(
                    f"{setting} entry {entry!r}: {t} is not a defined tier "
                    f"(defined: {', '.join(defined) or 'none'})"
                )
        if start not in allowed:
            raise ValueError(
                f"{setting} entry {entry!r}: start tier {start} is not in its tier list"
            )
        name = entry.partition("=")[0]
        out.update(
            listed=True,
            via="" if name.lower() == (user or "").lower() else name,
            start=start,
            models=models,
            allowed=[t for t in defined if t in allowed],
        )
        return out
    return out


def tier_access(data=None, tenv=None, env=None) -> tuple:
    """(every defined tier, the owner's access) with the same data and settings."""
    tenv = tier_env() if tenv is None else tenv
    every = _all_tiers(data, tenv)
    return every, user_access(every, tenv, env)


def unavailable(name: str, access) -> str:
    """Why a tier cannot be used: not defined, or not on the owner's list."""
    if access and name in access["defined"] and name not in access["allowed"]:
        return (
            f"{name} is not available to {access['user']} "
            f"(available: {', '.join(access['allowed'])})"
        )
    return f"{name} is not defined"


def resolve_tiers(data=None, tenv=None, env=None) -> dict:
    """The tiers the workspace owner may use (see user_access), in tier order.

    Raises ValueError naming the first missing or invalid variable, or a
    broken CCSESSION_ACCESS entry for this owner.
    """
    every, access = tier_access(data, tenv, env)
    return {k: v for k, v in every.items() if k in access["allowed"]}


def _all_tiers(data=None, tenv=None) -> dict:
    """Return {tier name: {label, window, models: [(slot, model, window)]}}.

    Raises ValueError naming the first missing or invalid variable.
    """
    data = load()[0] if data is None else data
    tenv = tier_env() if tenv is None else tenv
    out = {}
    for name, t in data["tiers"].items():
        n = tier_number(name)
        models = []
        for slot in tier_slots(t, tenv)[0]:
            model = tenv.get(slot, "")
            if not model:
                raise ValueError(f"{slot} is not set (needed by {name})")
            if not _ID.match(model):
                raise ValueError(f"{slot} has an invalid model name {model!r}")
            models.append((slot, model, _window(tenv, f"{slot}_WINDOW")))
        out[name] = {
            "label": t.get("label", f"Tier {n}"),
            "window": _window(tenv, f"T{n}_WINDOW"),
            "models": models,
        }
    return out


def compact_settings(data=None, tenv=None, extra=None) -> dict:
    """Claude Code settings with an auto-compact window per tier and per model.

    Claude Code looks up modelSettings.<model>.autoCompactWindow for the
    CURRENT model, so a /model switch to another tier takes that tier's
    window without a restart (a CLAUDE_CODE_AUTO_COMPACT_WINDOW env value
    would pin one window for the whole session). Keys: the tier ids, and each
    tier model by its own id and by the claude-gw- id the picker shows. Also
    every stand-in name, over every defined tier: an agent may name any.
    `extra` (model id, window) adds a model launched by name that no tier has.
    """
    per_model = {}
    if extra:
        model, window = extra
        per_model[re.sub(r"\[1m\]$", "", model)] = window
    data = load()[0] if data is None else data
    every, access = tier_access(data, tenv)
    tiers = {k: v for k, v in every.items() if k in access["allowed"]}
    for name, tier in tiers.items():
        per_model[f"claude-gw-{name}"] = tier["window"]
        for _, model, window in tier["models"]:
            per_model.setdefault(model, window)
    # The same picker ids the shim shows (it names tier models first).
    alias_of = assign_aliases(m for t in tiers.values() for _, m, _ in t["models"])
    for model, alias in alias_of.items():
        per_model[alias] = per_model[model]
    # Claude Code files a Claude model under its canonical name and matches
    # provider-qualified, dated and versioned ids to that one entry, so each
    # spelling also sets the canonical key; spellings that share it take the
    # smaller window.
    for model, window in list(per_model.items()):
        short = canonical_claude_name(model)
        if short and short != model:
            per_model[short] = min(window, per_model.get(short, window))
    # Stand-in names take the window of the model an agent's request tries first.
    held = [entry for tier in every.values() for entry in tier["models"]]
    names = [f"claude-gw-{slot.lower()}" for slot, _, _ in held]
    names += [f"claude-gw-current-{model_family(model)}" for _, model, _ in held]
    for name in dict.fromkeys(names):
        # A model id with no letters has no family name.
        if SLOT_NAME.fullmatch(name) or FAMILY_NAME.fullmatch(name):
            per_model[name] = stand_in_tier(name, data, every, access)[1]["window"]
    return {
        "modelSettings": {
            key: {"autoCompactWindow": max(100000, min(window, 1000000))}
            for key, window in per_model.items()
        }
    }


def model_window(model: str, data=None, tenv=None) -> tuple:
    """(window, where it came from) for a model chosen by name."""
    data = load()[0] if data is None else data
    tenv = tier_env() if tenv is None else tenv
    # Accept the "[1m]" form users copy from the picker or the Mac profiles.
    model = model[: -len("[1m]")] if model.endswith("[1m]") else model
    # Only the two exact forms: a name that merely starts like one may be a
    # real server model, and the proxy refuses a mistyped one.
    if FAMILY_NAME.fullmatch(model) or SLOT_NAME.fullmatch(model):
        raise ValueError(f"{model} is a stand-in name, for agent files only")
    tier = re.fullmatch(r"claude-gw-(tier[0-9]{1,2}[a-z]?)", model)
    if tier:
        name = tier.group(1)
        if name not in data["tiers"]:
            raise ValueError(f"{name} is not defined")
        return _window(
            tenv, f"T{tier_number(name)}_WINDOW"
        ), f"T{tier_number(name)}_WINDOW"
    # Only slots a tier uses, in tier order: the first one naming the model
    # gives its window, as in compact_settings. The workspace file can keep
    # slots no tier reads (old Tier 1 for older ccsession); they must not win.
    for tier in data["tiers"].values():
        for key in tier_slots(tier, tenv)[0]:
            value = tenv.get(key, "")
            # The real name, or the claude-gw- id the show-all picker shows.
            if value and model in (value, gateway_alias(value)):
                return _window(tenv, f"{key}_WINDOW"), key
    if model in data["picker"]["one_million_context"]:
        return ONE_MILLION, "not in any tier; 1M list"
    return DEFAULT_WINDOW, "not in any tier"


# --- stand-in names for agent files (issue 1716) -----------------------------
# Two names that stand for whatever the tier slots hold today: the newest model
# of a family (claude-gw-current-claude-haiku) or a slot (claude-gw-t3model02).

FAMILY_NAME = re.compile(r"claude-gw-current-([a-z]+(?:-[a-z]+)*)")
SLOT_NAME = re.compile(r"claude-gw-(t[0-9]{1,2}[a-z]?model[0-9]{2})")
# A name that starts like one of the two: mistyped, unless the server has it.
STAND_IN_LIKE = re.compile(r"claude-gw-(?:t[0-9]|current-)")
# -2025-01-25, -20250929, @20260101 or -0905, as a whole part of a model name.
_DATE = re.compile(r"(?:-[0-9]{4}-[0-9]{2}-[0-9]{2}|[-@][0-9]{8}|-[0-9]{4})(?![^-@])")


def model_family(model: str) -> str:
    """The model name without its version: claude-haiku-5-5 is claude-haiku."""
    bare = re.sub(r"\[1m\]$", "", model)
    slug = gateway_alias(canonical_claude_name(bare) or bare)[len("claude-gw-") :]
    parts = (re.sub(r"[0-9.]", "", part) for part in slug.split("-"))
    return "-".join(part for part in parts if part)


def model_version(model: str) -> tuple:
    """(numbers in the name, date or 0); compare two to find the newer model.

    Dates are left out of the numbers and only break a tie. Dates of different
    shapes, or without a year (-0905), are not reliably ordered against each
    other.
    """
    bare = re.sub(r"\[1m\]$", "", model)
    date = _DATE.search(bare)
    name = _DATE.sub("", canonical_claude_name(bare) or bare)
    numbers = tuple(int(n) for n in re.findall(r"[0-9]+", name))
    return numbers, int(re.sub(r"[^0-9]", "", date.group(0))) if date else 0


def best_slot(tiers: dict, model: str):
    """(rank, tier name, tier, entry) where model ranks best, else None.

    The rank is the position in the tier's list, then the tier number and
    suffix. A model named exactly is routed by it too (the proxy's
    named_fallback).
    """
    candidates = []
    for name, tier in tiers.items():
        number = re.fullmatch(r"tier(\d+)([a-z]?)", name)
        for position, entry in enumerate(tier["models"]):
            if entry[1] == model:
                rank = (position, int(number[1]), number[2])
                candidates.append((rank, name, tier, entry))
    return min(candidates, key=lambda item: item[0]) if candidates else None


def _family_tier(family: str, tiers: dict, access) -> tuple:
    """(tier name, tier) listing the family's models in `tiers`, newest first."""
    allowed = access["allowed"] if access else tiers
    owner = {name: tier for name, tier in tiers.items() if name in allowed}
    held = dict.fromkeys(
        entry[1]
        for tier in tiers.values()
        for entry in tier["models"]
        if model_family(entry[1]) == family
    )
    picks = []
    for model in held:
        mine = best_slot(owner, model)
        picks.append((mine is None, mine or best_slot(tiers, model)))
    if not picks:
        # The family is request text: cut it, as the name itself is cut.
        raise ValueError(f"no slot holds a {family[:128]} model")
    # Two sorts, both stable: on an equal version the owner's own tiers come
    # first, then the better rank.
    picks.sort(key=lambda pick: (pick[0], pick[1][0]))
    picks.sort(key=lambda pick: model_version(pick[1][3][1]), reverse=True)
    _, name, tier, first = picks[0][1]
    return name, {
        **tier,
        "label": f"{family} family",
        "window": first[2],
        "models": [pick[1][3] for pick in picks],
    }


def glm_last(entries) -> list:
    """(slot, model, window) entries with every GLM model moved to the end, else as given.

    GLM is the last resort of an ordinary request (issue 1717).
    """
    return sorted(entries, key=lambda entry: "glm" in model_family(entry[1]))


def stand_in_tier(name: str, data: dict, tiers: dict, access) -> tuple:
    """(tier name, tier to walk, slot passed over or None) for a stand-in name.

    `name` carries no "[1m]". `tiers` are those the request may use and
    `access` the owner's (curation() in the proxy), all from one reading of the
    settings. A family name walks that family's models only, newest first. A
    slot name walks its tier with the named slot first. A slot holding GLM is
    passed over: GLM answers only when no other model of the tier can (issue
    1717's rule), unless its family is named. Raises ValueError with the text
    the proxy refuses with. Reads nothing and changes nothing it was given.
    """
    family = FAMILY_NAME.fullmatch(name)
    if family:
        return (*_family_tier(family[1], tiers, access), None)
    slot = SLOT_NAME.fullmatch(name)
    if not slot:
        raise ValueError(
            "not a stand-in name; use claude-gw-current-<family> or "
            "claude-gw-t<tier>model<NN>"
        )
    for tier_name, listed in data["tiers"].items():
        for key in listed.get("order_env", listed["models_env"]):
            if key.lower() != slot[1]:
                continue
            tier = tiers.get(tier_name)
            if not tier:
                raise ValueError(unavailable(tier_name, access))
            named = next((entry for entry in tier["models"] if entry[0] == key), None)
            if not named:
                raise ValueError(
                    f"{key} is not set or not usable (optional slot of {tier_name}); "
                    "`ccsession --models-status` says which"
                )
            models = {}
            for entry in (named, *tier["models"]):
                models.setdefault(entry[1], entry)
            order = glm_last(models.values())
            passed = (key, named[1]) if order[0] != named else None
            return tier_name, {**tier, "window": order[0][2], "models": order}, passed
    spelled = slot[1].replace("t", "T", 1).replace("model", "Model")
    raise ValueError(f"{spelled} is not a slot of any tier")


def _settings_key(env=None, tenv=None) -> list:
    """What makes one session's shim different from another's.

    Sessions that read the same workspace env file share one shim (it re-reads
    the file per request). Show-all, a different file, or tier settings taken
    from the environment (no file) each need their own shim.
    """
    env = os.environ if env is None else env
    key = []
    if env.get("CCSESSION_SHOW_ALL_MODELS") == "1":
        key.append("show-all")
    # Settings the shim fixes at start: a session that sets them differently
    # needs its own shim.
    for name in (
        "CCSESSION_TIERS",
        "CCSESSION_COOLDOWN_SECONDS",
        "CCSESSION_FIRST_BYTE_TIMEOUT",
        "CCSESSION_FAILS_BEFORE_SWITCH",
        "CCSESSION_PARK_SECONDS",
        "CCSESSION_PARK_MAX_SECONDS",
        "CODER_WORKSPACE_OWNER_NAME",  # which tiers the shim offers
        "CODER_WORKSPACE_OWNER_ROLES",
    ):
        if env.get(name):
            key.append(f"{name}={env[name]}")
    path = defaults_path()
    if path.is_file():
        if str(path) != DEFAULTS_FILE:
            key.append(f"file={path}")
    else:
        tenv = tier_env(env) if tenv is None else tenv
        key.extend(f"{k}={v}" for k, v in sorted(tenv.items()))
    return key


def settings_digest(env=None, tenv=None) -> str:
    """Short fingerprint of the shim settings; reported in shim health."""
    return hashlib.sha256("\n".join(_settings_key(env, tenv)).encode()).hexdigest()[:16]


def code_digest(shim_path: str) -> str:
    """Fingerprint of the shim code: the shim script plus this file.

    A running shim reports the value it started with; a launch reuses a shim
    only when the code on disk is the same (an upgrade starts a new shim).
    """
    h = hashlib.sha256()
    for path in (shim_path, os.path.abspath(__file__)):
        try:
            with open(path, "rb") as fh:
                h.update(fh.read())
        except OSError:
            h.update(b"-")
    return h.hexdigest()[:16]


def shim_port(base: int, env=None, tenv=None) -> int:
    """Port of the shim for this session's settings (base port when shared).

    A collision between two different settings is caught by the health check
    (settings_digest); the launch then moves to another port and never stops
    the shim that other sessions may be using.
    """
    key = _settings_key(env, tenv)
    if not key:
        return base
    digest = hashlib.sha256("\n".join(key).encode()).digest()
    return base + 1 + int.from_bytes(digest[:2], "big") % 97


# setup_shim tries the settings port and then up to five more ports, each 101
# above the last (ccsession setup_shim).
SHIM_PORT_ATTEMPTS = 6
SHIM_PORT_STEP = 101
LOOPBACK_HOSTS = ("localhost", "::1")


def shim_upstream_problem(url: str, base: int) -> str:
    """Why URL cannot be a shim's upstream, or "" when it can.

    A shim whose upstream is another shim fails as soon as that shim stops,
    and nothing on the network can tell a stopped shim from a stopped gateway
    (both refuse the connection). So the check needs no network: a loopback
    address on a port that a ccsession shim with this base port can take is a
    shim address. Any other gateway, a local one on 127.0.0.1:4000 included,
    is allowed.
    """
    parts = urllib.parse.urlsplit(url.strip())
    host = (parts.hostname or "").lower()
    try:
        port = parts.port
    except ValueError:
        return ""
    if port is None or not (host in LOOPBACK_HOSTS or host.startswith("127.")):
        return ""
    for attempt in range(SHIM_PORT_ATTEMPTS):
        offset = port - base - SHIM_PORT_STEP * attempt
        if 0 <= offset <= 97:
            return f"{url} is a ccsession shim address (port {port}), not the gateway"
    return ""


def resolve(name: str) -> int:
    data, _ = load()
    for profile_name, p in data["profiles"].items():
        if name == profile_name or name in p.get("aliases", []):
            print(f"PROFILE_MODEL={p['model']}")
            print(f"PROFILE_CONTEXT={p['context']}")
            print(f"PROFILE_COMPACT_WINDOW={p['compact_window']}")
            print(f"PROFILE_REQUIRES_SHIM={int(p['requires_shim'])}")
            return 0
    return 3


def _note_owner_unknown(access) -> None:
    """Say so when per-user access is set but cannot fully apply (no owner
    name), for example in an Orca terminal on an image that does not pass it
    on. Only a `*` entry of CCSESSION_TIER_RULES applies then."""
    tenv = tier_env()
    setting = access.get("setting", "CCSESSION_ACCESS")
    if not access["user"] and (
        tenv.get(setting, "").strip() or tenv.get(ACCESS_PROBLEM)
    ):
        applied = "only its * entry applied" if access["listed"] else "not applied"
        print(
            "[ccsession] NOTE: workspace owner unknown (no CODER_WORKSPACE_OWNER_NAME); "
            f"{setting} {applied}",
            file=sys.stderr,
        )


def _my_models(every, access) -> tuple:
    """(model names, picker id -> model) of the tiers this owner may use. The
    picker ids are what the shim shows: it names their tiers' models first, in
    tier order, so alike names get the same -2, -3."""
    mine = [
        m
        for name, tier in every.items()
        if name in access["allowed"]
        for _, m, _ in tier["models"]
    ]
    picker = {alias: m for m, alias in assign_aliases(mine).items()}
    return mine, picker


def in_my_tiers(model: str) -> bool:
    """True when model (a name, a picker id, or either with [1m]) belongs to a
    tier this owner may use. Never raises: bad input or settings are False."""
    if not _ID.match(model):
        return False
    bare = model[: -len("[1m]")] if model.endswith("[1m]") else model
    try:
        every, access = tier_access()
        mine, picker = _my_models(every, access)
    except ValueError:
        return False
    return bare in set(mine) | set(picker)


def main(argv) -> int:
    command = argv[1] if len(argv) > 1 else ""
    if command == "refresh":
        wait = float(argv[3]) if len(argv) > 3 and argv[2] == "--wait" else 2.0
        status = refresh(wait)
        if os.environ.get("CCSESSION_MODELS_VERBOSE"):
            print(f"[ccsession] model data check: {status}")
        return 0
    if command == "resolve" and len(argv) > 2:
        return resolve(argv[2])
    if command == "tier-mode":
        return 0 if tier_mode() else 1
    if command == "tier-resolve" and len(argv) > 2:
        try:
            name = f"tier{tier_number(argv[2])}"
            every, access = tier_access()
        except ValueError as exc:
            print(f"ccsession: {exc}", file=sys.stderr)
            return 3
        tier = every.get(name) if name in access["allowed"] else None
        if not tier:
            print(f"ccsession: {unavailable(name, access)}", file=sys.stderr)
            return 3
        _note_owner_unknown(access)
        print(f"PROFILE_MODEL=claude-gw-{name}[1m]")
        print(f"PROFILE_CONTEXT={tier['window']}")
        print(f"PROFILE_COMPACT_WINDOW={tier['window']}")
        print("PROFILE_REQUIRES_SHIM=1")
        print(
            f"PROFILE_LABEL={tier['label']}: "
            + ", ".join(m for _, m, _ in tier["models"])
        )
        return 0
    if command == "compact-settings":
        extra = (argv[2], int(argv[3])) if len(argv) > 3 and argv[3].isdigit() else None
        try:
            print(json.dumps(compact_settings(extra=extra), separators=(",", ":")))
        except ValueError as exc:
            print(f"ccsession: {exc}", file=sys.stderr)
            return 3
        return 0
    if command == "model-resolve" and len(argv) > 2:
        model = argv[2]
        if not _ID.match(model):
            print(f"ccsession: invalid model name {model!r}", file=sys.stderr)
            return 3
        bare = model[: -len("[1m]")] if model.endswith("[1m]") else model
        try:
            every, access = tier_access()
            mine, picker = _my_models(every, access)
            tier = re.fullmatch(r"claude-gw-(tier[0-9]{1,2}[a-z]?)", bare)
            if tier and tier.group(1) not in access["allowed"]:
                raise ValueError(unavailable(tier.group(1), access))
            # A -2 picker id takes its own model's window, not the default.
            window, where = model_window(picker.get(bare, model))
        except ValueError as exc:
            print(f"ccsession: {exc}", file=sys.stderr)
            return 3
        # An owner limited to some tiers may name only those tiers' models.
        if not tier and access["allowed"] != access["defined"]:
            if bare not in set(mine) | set(picker):
                print(
                    f"ccsession: {bare} is not in a tier available to {access['user']} "
                    f"(available: {', '.join(access['allowed'])})",
                    file=sys.stderr,
                )
                return 3
        _note_owner_unknown(access)
        if where.startswith("not in any tier"):
            print(
                f"[ccsession] WARNING: {model} is {where}; using a {window} token window",
                file=sys.stderr,
            )
        # Claude-named models are known to Claude Code, which reads a long
        # window only from the "[1m]" suffix (the profiles do the same).
        native = model.startswith(("claude", "anthropic"))
        suffix = (
            "[1m]"
            if native and window > DEFAULT_WINDOW and not model.endswith("]")
            else ""
        )
        print(f"PROFILE_MODEL={model}{suffix}")
        print(f"PROFILE_CONTEXT={window}")
        print(f"PROFILE_COMPACT_WINDOW={window}")
        print("PROFILE_REQUIRES_SHIM=1")
        print(f"PROFILE_LABEL={model} ({where})")
        return 0
    if command == "in-my-tiers" and len(argv) > 2:
        # Exit 0 only for a model in a tier this owner may use; silent either way.
        return 0 if in_my_tiers(argv[2]) else 1
    if command == "tiers":
        try:
            every, access = tier_access()
        except ValueError as exc:
            print(f"ccsession: {exc}", file=sys.stderr)
            return 3
        tiers = {k: v for k, v in every.items() if k in access["allowed"]}
        default = access["start"] or tier_env().get("CCSESSION_DEFAULT_TIER", "")
        for name, t in tiers.items():
            mark = "1" if name == default else "0"
            models = ", ".join(m for _, m, _ in t["models"])
            print("\x1f".join((name, t["label"], str(t["window"]), models, mark)))
        return 0
    if command == "default-tier":
        try:
            _, access = tier_access()
        except ValueError as exc:
            print(f"ccsession: {exc}", file=sys.stderr)
            return 3
        if access["listed"]:
            print(access["start"])
            return 0
        value = tier_env().get("CCSESSION_DEFAULT_TIER", "")
        if not value:
            print(
                "[ccsession] WARNING: CCSESSION_DEFAULT_TIER is not set in the workspace env; using tier2",
                file=sys.stderr,
            )
            value = "tier2"
        else:
            try:
                tier_number(value)
            except ValueError:
                print(
                    f"ccsession: CCSESSION_DEFAULT_TIER={value!r} is not a tier (use tier0, tier1, ...)",
                    file=sys.stderr,
                )
                return 3
            try:
                defined = resolve_tiers()
            except ValueError as exc:
                print(f"ccsession: {exc}", file=sys.stderr)
                return 3
            if value not in defined:
                names = ", ".join(defined) or "none"
                print(
                    f"ccsession: CCSESSION_DEFAULT_TIER={value!r} is not a defined tier (defined: {names})",
                    file=sys.stderr,
                )
                return 3
        print(value)
        return 0
    if command == "settings-digest":
        print(settings_digest())
        return 0
    if command == "code-digest" and len(argv) > 2:
        print(code_digest(argv[2]))
        return 0
    if command == "shim-upstream-check" and len(argv) > 3:
        problem = shim_upstream_problem(argv[2], int(argv[3]))
        if problem:
            print(problem)
            return 1
        return 0
    if command == "shim-port" and len(argv) > 2:
        print(shim_port(int(argv[2])))
        return 0
    if command == "profiles":
        data, _ = load()
        for name, p in data["profiles"].items():
            aliases = ",".join(p.get("aliases", []))
            # \x1f (unit separator) cannot appear in a valid label, and unlike
            # a tab, bash `read` keeps empty fields between two of them.
            fields = (name, aliases, p.get("label", ""), str(int(p["requires_shim"])))
            print("\x1f".join(fields))
        return 0
    if command == "status":
        data, source = load()
        checked = cache_dir() / "models.checked"
        last = checked.read_text().strip() if checked.is_file() else "never"
        print(f"Model data version: {data['version']} ({source})")
        print(
            f"Source URL:         {os.environ.get('CCSESSION_MODELS_URL', DEFAULT_URL)}"
        )
        print(f"Cache:              {cache_dir() / 'models.json'}")
        print(f"Last check:         {last}")
        print(f"Profiles:           {', '.join(data['profiles'])}")
        path = defaults_path()
        if tier_mode():
            source = str(path) if path.is_file() else "environment"
            access = None
            try:
                every, access = tier_access(data)
                names = ", ".join(every)
            except ValueError as exc:
                names = f"invalid ({exc})"
            print(f"Tier mode:          on (settings from {source}); tiers: {names}")
            if access and access["listed"]:
                print(
                    f"Access:             {access['user'] or 'owner unknown'} starts on "
                    f"{access['start']}; tiers: {', '.join(access['allowed'])}"
                    f"{'; models listed' if access['models'] else ''} "
                    f"({access['setting']}{', ' + access['via'] if access['via'] else ''})"
                )
            elif access:
                who = access["user"] or "owner unknown (no CODER_WORKSPACE_OWNER_NAME)"
                print(
                    f"Access:             {who}: not listed; default tier, every tier"
                )
            tenv = tier_env()
            for name, t in data["tiers"].items():
                for slot in t.get("order_env", ()):
                    if slot in t["models_env"]:
                        continue
                    if not tenv.get(slot) and not tenv.get(f"{slot}_WINDOW"):
                        print(f"Optional slot:      {slot} not set ({name})")
                for warning in tier_slots(t, tenv)[1]:
                    print(f"Warning:            {warning}")
        else:
            print("Tier mode:          off (no T<N>_WINDOW in the workspace env)")
        return 0
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
