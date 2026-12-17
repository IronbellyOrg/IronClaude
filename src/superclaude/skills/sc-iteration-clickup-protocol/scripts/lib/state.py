"""The run folder, the two locks, the iteration key and the planning-run contract file (design sections 5, 6 and 12.3).

Standard library only. This module is the only owner of the run folder's ``state.json`` and ``record.md``, of both
locks, of ``iterations.jsonl`` and of the read side of ``rulings.tsv``; it also writes the one file the skill may write
in a planning run folder, ``clickup/return-contract.yaml``. It sends no ClickUp request and deletes nothing: a temporary
file is renamed over its target, and a lock is only ever released by the verb that took it (or moved by ``take_over``).

Every refusal is a ``StateError`` whose ``code`` is one of ``data/error-codes.json`` (the constructor refuses any other)
and whose ``exit_code`` is that code's exit value. Callers that hold ``<state_root>/writer.lock`` (``writer_lock``) for
their step are the ones that call ``iteration_key``: this module does not take the lock a second time.

Layout it assumes: ``<state_root>/<iteration key>/runs/<run id>/`` for a run folder.
"""

import hashlib
import json
import os
import re
import socket
from contextlib import contextmanager
from datetime import date, datetime, timezone
from pathlib import Path

SKILL_BASE = Path(__file__).resolve().parents[2]


def _load(name):
    with open(SKILL_BASE / "data" / name, encoding="utf-8") as fh:
        return json.load(fh)


_CODES = {c["code"]: c for c in _load("error-codes.json")["codes"]}
_VOCAB = _load("vocabulary.json")

VERSION = 1
MAP_SCHEMA = "iteration-clickup-map/1"
STEPS = ("S0", "S1", "S2", "S3", "S4", "S5", "S6", "S7", "S8", "S9")
# Steps a run is unfinished without, whatever its form: a plan-run start reaches S0 to S4 and then S9 (design 6).
# S5 to S8 count only once a verb has recorded them.
REQUIRED_STEPS = ("S0", "S1", "S2", "S3", "S4", "S9")
STEP_OF = {
    "intake": "S0",
    "import": "S0",
    "read": "S1",
    "derive": "S2",
    "texts": "S3",
    "preview": "S4",
    "finish": "S9",
}
INDEX_EVENTS = ("new", "iteration-key", "imported")
RULINGS_HEADER = (
    "at",
    "run",
    "kind",
    "key",
    "value",
    "quoted",
    "channel",
    "relayed_by",
    "by",
)

RUN_LOCKED = "E-CLK-RUN-LOCKED"
STATE_INVALID = "E-CLK-STATE-INVALID"
ITERATION_KEY = "E-CLK-ITERATION-KEY"
PREVIOUS_MISSING = "E-CLK-PREVIOUS-MISSING"
PLAN_SHAPE = "E-CLK-PLAN-SHAPE"
PLAN_NOT_READY = "E-CLK-PLAN-NOT-READY"
APPROVAL_REFUSED = "E-CLK-APPROVAL-REFUSED"
# Every code this module can raise (a test checks each against the data file).
CODES = (
    RUN_LOCKED,
    STATE_INVALID,
    ITERATION_KEY,
    PREVIOUS_MISSING,
    PLAN_SHAPE,
    PLAN_NOT_READY,
    APPROVAL_REFUSED,
)

RE_KEY = re.compile(r"[a-z0-9][a-z0-9-]*")
RE_RUN_ID = re.compile(r"icu-[a-z0-9][a-z0-9-]*-[0-9]{8}-[0-9]{4}(-[0-9]+)?")
RE_DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
RE_RULING = re.compile(r"iteration-key ([^\s]+) ([^\s]+)")
RE_ESCAPE = re.compile(r"\\(.?)", re.DOTALL)
ESCAPES = {"t": "\t", "n": "\n", "\\": "\\"}


class StateError(Exception):
    """A refusal: a closed code, a plain sentence, and (where it applies) the iteration it concerns."""

    def __init__(self, code, message, iteration=None, detail=None):
        if code not in _CODES:
            raise ValueError(f"unknown error code {code!r}")
        self.code = code
        self.message = message
        self.iteration = iteration
        self.detail = detail or {}
        self.exit_code = _CODES[code]["exit"]
        super().__init__(f"{code}: {message}")


# ---------------------------------------------------------------- clock, host, hashes
def _now():
    return datetime.now(timezone.utc)


def _host():
    return socket.gethostname()


def _utc(moment):
    if moment.tzinfo is None:
        raise ValueError("a time needs its time zone")
    return moment.astimezone(timezone.utc)


