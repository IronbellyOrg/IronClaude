"""Run folder, lock, hashes, receipts and wave end checks (design sections 5 and 8, REQ 7.2 and 7.4).

Standard library only. A run folder is `<run_root>/<slug(iteration title)>-<yyyymmdd-hhmm>/`. Every verb writes one hashed
receipt; `state.json` is rebuilt from the receipts, so no verb edits another verb's file. Each wave has one `ends_<n>()`
function. A wave is stale when the hash of its inputs differs from the hash recorded when it ended, and every later wave
is stale with it.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import socket
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path

from . import tables

SKILL_BASE = Path(__file__).resolve().parents[2]
with open(SKILL_BASE / "data" / "thresholds.json", encoding="utf-8") as _fh:
    THRESHOLDS = json.load(_fh)
with open(SKILL_BASE / "data" / "vocabulary.json", encoding="utf-8") as _fh:
    VOCAB = json.load(_fh)

UNBUILT_WAVES = VOCAB["unbuilt_waves"]
UNBUILT_LINE = VOCAB["unbuilt_wave_line"]
WAVES = list(range(0, 14))


class StateError(Exception):
    def __init__(self, code: str, message: str, exit_code: int):
        self.code = code
        self.message = message
        self.exit_code = exit_code
        super().__init__(f"{code}: {message}")


# ---------------------------------------------------------------- paths and slug
def slug(text: str) -> str:
    """Lower case ASCII letters, digits and hyphens only; at most 64 characters; never empty (REQ 7.4)."""
    s = re.sub(r"[^a-z0-9]+", "-", _ascii_lower(text))
    s = re.sub(r"-+", "-", s).strip("-")[:64].strip("-")
    return s or "iteration"


def _ascii_lower(text: str) -> str:
    return "".join(ch.lower() if ch.isascii() else "-" for ch in (text or ""))


def safe_join(base: str | os.PathLike, *parts: str) -> Path:
    """base joined with parts, refused when it leaves base: an absolute part, `..`, or a symlink that escapes."""
    root = Path(base).resolve()
    for part in parts:
        if os.path.isabs(part) or ".." in Path(part).parts:
            raise StateError(
                "E-ITER-RUN-NOT-FOUND", f"path part {part!r} leaves the folder", 2
            )
    target = root.joinpath(*parts)
    real = Path(os.path.realpath(target))
    if real != root and root not in real.parents:
        raise StateError("E-ITER-RUN-NOT-FOUND", f"{target} resolves outside {root}", 2)
    return target


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


def iso(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


class Run:
    def __init__(self, path: str | os.PathLike):
        # a leading ~ is expanded here: the worker guard refuses a path that starts with ~
        self.path = Path(os.path.expanduser(str(path))).resolve()
        self.id = self.path.name

    def p(self, *parts: str) -> Path:
        return safe_join(self.path, *parts)

    def exists(self) -> bool:
        return self.path.is_dir()


def tighten(folder: Path) -> None:
    """Take the group and other bits off every folder and file under `folder`, which an earlier build may have made open.

    A link is never followed or changed. The owner's own bits, the execute bit included, stay.
    """
    for dirpath, dirnames, filenames in os.walk(folder):
        for name in [".", *dirnames, *filenames]:
            p = os.path.join(dirpath, name)
            try:
                if os.path.islink(p):
                    continue
                mode = os.stat(p).st_mode
                if mode & 0o077:
                    os.chmod(p, mode & ~0o077)
            except OSError:
                continue  # gone since the walk began


def open_run(path: str | os.PathLike) -> Run:
    run = Run(path)
    if not run.exists() or not run.p("state.json").exists():
        raise StateError("E-ITER-RUN-NOT-FOUND", f"no run folder at {path}", 2)
    tighten(
        run.path
    )  # the run holds issue text: closed to other local users even when an earlier build left it open
    return run


def create_run(
    run_root: str | os.PathLike, iteration_title: str, now: datetime, session: str
) -> Run:
    """Make the run folder and its exclusive lock. A name that exists is refused, never reused."""
    root = Path(os.path.expanduser(str(run_root)))
    root.mkdir(parents=True, exist_ok=True, mode=0o700)
    name = f"{slug(iteration_title)}-{now.astimezone(timezone.utc):%Y%m%d-%H%M}"
    folder = safe_join(root, name)
    try:
        folder.mkdir(mode=0o700)
    except FileExistsError:
        raise StateError(
            "E-ITER-RUN-LOCKED", f"the run folder {name} already exists", 4
        ) from None
    os.chmod(
        folder, 0o700
    )  # the run folder holds issue text: closed to other local users whatever the umask and the mode of the root
    run = Run(folder)
    for sub in ("receipts", "tmp", "backup", "guard"):
        run.p(sub).mkdir()
    create_lock(run, session, now)
    save_state(
        run,
        {
            "run_id": run.id,
            "generation": 0,
            "map_sha": None,
            "waves": {},
            "install": None,
            "stopped": None,
        },
    )
    return run


# ---------------------------------------------------------------- lock
def _lock_body(session: str, now: datetime) -> str:
    return (
        json.dumps(
            {"session": session, "host": socket.gethostname(), "created": iso(now)},
            sort_keys=True,
        )
        + "\n"
    )


def create_lock(run: Run, session: str, now: datetime | None = None) -> None:
    try:
        fd = os.open(run.p("run.lock"), os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    except FileExistsError:
        raise StateError("E-ITER-RUN-LOCKED", "the run already has a lock", 4) from None
    with os.fdopen(fd, "w") as fh:
        fh.write(_lock_body(session, now or utc_now()))


def lock_holder(run: Run) -> dict | None:
    p = run.p("run.lock")
    return json.loads(p.read_text()) if p.exists() else None


def hold(run: Run, session: str) -> None:
    """Every verb after intake: the lock must exist and belong to this session, else E-ITER-RUN-LOCKED (exit 4)."""
    holder = lock_holder(run)
    if holder is None:
        raise StateError(
            "E-ITER-RUN-LOCKED", "the run has no lock (released or never made)", 4
        )
    if holder["session"] != session:
        raise StateError(
            "E-ITER-RUN-LOCKED",
            "another session holds this run; resume with --take-over",
            4,
        )
    refuse_if_stopped(run)


def take_over(run: Run, new_session: str) -> None:
    """Move the lock to a new session. Never by age or by process: only by this call."""
    if lock_holder(run) is None:
        raise StateError("E-ITER-RUN-LOCKED", "the run has no lock to take over", 4)
    tmp = run.p("tmp", "run.lock.new")
    tmp.write_text(_lock_body(new_session, utc_now()))
    os.replace(tmp, run.p("run.lock"))


def release_lock(run: Run) -> None:
    """Only `status --final` calls this."""
    if run.p("run.lock").exists():
        run.p("run.lock").unlink()


# ---------------------------------------------------------------- hashing
def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: str | os.PathLike) -> str:
    p = Path(path)
    return sha256_bytes(p.read_bytes()) if p.is_file() else "absent"


def hash_pairs(pairs: list[tuple[str, bytes]]) -> str:
    h = hashlib.sha256()
    for name, data in sorted(pairs, key=lambda x: x[0]):
        h.update(name.encode() + b"\0" + str(len(data)).encode() + b"\0" + data + b"\0")
    return h.hexdigest()


def tree_hash(directory: str | os.PathLike) -> str:
    """Hash of every file under a folder (relative path and bytes), ignoring byte-code caches."""
    base = Path(directory)
    pairs = []
    if base.is_dir():
        for f in sorted(base.rglob("*")):
            if f.is_file() and "__pycache__" not in f.parts and f.suffix != ".pyc":
                pairs.append((f.relative_to(base).as_posix(), f.read_bytes()))
    return hash_pairs(pairs)


def _fenced_body(text: str) -> str:
    out, inside = [], False
    for line in text.split("\n"):
        if "BUILT-END" in line:
            inside = False
        if inside:
            out.append(line)
        if "BUILT-START" in line:
            inside = True
    return "\n".join(out)


def _files_under(run: Run, sub: str) -> list[Path]:
    base = run.p(sub)
    return (
        sorted(
            f for f in base.rglob("*") if f.is_file() and not f.name.startswith(".tmp-")
        )
        if base.is_dir()
        else []
    )


PLAN_FILES = ["config.lock.json", "rulings.tsv", "keys.tsv", "apply-plan.tsv"]


def _config_leaves(obj, path: str = "", rule_path: str = ""):
    """(full path, rule path, value) for every leaf of the config; a list item is `[i]` in the full path and `[]` in the rule path."""
    if isinstance(obj, dict) and obj:
        for k in sorted(obj):
            yield from _config_leaves(
                obj[k],
                f"{path}.{k}" if path else k,
                f"{rule_path}.{k}" if rule_path else k,
            )
    elif isinstance(obj, list) and obj:
        for i, item in enumerate(obj):
            yield from _config_leaves(item, f"{path}[{i}]", f"{rule_path}[]")
    else:
        yield path, rule_path, obj


def config_first_wave(rule_path: str) -> int:
    """The first wave a config leaf feeds: the longest rule of vocabulary.json `config_first_wave` that is a path prefix."""
    rules = VOCAB["config_first_wave"]
    best, best_len = rules["*"], -1
    for rule, wave in rules.items():
        if rule == "*":
            continue
        if (
            rule_path == rule
            or rule_path.startswith(rule + ".")
            or rule_path.startswith(rule + "[")
        ) and len(rule) > best_len:
            best, best_len = wave, len(rule)
    return best


def config_slice(run: Run, wave: int) -> bytes:
    """The part of config.lock.json that wave `wave` depends on: every leaf whose first wave is at most `wave`. A change to a
    key that feeds only a later wave therefore leaves this wave's hash alone. A file that is not a JSON object hashes whole."""
    p = run.p("config.lock.json")
    if not p.is_file():
        return b"absent"
    raw = p.read_bytes()
    try:
        obj = json.loads(raw)
    except ValueError:
        return raw
    if not isinstance(obj, dict):
        return raw
    kept = [
        [full, val]
        for full, rule, val in _config_leaves(obj)
        if config_first_wave(rule) <= wave
    ]
    return json.dumps(kept, sort_keys=True).encode()