def _iso(moment):
    return _utc(moment).strftime("%Y-%m-%dT%H:%M:%SZ")


def slug(text):
    """Lower-case ASCII letters and digits; every other run becomes one hyphen; trimmed; cut at 48 and trimmed again."""
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:48].strip("-")


def sha256(path):
    """The SHA-256 (hex) of one file's bytes."""
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _hash_now(path):
    try:
        return sha256(path)
    except (
        OSError
    ):  # a missing file (or a folder) compares as different from any recorded hash
        return "absent"


# ---------------------------------------------------------------- small file helpers
def _atomic_write(path, text):
    """Write ``text`` to ``<path>.tmp`` and rename it over ``path``; the temporary file is never left."""
    tmp = path.with_name(path.name + ".tmp")
    try:
        with open(tmp, "wb") as fh:
            fh.write(text.encode("utf-8"))
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp, path)
    except BaseException:
        if tmp.exists():
            tmp.unlink()
        raise


def _append(path, text):
    """Append ``text`` and flush it to disk before returning."""
    fd = os.open(path, os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o600)
    with os.fdopen(fd, "ab") as fh:
        fh.write(text.encode("utf-8"))
        fh.flush()
        os.fsync(fh.fileno())


def _read_json(path, iteration=None):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        raise StateError(
            STATE_INVALID, f"cannot read {path}", iteration=iteration
        ) from None


def _dump(obj):
    return json.dumps(obj, indent=2, sort_keys=True, ensure_ascii=False) + "\n"


# ---------------------------------------------------------------- state root
def check_state_root(state_root):
    """The state root must be absolute, exist, be writable and sit in no git checkout; return its resolved path.

    A ``.git`` entry (a folder or a file) in the folder or in any folder above it means a checkout.
    """
    raw = Path(os.fspath(state_root))
    if not raw.is_absolute():
        raise StateError(STATE_INVALID, f"state root {raw} is not an absolute path")
    try:
        real = raw.resolve(strict=True)
    except OSError:
        raise StateError(STATE_INVALID, f"state root {raw} does not exist") from None
    if not real.is_dir():
        raise StateError(STATE_INVALID, f"state root {raw} is not a folder")
    if not os.access(real, os.W_OK | os.X_OK):
        raise StateError(STATE_INVALID, f"state root {raw} cannot be written")
    for folder in (real, *real.parents):
        if (folder / ".git").exists():
            raise StateError(
                STATE_INVALID, f"state root {raw} is inside the git checkout {folder}"
            )
    return real


# ---------------------------------------------------------------- locks
def _lock_text(owner):
    return json.dumps(owner, sort_keys=True) + "\n"


def _read_lock(path):
    """The lock's record; ``{}`` when it exists but cannot be read; None when there is no lock."""
    try:
        text = Path(path).read_text(encoding="utf-8")
    except FileNotFoundError:
        return None
    except OSError:
        return {}
    try:
        held = json.loads(text)
    except ValueError:
        return {}
    return held if isinstance(held, dict) else {}


def lock(path, owner):
    """Take the lock at ``path`` by an exclusive create and return the full owner record.

    ``owner`` holds ``run`` (or None), ``verb`` and, for a run lock, ``form``; ``host`` and ``started`` are filled in.
    A lock that exists is ``E-CLK-RUN-LOCKED`` whatever its age.
    """
    path = Path(path)
    full = dict(owner)
    full.setdefault("run", None)
    full["host"] = _host()
    full["started"] = _iso(_now())
    try:
        fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    except FileExistsError:
        held = _read_lock(path) or {}
        raise StateError(
            RUN_LOCKED,
            f"{path} is held by verb {held.get('verb')} of run {held.get('run')} "
            f"on {held.get('host')} since {held.get('started')}",
            detail={"held": held},
        ) from None
    except OSError:
        raise StateError(STATE_INVALID, f"cannot make the lock {path}") from None
    with os.fdopen(fd, "w", encoding="utf-8") as fh:
        fh.write(_lock_text(full))
    return full


def release(path, owner):
    """Remove the lock at ``path`` only when it carries this owner's ``host`` and ``started``; say whether it did."""
    held = _read_lock(path)
    if not held or any(held.get(k) != owner.get(k) for k in ("host", "started")):
        return False
    Path(path).unlink()
    return True


@contextmanager
def writer_lock(state_root, run_id, verb):
    """Hold ``<state_root>/writer.lock`` for one step and release it afterwards, also after a failure."""
    path = Path(state_root) / "writer.lock"
    owner = lock(path, {"run": run_id, "verb": verb})
    try:
        yield owner
    finally:
        release(path, owner)


def take_over(run_dir, quoted, session=None):
    """Move ``run.lock`` and this run's ``writer.lock`` to a fresh owner and record the person's quoted words.

    A ``writer.lock`` held by another run (or with no run id) is left where it is. ``session`` is the taker's session
    word (see ``iterclick._session``); it goes into ``run.lock`` so the verbs that follow are known as the taker's.
    Returns the new owner, which the caller releases (the verb that resumes keeps ``run.lock`` and lets
    ``writer.lock`` go at once).
    """
    run_dir = Path(os.path.abspath(run_dir))
    if not str(quoted).strip():
        raise ValueError("a take-over needs the person's quoted words")
    state = _read_state(run_dir)
    state_root = run_dir.parents[2]
    owner = {
        "run": state["run"],
        "verb": "take-over",
        "host": _host(),
        "started": _iso(_now()),
        **({"session": session} if session else {}),
    }
    moved = []
    for path in (run_dir / "run.lock", state_root / "writer.lock"):
        held = _read_lock(path)
        if held is None:
            continue
        if path.name == "writer.lock" and held.get("run") != state["run"]:
            continue
        body = dict(owner, form="resume") if path.name == "run.lock" else owner
        _atomic_write(path, _lock_text(body))
        moved.append(path.name)
    _append_record(
        run_dir,
        f"{_iso(_now())} take-over moved={','.join(moved) or 'none'} "
        f"quoted={json.dumps(str(quoted), ensure_ascii=False)}",
    )
    return dict(owner, form="resume")


# ---------------------------------------------------------------- the run folder
def make_run_id(state_root, iteration_key, now=None):
    """``icu-<iteration key>-<yyyymmdd-hhmm>`` (UTC), with ``-2``, ``-3`` for the lowest free number."""
    base = f"icu-{iteration_key}-{_utc(now or _now()):%Y%m%d-%H%M}"
    runs = Path(state_root) / iteration_key / "runs"
    number = 1
    while True:
        run_id = base if number == 1 else f"{base}-{number}"
        if not (runs / run_id).exists():
            return run_id
        number += 1


def new_run(state_root, iteration_key, run_id, form=None, plan_hash=None):
    """Make the run folder with its ``record.md`` stub and its first ``state.json``; an existing folder is refused."""
    if not RE_KEY.fullmatch(iteration_key):
        raise ValueError(f"bad iteration key {iteration_key!r}")
    if not RE_RUN_ID.fullmatch(run_id) or not run_id.startswith(
        f"icu-{iteration_key}-"
    ):
        raise ValueError(f"bad run id {run_id!r}")
    if not Path(state_root).is_dir():
        raise StateError(STATE_INVALID, f"state root {state_root} is not a folder")
    run_dir = Path(state_root) / iteration_key / "runs" / run_id
    try:
        run_dir.mkdir(parents=True, mode=0o700)
    except FileExistsError:
        raise StateError(
            RUN_LOCKED,
            f"the run folder {run_id} already exists",
            iteration=iteration_key,
        ) from None
    except OSError:
        raise StateError(
            STATE_INVALID, f"cannot make {run_dir}", iteration=iteration_key
        ) from None
    for sub in ("inputs", "live", "prompts", "status"):
        (run_dir / sub).mkdir(mode=0o700)
    _atomic_write(
        run_dir / "record.md", f"Status: incomplete\n# Record of run {run_id}\n"
    )
    _write_state(
        run_dir,
        {
            "v": VERSION,
            "run": run_id,
            "iteration_key": iteration_key,
            "form": form,
            "plan_hash": plan_hash,
            "gen": 1,
            "steps": {},
            "codes": {"push": None, "rollover": None, "handmade": None},
            "stop": None,
        },
    )
    return run_dir


def _read_state(run_dir):
    state = _read_json(Path(run_dir) / "state.json")
    if not isinstance(state, dict) or not isinstance(state.get("steps"), dict):
        raise StateError(STATE_INVALID, f"{run_dir}/state.json has no steps")
    return state


def read_state(run_dir):
    """The run's ``state.json`` as a dict; ``E-CLK-STATE-INVALID`` when it cannot be read."""
    return _read_state(run_dir)


def held_lock(path):
    """The record of the lock at ``path``; ``{}`` when it exists but cannot be read; None when there is no lock."""
    return _read_lock(path)


def _write_state(run_dir, state):
    _atomic_write(Path(run_dir) / "state.json", _dump(state))