PLAN_CONFIG_WAVE = 10  # the plan hash covers the config keys that feed waves up to the approval; publish and ClickUp keys come after it


def _rulings_bytes(run: Run) -> bytes | None:
    """rulings.tsv without its `config-change` rows: those record an edit of config.lock.json, which the config slice already covers
    (and which must not void an approval when the key changed feeds only a later wave). None when only the header is left."""
    lines = (
        run.p("rulings.tsv").read_text(encoding="utf-8", errors="replace").split("\n")
    )
    kept = [
        ln for ln in lines if ln.split("\t")[2:3] != ["config-change"] and ln.strip()
    ]
    if len(kept) == 1 and kept[0].startswith("id\t"):
        return None
    return "\n".join(kept).encode()


def plan_inputs(run: Run, config_wave: int | None = None) -> list[tuple[str, bytes]]:
    """The (path, bytes) pairs the plan hash covers: config.lock.json (the keys that feed waves up to 10, so a change to a
    publish or ClickUp key leaves an approval standing), rulings.tsv (not its config-change rows), keys.tsv, every file under
    cards/ and plan/, apply-plan.tsv, and the fenced bodies of every file under handoff/ (an empty handoff/ adds nothing). A
    wave's own input hash (`config_wave`) uses the config slice of that wave instead."""
    pairs = []
    for name in PLAN_FILES:
        if run.p(name).is_file():
            if name == "config.lock.json":
                pairs.append(
                    (
                        name,
                        config_slice(
                            run,
                            PLAN_CONFIG_WAVE if config_wave is None else config_wave,
                        ),
                    )
                )
            elif name == "rulings.tsv":
                data = _rulings_bytes(run)
                if data is not None:
                    pairs.append((name, data))
            else:
                pairs.append((name, run.p(name).read_bytes()))
    for sub in ("cards", "plan"):
        for f in _files_under(run, sub):
            pairs.append((f.relative_to(run.path).as_posix(), f.read_bytes()))
    for f in _files_under(run, "handoff"):
        pairs.append(
            (
                f.relative_to(run.path).as_posix(),
                _fenced_body(f.read_text(encoding="utf-8", errors="replace")).encode(),
            )
        )
    return pairs


def plan_hash(run: Run) -> str:
    return hash_pairs(plan_inputs(run))


def plan_code(run: Run) -> str:
    return plan_hash(run)[:12]


# ---------------------------------------------------------------- the inputs of each wave
CONFIG = ["@config"]  # the slice of the config the wave reads (config_slice)
_CARDS = ["cards/batch-*.md"]
_PLAN_SET = [
    "plan/selection.tsv",
    "plan/assignment.tsv",
    "plan/themes.tsv",
    "plan/link-dependencies.tsv",
    "plan/overlaps.tsv",
    "plan/same-owner.tsv",
    "plan/questions.tsv",
    "plan/connected.tsv",
]
WAVE_INPUTS: dict[int, list[str]] = {
    0: [],
    1: CONFIG,
    2: CONFIG + ["keys.tsv", "carryover.tsv", "ongoing.tsv"],
    3: CONFIG + _CARDS,
    4: _CARDS + ["plan/buckets.md", "plan/theme-additions/*"],
    5: CONFIG
    + _CARDS
    + [
        "plan/buckets.md",
        "plan/link-dependencies.tsv",
        "plan/overlaps.tsv",
        "plan/same-owner.tsv",
        "plan/questions.tsv",
        "plan/connected.tsv",
        "carryover.tsv",
        "ongoing.tsv",
        "live/plan-facts.tsv",
        "@rulings:5",
        "keys.tsv",
        "manifest.tsv",
        "parents.tsv",
        "blocked-by.tsv",
        "board.tsv",
        "issues.tsv",
    ],
    6: CONFIG
    + _CARDS
    + [
        "plan/selection.tsv",
        "plan/same-owner.tsv",
        "plan/overlaps.tsv",
        "plan/link-dependencies.tsv",
        "plan/buckets.md",
        "keys.tsv",
        "issues.tsv",
        "blocked-by.tsv",
        "ongoing.tsv",
        "@rulings:6",
    ],
    7: CONFIG
    + [
        "plan/selection.tsv",
        "plan/assignment.tsv",
        "plan/themes.tsv",
        "plan/link-dependencies.tsv",
        "plan/overlaps.tsv",
        "plan/questions.tsv",
        "plan/connected.tsv",
        "issues.tsv",
        "@rulings:7",
    ],
    8: CONFIG,
    # waves 9 and 10 read the plan hash inputs, apply-plan.tsv among them, so a later change to that file marks both stale
    9: ["@plan"],
    10: ["@plan", "live/plan-facts.tsv"],
    11: ["@plan", "approvals.tsv", "apply-plan.tsv"],
    12: CONFIG,
    13: CONFIG,
}