def _append_record(run_dir, line):
    path = Path(run_dir) / "record.md"
    if not path.exists():
        _atomic_write(path, "Status: incomplete\n")
    _append(path, line.rstrip("\n") + "\n")


def _hashes(run_dir, paths):
    """``{path: sha256}`` for each path; a path under the run folder is kept relative to it."""
    base = os.path.abspath(run_dir)
    out = {}
    for raw in paths:
        full = os.path.abspath(raw if os.path.isabs(raw) else os.path.join(base, raw))
        inside = full.startswith(base + os.sep)
        out[os.path.relpath(full, base).replace(os.sep, "/") if inside else full] = (
            _hash_now(full)
        )
    return out


def record(
    run_dir, verb, inputs, outputs, status, step=None, ended=None, note=None, stop=None
):
    """Append one line to ``record.md`` and record the verb's input and output hashes and its step end in ``state.json``.

    ``inputs`` and ``outputs`` are paths (relative to the run folder, or absolute); the files are hashed now. The step is
    the verb's (``STEP_OF``) unless ``step`` is given; a step has ended when ``status`` is ``ok`` unless ``ended`` is
    given. The hashes of several verbs of one step are merged. ``record(run_dir, "resume", [], [], "refresh")`` marks
    S1 and every later recorded step unfinished and raises the preview generation (design 6, ``--refresh``).

    ``note`` is one more word group for the record line (``code=E-CLK-AUTH``). ``stop`` is the ``state.json`` ``stop``
    entry (``code``, ``step``, ``retry_after``) of a verb that stopped; an ``ok`` verb clears it.
    """
    run_dir = Path(run_dir)
    state = _read_state(run_dir)
    at = _iso(_now())
    if step is None:
        step = STEP_OF.get(verb)
    if step is not None and step not in STEPS:
        raise ValueError(f"unknown step {step!r}")
    if verb == "resume" and status == "refresh":
        for name in STEPS[1:]:
            if name in state["steps"]:
                state["steps"][name]["ended"] = False
        state["gen"] = state.get("gen", 1) + 1
        step = None
    elif step is not None:
        entry = state["steps"].setdefault(
            step, {"ended": False, "at": None, "inputs": {}, "outputs": {}}
        )
        entry["ended"] = (status == "ok") if ended is None else bool(ended)
        entry["at"] = at
        entry["inputs"].update(_hashes(run_dir, inputs))
        entry["outputs"].update(_hashes(run_dir, outputs))
    if status == "ok":
        state["stop"] = None
    elif stop is not None:
        state["stop"] = stop
    _write_state(run_dir, state)
    _append_record(
        run_dir,
        f"{at} {verb} {status}"
        + (f" step={step}" if step else "")
        + (f" {note}" if note else ""),
    )


def stale(run_dir, every=False):
    """The first unfinished or stale step, or None; with ``every`` the list of it and every later step.

    A step is unfinished when it is recorded but did not end, or when it is one of ``REQUIRED_STEPS`` and not recorded.
    It is stale when an input file's hash today differs from the one recorded. A step that is neither is current until
    an earlier one is found, and then every later step (recorded or required) is stale with it.
    """
    state = _read_state(run_dir)
    base = os.path.abspath(run_dir)
    first = None
    for step in STEPS:
        entry = state["steps"].get(step)
        if entry is None:
            bad = step in REQUIRED_STEPS
        else:
            bad = not entry.get("ended") or any(
                _hash_now(rel if os.path.isabs(rel) else os.path.join(base, rel)) != sha
                for rel, sha in entry.get("inputs", {}).items()
            )
        if bad:
            first = step
            break
    if first is None:
        return [] if every else None
    if not every:
        return first
    later = STEPS[STEPS.index(first) :]
    return [
        s for s in later if s == first or s in state["steps"] or s in REQUIRED_STEPS
    ]


# ---------------------------------------------------------------- the iteration index and the iteration key
def _check_entry(entry, where):
    ok = (
        isinstance(entry, dict)
        and entry.get("v") == VERSION
        and entry.get("ev") in INDEX_EVENTS
        and isinstance(entry.get("iteration_id"), str)
        and entry["iteration_id"]
        and isinstance(entry.get("key"), str)
        and RE_KEY.fullmatch(entry["key"])
        and all(
            isinstance(entry.get(k), str) and RE_DATE.fullmatch(entry[k])
            for k in ("start", "end")
        )
    )
    if not ok:
        raise StateError(STATE_INVALID, f"iterations.jsonl is unreadable at {where}")
    return entry