def wave_input_hash(run: Run, wave: int) -> str:
    pairs: list[tuple[str, bytes]] = []
    for pat in WAVE_INPUTS[wave]:
        if pat == "@plan":
            pairs.extend(plan_inputs(run, config_wave=wave))
            continue
        if pat == "@config":
            pairs.append(("config", config_slice(run, wave)))
            continue
        if pat.startswith("@rulings:"):
            # only the rulings of the kinds that wave reads (vocabulary.json ruling_kinds_by_wave), so a `feature` ruling
            # marks wave 7 stale and leaves waves 5 and 6 current
            kinds = VOCAB["ruling_kinds_by_wave"][pat.split(":", 1)[1]]
            p = run.p("rulings.tsv")
            if p.is_file():
                for row in tables.read(p):
                    if row["kind"] in kinds:
                        pairs.append(
                            (
                                f"rulings:{row['id']}",
                                json.dumps(row, sort_keys=True).encode(),
                            )
                        )
            continue
        for f in sorted(run.path.glob(pat)):
            if f.is_file():
                pairs.append((f.relative_to(run.path).as_posix(), f.read_bytes()))
    return hash_pairs(pairs)


# ---------------------------------------------------------------- state and receipts
def save_state(run: Run, state: dict) -> None:
    fd, tmp = tempfile.mkstemp(dir=run.path, prefix=".tmp-", suffix=".json")
    with os.fdopen(fd, "w") as fh:
        json.dump(state, fh, indent=2, sort_keys=True)
        fh.write("\n")
    os.replace(tmp, run.p("state.json"))


def load_state(run: Run) -> dict:
    return json.loads(run.p("state.json").read_text())


_counter = [0]


def write_receipt(
    run: Run,
    verb: str,
    wave: int | None,
    status: str,
    input_hashes: dict | None = None,
    output_hashes: dict | None = None,
    errors: list | None = None,
    extra: dict | None = None,
) -> Path:
    """One receipt per verb call, written by that verb only. A wave's own input hash is recorded in it."""
    state = load_state(run)
    _counter[0] += 1
    stamp = utc_now().strftime("%Y%m%dT%H%M%S%fZ") + f"{_counter[0]:04d}"
    body = {
        "verb": verb,
        "wave": wave,
        "generation": state["generation"],
        "status": status,
        "input_hashes": input_hashes or {},
        "output_hashes": output_hashes or {},
        "errors": errors or [],
        "extra": extra or {},
        "wave_input_hash": wave_input_hash(run, wave) if wave is not None else None,
        "time": iso(utc_now()),
    }
    path = run.p("receipts", f"{stamp}-{verb.replace(' ', '-')}.json")
    path.write_text(json.dumps(body, indent=2, sort_keys=True) + "\n")
    rebuild_state(run)
    return path


def receipts(run: Run) -> list[dict]:
    return [json.loads(f.read_text()) for f in sorted(run.p("receipts").glob("*.json"))]


def latest(run: Run, verb: str, wave: int | None = None) -> dict | None:
    hit = None
    for r in receipts(run):
        if r["verb"] == verb and (wave is None or r["wave"] == wave):
            hit = r
    return hit


def rebuild_state(run: Run) -> dict:
    """state.json from the receipts (and the few facts that are not receipts: generation, install hashes, stop)."""
    old = load_state(run)
    waves: dict[str, dict] = {}
    for r in receipts(run):
        if r["wave"] is None:
            continue
        w = waves.setdefault(str(r["wave"]), {"verbs": {}})
        w["verbs"][r["verb"]] = {
            "status": r["status"],
            "input_hash": r["wave_input_hash"],
            "time": r["time"],
        }
        w["status"], w["input_hash"] = r["status"], r["wave_input_hash"]
        w["output_hash"] = sha256_bytes(
            json.dumps(r["output_hashes"], sort_keys=True).encode()
        )
    old["waves"] = waves
    save_state(run, old)
    return old


def note_map_written(run: Run, data: bytes) -> int:
    """The generation rises each time build map writes a plan/map.json whose bytes differ from the last one."""
    state = load_state(run)
    sha = sha256_bytes(data)
    if state["map_sha"] != sha:
        state["map_sha"] = sha
        state["generation"] += 1
        save_state(run, state)
    return state["generation"]


# ---------------------------------------------------------------- stale waves and resume
def stale_waves(run: Run) -> list[int]:
    """Waves whose recorded input hash differs from the current one, and every later wave with a record."""
    state = load_state(run)
    first = None
    for w in WAVES:
        rec = state["waves"].get(str(w))
        if (
            rec
            and rec.get("input_hash") is not None
            and rec["input_hash"] != wave_input_hash(run, w)
        ):
            first = w
            break
    if first is None:
        return []
    return [w for w in WAVES if w >= first and str(w) in state["waves"]]


def next_wave(run: Run) -> tuple[int | None, str]:
    """The wave `--resume` continues at: the first stale or unfinished one. `NEXT wave=<n> reason=<...>` prints it."""
    stale = stale_waves(run)
    for w in WAVES:
        if w in stale:
            return w, f"stale:{', '.join(WAVE_INPUTS[w]) or 'inputs'}"
        if not ENDS[w](run):
            return w, (STOP_REASON.get(w, lambda _run: None)(run) or "unfinished")
    return None, "none"