def read_index(state_root):
    """Every line of ``<state_root>/iterations.jsonl`` in order (an absent file is an empty index)."""
    path = Path(state_root) / "iterations.jsonl"
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return []
    except OSError:
        raise StateError(STATE_INVALID, f"cannot read {path}") from None
    entries = []
    for number, line in enumerate(text.split("\n"), 1):
        if not line.strip():
            continue
        try:
            entry = json.loads(line)
        except ValueError:
            raise StateError(
                STATE_INVALID, f"iterations.jsonl is unreadable at line {number}"
            ) from None
        entries.append(_check_entry(entry, f"line {number}"))
    return entries


def _latest_by_id(entries):
    """The last line of each iteration id gives its key (design 5.4)."""
    latest = {}
    for entry in entries:
        latest[entry["iteration_id"]] = entry
    return latest


def _day(value):
    ok = isinstance(value, str) and RE_DATE.fullmatch(value)
    try:
        return date.fromisoformat(value) if ok else None
    except ValueError:
        return None


def _parse_ruling(ruling, iteration_id, known_keys):
    """The key an ``iteration-key <iteration id> <key>`` ruling binds; refuse anything that is not exact."""
    if not isinstance(ruling, dict):
        raise StateError(APPROVAL_REFUSED, "the iteration-key ruling is not a ruling")
    match = RE_RULING.fullmatch(str(ruling.get("line", "")))
    if not match or match.group(1) != iteration_id:
        raise StateError(
            APPROVAL_REFUSED,
            "the ruling is not 'iteration-key <iteration id> <key>' for this iteration",
        )
    if match.group(2) not in known_keys:
        raise StateError(APPROVAL_REFUSED, "the ruling names a key no iteration has")
    channel = ruling.get("channel")
    if channel not in _VOCAB["channels"]:
        raise StateError(
            APPROVAL_REFUSED, "the ruling came by a channel that is not allowed"
        )
    if (
        not str(ruling.get("quoted", "")).strip()
        or not str(ruling.get("by", "")).strip()
    ):
        raise StateError(
            APPROVAL_REFUSED, "the ruling has no quoted words or no person"
        )
    if channel == "relay" and not str(ruling.get("relayed_by", "")).strip():
        raise StateError(
            APPROVAL_REFUSED, "a relayed ruling needs the coordinator's name"
        )
    return match.group(2)


def iteration_key(state_root, iteration, team_slug, ruling=None):
    """The key of ``iteration`` (a dict of ``id``, ``title``, ``start``, ``end``, optional ``handoff``, ``run`` and, for
    a receipt import, ``receipt_sha256``: the new line is then an ``imported`` line that carries it).

    A known iteration id keeps its key whatever its title now says. A new id gets ``<team slug>-<slug(title)>`` and one
    ``new`` line in ``iterations.jsonl``. When that key already belongs to another id, or another id has the same start
    and end dates, nothing is written and ``E-CLK-ITERATION-KEY`` (a wait) names the entry found and the ruling to give.
    A ``ruling`` (a dict of ``line``, ``quoted``, ``channel``, ``relayed_by``, ``by``) of the form
    ``iteration-key <iteration id> <key>`` binds the id to an existing key and is recorded with its quoted words; the
    caller has already checked that ``by`` is the approver. The caller holds ``writer_lock``.
    """
    iteration_id = iteration.get("id")
    title = iteration.get("title")
    start, end = iteration.get("start"), iteration.get("end")
    if not (isinstance(iteration_id, str) and iteration_id and isinstance(title, str)):
        raise StateError(PLAN_SHAPE, "the iteration has no id or no title")
    d_start, d_end = _day(start), _day(end)
    if d_start is None or d_end is None or d_start > d_end:
        raise StateError(PLAN_SHAPE, "the iteration has no valid start and end dates")
    entries = read_index(state_root)
    latest = _latest_by_id(entries)
    if iteration_id in latest:
        return latest[iteration_id]["key"]
    path = Path(state_root) / "iterations.jsonl"
    sha = iteration.get(
        "receipt_sha256"
    )  # set by a receipt import: its line is an ``imported`` line
    entry = {
        "v": VERSION,
        "ev": "imported" if sha else "new",
        "iteration_id": iteration_id,
        "title": title,
        "start": start,
        "end": end,
        "handoff": iteration.get("handoff"),
        "at": _iso(_now()),
        "run": iteration.get("run"),
    }
    if sha:
        entry["receipt_sha256"] = sha
    if ruling is not None:
        key = _parse_ruling(ruling, iteration_id, {e["key"] for e in latest.values()})
        entry.update(
            ev="iteration-key",
            key=key,
            quoted=str(ruling["quoted"]),
            channel=ruling["channel"],
            relayed_by=ruling.get("relayed_by") or None,
            by=ruling["by"],
        )
        _append(path, json.dumps(entry, ensure_ascii=False) + "\n")
        return key
    words = slug(title)
    if not words:
        raise StateError(
            PLAN_SHAPE,
            "the iteration title has no letters or digits to make a key from",
        )
    key = f"{team_slug}-{words}"
    found = next((e for e in latest.values() if e["key"] == key), None) or next(
        (e for e in latest.values() if (e["start"], e["end"]) == (start, end)), None
    )
    if found is not None:
        raise StateError(
            ITERATION_KEY,
            f"the key {key} cannot be given to iteration {iteration_id}: iteration "
            f"{found['iteration_id']} ({found['title']}) already has {found['key']} "
            f"for {found['start']} to {found['end']}",
            detail={
                "found": found,
                "key": key,
                "ruling": f"iteration-key {iteration_id} {found['key']}",
            },
        )
    entry["key"] = key
    _append(path, json.dumps(entry, ensure_ascii=False) + "\n")
    return key


def _check_mapping(state_root, key):
    """The previous iteration's mapping must exist (else PREVIOUS-MISSING) and be readable (else STATE-INVALID for it)."""
    path = Path(state_root) / key / "mapping.json"
    if not path.exists():
        raise StateError(
            PREVIOUS_MISSING, f"iteration {key} has no mapping.json", iteration=key
        )
    mapping = _read_json(path, key)
    if not isinstance(mapping, dict) or mapping.get("schema") != MAP_SCHEMA:
        raise StateError(
            STATE_INVALID, f"{path} is not a mapping this skill knows", iteration=key
        )


def previous_iteration(state_root, start, previous=None):
    """The previous iteration of one starting on ``start``, as a dict, or None when none is named.

    ``previous`` is ``"none"`` (recorded as ``from: none``), a published handoff folder (matched against the index), or
    None (the entry whose ``end`` is the latest before ``start``). The found iteration's mapping must exist and read.
    """
    if previous == "none":
        return {"from": "none", "iteration_id": None, "key": None, "title": None}
    if _day(start) is None:
        raise StateError(PLAN_SHAPE, "the iteration has no valid start date")
    entries = list(_latest_by_id(read_index(state_root)).values())
    if previous is not None:
        want = os.path.normpath(previous)
        hits = [
            e
            for e in entries
            if e.get("handoff") and os.path.normpath(e["handoff"]) == want
        ]
        if not hits:
            raise StateError(
                PREVIOUS_MISSING,
                "no iteration of the index or of a receipt import has that handoff folder",
            )
        found, source = hits[-1], "flag"
    else:
        earlier = sorted(
            (e for e in entries if e["end"] < start), key=lambda e: e["end"]
        )
        if not earlier:
            return None
        found, source = earlier[-1], "index"
    _check_mapping(state_root, found["key"])
    return {
        "from": source,
        "iteration_id": found["iteration_id"],
        "key": found["key"],
        "title": found["title"],
        "start": found["start"],
        "end": found["end"],
    }


# ---------------------------------------------------------------- rulings (read side only)
def _unescape(text):
    def one(match):
        if match.group(1) not in ESCAPES:
            raise ValueError("bad escape")
        return ESCAPES[match.group(1)]

    return RE_ESCAPE.sub(one, text)


def read_rulings(iter_dir):
    """The rows of ``<iteration folder>/rulings.tsv`` as dicts; each carries ``n``, its line after the header."""
    path = Path(iter_dir) / "rulings.tsv"
    iteration = Path(iter_dir).name
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return []
    except OSError:
        raise StateError(
            STATE_INVALID, f"cannot read {path}", iteration=iteration
        ) from None
    lines = text.split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    if not lines or tuple(lines[0].split("\t")) != RULINGS_HEADER:
        raise StateError(
            STATE_INVALID, f"{path} has no valid header", iteration=iteration
        )
    rows = []
    for number, line in enumerate(lines[1:], 1):
        cells = line.split("\t")
        try:
            if len(cells) != len(RULINGS_HEADER):
                raise ValueError("column count")
            row = dict(zip(RULINGS_HEADER, (_unescape(c) for c in cells)))
        except ValueError:
            raise StateError(
                STATE_INVALID,
                f"{path} is unreadable at row {number}",
                iteration=iteration,
            ) from None
        if (
            row["kind"] not in _VOCAB["ruling_kinds"]
            or row["channel"] not in _VOCAB["channels"]
        ):
            raise StateError(
                STATE_INVALID,
                f"{path} has an unknown kind or channel at row {number}",
                iteration=iteration,
            )
        row["n"] = number
        rows.append(row)
    return rows