# ---------------------------------------------------------------- record, backups, overwrite refusal
def record_text(run: Run) -> str:
    p = run.p("record.md")
    return p.read_text(encoding="utf-8") if p.exists() else ""


def append_record(run: Run, line: str) -> None:
    with open(run.p("record.md"), "a", encoding="utf-8") as fh:
        fh.write(line.rstrip("\n") + "\n")


def has_unbuilt_line(run: Run, wave: int) -> bool:
    return UNBUILT_LINE.format(n=wave) in record_text(run).split("\n")


def backup_before(run: Run, verb: str, relpaths: list[str]) -> Path:
    """Copy outputs to backup/before-<verb>-<n>/ before a --rebuild and log the copy in record.md."""
    slug_verb = verb.replace(" ", "-")
    n = len(list(run.p("backup").glob(f"before-{slug_verb}-*"))) + 1
    dest = run.p("backup", f"before-{slug_verb}-{n}")
    dest.mkdir()
    for rel in relpaths:
        src = run.p(rel)
        if src.is_file():
            (dest / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dest / rel)
    append_record(
        run,
        f"backup: {len(relpaths)} path(s) copied to backup/before-{slug_verb}-{n}/ before {verb} --rebuild",
    )
    return dest


def worker_started(run: Run, relpath: str) -> bool:
    p = run.p("workers.tsv")
    if not p.exists():
        return False
    return any(
        r["stub"] == relpath and r["state"] in ("started", "filled")
        for r in tables.read(p)
    )


def check_overwrite(run: Run, verb: str, relpath: str, rebuild: bool) -> None:
    """A file a worker has started is never overwritten without --rebuild; with it, the old file is backed up first."""
    if run.p(relpath).exists() and worker_started(run, relpath):
        if not rebuild:
            raise StateError(
                "E-ITER-OVERWRITE-REFUSED",
                f"{relpath} was started by a worker; use --rebuild",
                4,
            )
        backup_before(run, verb, [relpath])


# ---------------------------------------------------------------- install-folder hashes
def install_hashes(
    skill_base: str | os.PathLike,
    agent_path: str | os.PathLike,
    guard_path: str | os.PathLike,
    config_path: str | os.PathLike,
) -> dict:
    """SHA-256 of the installed skill's scripts/, data/ and templates/, the agent copy, the guard script and the config file."""
    base = Path(skill_base)
    return {
        "scripts": tree_hash(base / "scripts"),
        "data": tree_hash(base / "data"),
        "templates": tree_hash(base / "templates"),
        "agent": sha256_file(agent_path),
        "guard": sha256_file(guard_path),
        "config": sha256_file(config_path),
    }


def record_install(run: Run, hashes: dict) -> None:
    state = load_state(run)
    state["install"] = {"baseline": hashes}
    save_state(run, state)


def check_install(run: Run, current: dict) -> None:
    """A difference stops the run: recorded in state.json and record.md, and every later verb refuses (exit 4)."""
    state = load_state(run)
    if not state.get("install"):
        return
    changed = sorted(
        k for k, v in state["install"]["baseline"].items() if current.get(k) != v
    )
    if changed:
        state["stopped"] = {
            "code": "E-ITER-OVERWRITE-REFUSED",
            "reason": "installed file changed during a worker wave: "
            + ", ".join(changed),
        }
        save_state(run, state)
        append_record(
            run, f"STOP E-ITER-OVERWRITE-REFUSED: {state['stopped']['reason']}"
        )
        raise StateError("E-ITER-OVERWRITE-REFUSED", state["stopped"]["reason"], 4)


def reset_config_baseline(run: Run, config_hash: str) -> None:
    """`--amend-config` takes in an edited config: only the config baseline moves."""
    state = load_state(run)
    if state.get("install"):
        state["install"]["baseline"]["config"] = config_hash
        save_state(run, state)