# ---------------------------------------------------------------- the one file written in a planning run folder
def write_contract(planning_run_dir, text):
    """Write ``<planning run dir>/clickup/return-contract.yaml`` whole: make ``clickup/``, write ``.tmp``, rename it over.

    This is the only write the skill makes in a planning run folder. The planning run folder itself is never made here.
    """
    base = Path(planning_run_dir)
    if not base.is_dir():
        raise StateError(
            PLAN_NOT_READY, f"the planning run folder {base} does not exist"
        )
    folder = base / "clickup"
    try:
        folder.mkdir(exist_ok=True)
        if not folder.is_dir():
            raise OSError("clickup is not a folder")
        _atomic_write(folder / "return-contract.yaml", text)
    except OSError:
        raise StateError(
            PLAN_NOT_READY, f"cannot write the contract in {folder}"
        ) from None
    return folder / "return-contract.yaml"


# ---------------------------------------------------------------- the result block and the contract text (design 3, 12.3)
RESULT_TEMPLATE = SKILL_BASE / "templates" / "build" / "result.md"
OUTCOMES = ("awaiting-approval", "complete", "partial", "skipped", "stopped")
WAITS = (
    "preview approval",
    "push approval",
    "rollover approval",
    "hand-made approval",
    "iteration-key ruling",
)
COUNT_KEYS = (
    "create",
    "unchanged",
    "update",
    "close",
    "comment",
    "reassign",
    "leave",
    "handmade",
    "unknown",
)
CODE_KEYS = ("push", "rollover", "handmade")
MARKERS = (
    "RUN",
    "STEP",
    "OUTCOME",
    "PREVIEW",
    "CODES",
    "COUNTS",
    "WAITS",
    "ESCALATIONS",
    "STOP",
    "NEXT",
)
# the two stops that make a ``skipped`` outcome, and the reason word each gives the contract
SKIPPED_REASONS = {
    "E-CLK-NO-TOKEN": "no_token",
    "E-CLK-CONFIG-MISSING": "config_missing",
}
CONTRACT_VERSION = "1"
RE_MARKER = re.compile(r"\{\{([A-Z_]+)\}\}")
RE_CODE12 = re.compile(r"[0-9a-f]{12}")
RE_WORD = re.compile(r"[A-Za-z][A-Za-z0-9_-]*")
# plain words a YAML reader would not take as text
YAML_WORDS = frozenset({"null", "true", "false", "yes", "no", "on", "off", "y", "n"})


def _text(value):
    """A YAML double-quoted scalar (a JSON string, ASCII only)."""
    return json.dumps(value, ensure_ascii=True)


def _word(value):
    """null, a plain word (a run id, a step, an outcome, a code), or a quoted string."""
    if value is None:
        return "null"
    if RE_WORD.fullmatch(value) and value.lower() not in YAML_WORDS:
        return value
    return _text(value)


def _check_text(value, what, none_ok=True):
    if value is None and none_ok:
        return value
    if not isinstance(value, str) or not value.strip() or "\n" in value:
        raise ValueError(f"{what} must be one non-empty line of text")
    return value


def _block_values(values):
    """The ten keys of the result block, each checked against the closed lists of design 3 and 12.3."""
    if not isinstance(values, dict):
        raise ValueError("the result values are a dict")
    outcome = values.get("outcome")
    if outcome not in OUTCOMES:
        raise ValueError(f"outcome must be one of {OUTCOMES}")
    step = values.get("step")
    if step is not None and step not in STEPS:
        raise ValueError(f"step must be one of {STEPS} or None")
    stop = values.get("stop")
    if stop is not None and stop not in _CODES:
        raise ValueError("stop must be a code of error-codes.json or None")
    codes = dict(values.get("codes") or {})
    if set(codes) - set(CODE_KEYS):
        raise ValueError(f"codes has only {CODE_KEYS}")
    codes = {key: codes.get(key) for key in CODE_KEYS}
    if any(c is not None and not RE_CODE12.fullmatch(str(c)) for c in codes.values()):
        raise ValueError("a code is 12 lower-case hex digits or None")
    counts = dict(values.get("counts") or {})
    if set(counts) - set(COUNT_KEYS):
        raise ValueError(f"counts has only {COUNT_KEYS}")
    counts = {key: counts.get(key, 0) for key in COUNT_KEYS}
    if any(type(n) is not int or n < 0 for n in counts.values()):
        raise ValueError("a count is a whole number, 0 or more")
    waits = list(values.get("waits") or [])
    if any(w not in WAITS for w in waits):
        raise ValueError(f"a wait is one of {WAITS}")
    escalations = list(values.get("escalations") or [])
    for line in escalations:
        _check_text(line, "an escalation", none_ok=False)
    preview = _check_text(values.get("preview"), "preview")
    if preview is not None and not os.path.isabs(preview):
        raise ValueError("preview is an absolute path or None")
    return {
        "RUN": _word(_check_text(values.get("run"), "run")),
        "STEP": _word(step),
        "OUTCOME": _word(outcome),
        "PREVIEW": "null" if preview is None else _text(preview),
        "CODES": json.dumps(codes, ensure_ascii=True),
        "COUNTS": json.dumps(counts, ensure_ascii=True),
        "WAITS": json.dumps(waits, ensure_ascii=True),
        "ESCALATIONS": json.dumps(escalations, ensure_ascii=True),
        "STOP": _word(stop),
        "NEXT": "null"
        if values.get("next") is None
        else _text(_check_text(values["next"], "next", none_ok=False)),
    }


def result_block(values):
    """The result block of design section 3 as YAML text, filled into ``templates/build/result.md``.

    ``values`` holds ``outcome`` and, each optional, ``run``, ``step``, ``preview``, ``codes`` (a dict of the three
    12-hex codes or None), ``counts`` (a dict of the nine counts, missing ones 0), ``waits``, ``escalations``, ``stop``
    (an ``E-CLK`` code) and ``next``. A value outside the closed lists is a ``ValueError``; so is a template whose
    markers are not exactly the ten this function fills. Standard library only; PyYAML reads the result.
    """
    filled = _block_values(values)
    template = RESULT_TEMPLATE.read_text(encoding="utf-8")
    found = RE_MARKER.findall(template)
    if sorted(found) != sorted(MARKERS):
        raise ValueError("the result template's markers are not the ten of the block")
    return RE_MARKER.sub(lambda m: filled[m.group(1)], template)


def worker_fields(values):
    """``(worker_status, reason)`` of the outcome table of design 12.3, from ``outcome`` and ``stop``."""
    outcome, stop = values.get("outcome"), values.get("stop")
    if outcome == "complete":
        return "succeeded", None
    if outcome in ("awaiting-approval", "partial"):
        return "partial", None
    if outcome == "skipped":
        if stop not in SKIPPED_REASONS:
            raise ValueError("a skipped run is stopped by no token or no team file")
        return "failed", SKIPPED_REASONS[stop]
    if outcome == "stopped":
        if stop == ITERATION_KEY:
            return "partial", None
        return "failed", stop or "unexpected"
    raise ValueError(f"outcome must be one of {OUTCOMES}")


def contract_text(values):
    """The text of ``clickup/return-contract.yaml``: the WC-4 worker fields, then the result block (design 12.3).

    ``worker_status`` and ``reason`` follow the outcome table (``worker_fields``) unless ``values`` names them.
    ``command`` and ``report_path`` are text or None; ``artifacts`` is always empty and ``blocked_question`` null.
    """
    block = result_block(values)
    status, reason = worker_fields(values)
    status = values.get("worker_status", status)
    reason = values.get("reason", reason)
    if status not in ("succeeded", "partial", "failed"):
        raise ValueError("worker_status is succeeded, partial or failed")
    report = _check_text(values.get("report_path"), "report_path")
    if report is not None and not os.path.isabs(report):
        raise ValueError("report_path is an absolute path or None")
    command = _check_text(values.get("command"), "command")
    head = [
        f"worker_contract_version: {_text(CONTRACT_VERSION)}",
        f"worker_status: {status}",
        f"command: {'null' if command is None else _text(command)}",
        f"report_path: {'null' if report is None else _text(report)}",
        "artifacts: []",
        "blocked_question: null",
        f"reason: {_word(reason)}",
    ]
    return "\n".join(head) + "\n" + block


def write_result(run_dir, values, notes=()):
    """Write ``<run folder>/result.md`` whole (the result block) and return its path.

    ``notes`` are one-line remarks of the verb (``finish`` says there whether its scan was complete). Each is written
    after the block as a YAML comment (``# ...``), so the file still reads as the block and the block printed to the
    session stays the block alone."""
    path = Path(run_dir) / "result.md"
    text = result_block(values)
    for note in notes:
        text += "# " + _check_text(note, "a note", none_ok=False) + "\n"
    _atomic_write(path, text)
    return path