def refuse_if_stopped(run: Run) -> None:
    stop = load_state(run).get("stopped")
    if stop:
        raise StateError(
            stop["code"],
            f"the run is stopped: {stop['reason']}; reinstall the skill and start a new run",
            4,
        )


# ---------------------------------------------------------------- worker pointers
def remove_wave_pointers(
    pointer_dir: str | os.PathLike, run_id: str, wave: int
) -> list[str]:
    """At a wave's end, remove that wave's pointer files and their bindings (the guard's working state)."""
    removed = []
    base = Path(pointer_dir)
    for ptr in sorted(base.glob(f"{run_id}-*.json")):
        try:
            body = json.loads(ptr.read_text())
        except ValueError:
            continue
        if body.get("wave") == wave:
            for f in (ptr, ptr.with_suffix(".binding")):
                if f.exists():
                    f.unlink()
                    removed.append(f.name)
    return removed


# ---------------------------------------------------------------- quiet
def quiet_status(
    path: str | os.PathLike, now: float | None = None, started_at: float | None = None
) -> tuple[int, str]:
    """(exit code, label): 0 `quiet` once the file has not changed for quiet_seconds; 1 `changing` while it is still changing;
    1 `deadline` when it has not changed since the worker started and worker_deadline_minutes have passed."""
    now = time.time() if now is None else now
    mtime = Path(path).stat().st_mtime
    if (
        started_at is not None
        and mtime <= started_at
        and now - started_at >= THRESHOLDS["worker_deadline_minutes"] * 60
    ):
        return 1, "deadline"
    if now - mtime >= THRESHOLDS["quiet_seconds"]:
        return 0, "quiet"
    return 1, "changing"


# ---------------------------------------------------------------- wave end checks
def _ok(run: Run, verb: str, wave: int) -> bool:
    r = latest(run, verb, wave)
    return bool(r and r["status"] == "ok")


def _unbuilt(run: Run, wave: int) -> bool:
    return has_unbuilt_line(run, wave)


def ends_0(run: Run) -> bool:
    return all(
        run.p(f).is_file()
        for f in ("config.lock.json", "facts.json", "record.md", "state.json")
    ) and _ok(run, "intake", 0)


def ends_1(run: Run) -> bool:
    files = all(
        run.p(f).is_file() for f in ("keys.tsv", "carryover.tsv", "ongoing.tsv")
    )
    pull = latest(run, "pull", 1)
    return files and bool(
        pull and pull["status"] == "ok" and pull["extra"].get("count_agrees") is True
    )


def ends_2(run: Run) -> bool:
    cards = sorted(run.p("cards").glob("batch-*.md")) if run.p("cards").is_dir() else []
    return _ok(run, "check cards", 2) and all(
        c.read_text().split("\n", 1)[0] == "Status: complete" for c in cards
    )


def ends_3(run: Run) -> bool:
    """Wave 3 ends when `check buckets` passed and the checker flipped the file (it flips only after `quiet` exits 0)."""
    f = run.p("plan", "buckets.md")
    return (
        _ok(run, "check buckets", 3)
        and f.is_file()
        and f.read_text(encoding="utf-8").split("\n", 1)[0] == "Status: complete"
    )


def ends_4(run: Run) -> bool:
    """`no-pairs` recorded (no slice, no review, no ledger), or every slice passes, apply links is repeat-safe and, when link
    slices exist, the links review ledger holds (Task 24 completes the ledger part through `ledger_gate`)."""
    if (
        "no-pairs" in record_text(run).split("\n")
        and not run.p("plan", "links", "slices.tsv").is_file()
    ):
        return True
    ok = _ok(run, "check links", 4) and _ok(run, "apply links", 4)
    slices = run.p("plan", "links", "slices.tsv")
    if not ok:
        return False
    if links_repeat_safe and not links_repeat_safe(
        run
    ):  # `apply links --dry-run` must change no file
        return False
    if slices.is_file() and ledger_gate:
        return bool(ledger_gate(run, "links"))
    return True


def ends_5(run: Run) -> bool:
    return _ok(run, "select", 5) and run.p("plan", "selection.tsv").is_file()


def ends_6(run: Run) -> bool:
    return _ok(run, "assign", 6) and run.p("plan", "assignment.tsv").is_file()


def ends_7(run: Run) -> bool:
    return _ok(run, "check map", 7) and run.p("plan", "map.json").is_file()


def ends_8(run: Run) -> bool:
    return _unbuilt(run, 8)


def ends_9(run: Run) -> bool:
    return bool(ledger_gate and ledger_gate(run, "plan"))


def ends_10(run: Run) -> bool:
    p = run.p("approvals.tsv")
    if not p.exists():
        return False
    code = plan_hash(run)
    return any(r["plan_hash"] == code for r in tables.read(p))


def ends_11(run: Run) -> bool:
    """Wave 11 ends when the approval for this plan was written under and checked: the newest `apply` that records an approval id is ok (so the
    count rule held), every row of `apply-plan.tsv` that was not taken out of the run has a journal state and none is `intent`, `failed` or `drift`,
    the newest `ready-check` is ok and its file is not older than the journal, and the write plan is not stale. A run with no approval has not got here."""
    if not ends_10(run):
        return False
    from . import (  # these read the run through this module: imported here, when the check runs
        journal,
        qa,
    )

    mine = [
        r
        for r in receipts(run)
        if r["verb"] == "apply" and r["wave"] == 11 and r["extra"].get("approval")
    ]
    if not mine or mine[-1]["status"] != "ok":
        return False
    approval = next(
        (
            a
            for a in tables.read(run.p("approvals.tsv"))
            if a["id"] == mine[-1]["extra"]["approval"]
        ),
        None,
    )
    if approval is None or approval["plan_hash"] != plan_hash(run):
        return False
    dropped = set(filter(None, approval["without"].split(",")))
    try:
        writes = json.loads(run.p("config.lock.json").read_text(encoding="utf-8")).get(
            "writes", {}
        )
    except (OSError, ValueError):
        writes = {}
    off = {k for k, v in writes.items() if v is False}
    final = journal.last_states(run)
    run_rows = [
        r
        for r in tables.read(run.p("apply-plan.tsv"))
        if r["kind"] not in dropped and r["kind"] not in off
    ]
    for row in run_rows:
        if final.get(row["action id"]) in (None, "intent", "failed", "drift"):
            return False
    ready = latest(run, "ready-check", 11)
    check, jf = run.p("ready-check.md"), run.p("apply-journal.tsv")
    if not (ready and ready["status"] == "ok" and check.is_file()):
        return False
    if (
        run_rows and not jf.is_file()
    ):  # no journal is fine only when the approval took every row out of the run
        return False
    if jf.is_file() and check.stat().st_mtime_ns <= jf.stat().st_mtime_ns:
        return False
    return qa.plan_stale(run) is None


def ends_12(run: Run) -> bool:
    return _unbuilt(run, 12)


def ends_13(run: Run) -> bool:
    return (
        record_text(run).split("\n", 1)[0] == "Status: complete"
        and run.p("result.md").is_file()
    )


ENDS = {
    0: ends_0,
    1: ends_1,
    2: ends_2,
    3: ends_3,
    4: ends_4,
    5: ends_5,
    6: ends_6,
    7: ends_7,
    8: ends_8,
    9: ends_9,
    10: ends_10,
    11: ends_11,
    12: ends_12,
    13: ends_13,
}

# Set by the review loop module (Task 24): ledger_gate(run, target) is True when the target's ledger holds PASS with no
# deferred row, or the capped acceptance applies. None until then, so ends_9 does not hold without a review.
ledger_gate = None
STOP_REASON: dict = {}  # wave -> f(run) giving the text `NEXT wave=<n> reason=<...>` prints when that wave is unfinished for a named reason (lib/qa.py sets wave 9)
links_repeat_safe = None  # set by lib/links.py: reruns `apply links --dry-run` and says whether it would change nothing


def ends_all(run: Run) -> dict[int, bool]:
    return {w: bool(ENDS[w](run)) for w in WAVES}
