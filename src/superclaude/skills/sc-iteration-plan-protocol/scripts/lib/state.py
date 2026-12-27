"""The run folder: a plain log, one small state file and the plan code.

Standard library only. A run folder is `<run_root>/<slug(iteration title)>-<yyyymmdd-hhmm>/`. `record.md` is a plain log
(its first line is `Status: incomplete` or `Status: complete`). `state.json` holds only which waves ended and the approval:
`{"waves": {"3": "ended"}, "approval": null}`. A checker verb marks its wave ended and clears every later wave, so a rebuild
makes the later waves unfinished; `next_wave` names the first wave not ended, which is where a resume starts.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

SKILL_BASE = Path(__file__).resolve().parents[2]
# Wave 8 is the handoff files (`check handoffs` ends it); there is no publish wave.
WAVES = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 13]
APPROVAL_WAVE = 10


class StateError(Exception):
    def __init__(self, code: str, message: str, exit_code: int):
        self.code = code
        self.message = message
        self.exit_code = exit_code
        super().__init__(f"{code}: {message}")


# ---------------------------------------------------------------- paths and slug
def slug(text: str) -> str:
    """Lower case ASCII letters, digits and hyphens only; at most 64 characters; never empty."""
    s = "".join(ch.lower() if ch.isascii() else "-" for ch in (text or ""))
    s = re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s)).strip("-")[:64].strip("-")
    return s or "iteration"


def safe_join(base: str | os.PathLike, *parts: str) -> Path:
    """base joined with parts, refused when it leaves base: an absolute part, `..`, or a symlink that escapes."""
    root = Path(base).resolve()
    for part in parts:
        if os.path.isabs(part) or ".." in Path(part).parts:
            raise StateError("E-ITER-USAGE", f"path part {part!r} leaves the folder", 2)
    target = root.joinpath(*parts)
    real = Path(os.path.realpath(target))
    if real != root and root not in real.parents:
        raise StateError("E-ITER-USAGE", f"{target} resolves outside {root}", 2)
    return target


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


def iso(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


class Run:
    def __init__(self, path: str | os.PathLike):
        self.path = Path(os.path.expanduser(str(path))).resolve()
        self.id = self.path.name

    def p(self, *parts: str) -> Path:
        return safe_join(self.path, *parts)

    def exists(self) -> bool:
        return self.path.is_dir()


def open_run(path: str | os.PathLike) -> Run:
    run = Run(path)
    if not run.exists() or not run.p("state.json").exists():
        raise StateError("E-ITER-USAGE", f"no run folder at {path}", 2)
    return run


def create_run(run_root: str | os.PathLike, iteration_title: str, now: datetime) -> Run:
    """Make the run folder. A name that exists is refused, never reused."""
    root = Path(os.path.expanduser(str(run_root)))
    root.mkdir(parents=True, exist_ok=True, mode=0o700)
    name = f"{slug(iteration_title)}-{now.astimezone(timezone.utc):%Y%m%d-%H%M}"
    folder = safe_join(root, name)
    try:
        folder.mkdir(mode=0o700)
    except FileExistsError:
        raise StateError(
            "E-ITER-USAGE", f"the run folder {name} already exists", 2
        ) from None
    os.chmod(folder, 0o700)  # the run holds issue text: closed to other local users
    run = Run(folder)
    save_state(run, {"waves": {}, "approval": None})
    return run


# ---------------------------------------------------------------- the waves
def write_file(path, data) -> None:
    """Replace a run file whole: a temporary file (mode 0600, ending `.tmp`), then a rename."""
    path = Path(path)
    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=".write-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(data.encode("utf-8") if isinstance(data, str) else data)
        os.replace(tmp, path)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)


def lock_run(folder):
    """Hold `.lock` of a run folder until the returned file is closed, so two verbs never read and write it at once.
    None for a folder that is not a run, and where the standard library has no `fcntl`."""
    try:
        import fcntl
    except ImportError:
        return None
    folder = Path(
        folder
    ).expanduser()  # as `Run` reads it: `--run=~/...` stays unexpanded
    if not (folder / "state.json").is_file():
        return None
    fh = open(folder / ".lock", "a", encoding="utf-8")
    try:
        fcntl.flock(fh, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        sys.stderr.write("iterplan: waiting for another step on this run to finish\n")
        sys.stderr.flush()
        fcntl.flock(fh, fcntl.LOCK_EX)
    return fh


def save_state(run: Run, state: dict) -> None:
    write_file(run.p("state.json"), json.dumps(state, indent=2, sort_keys=True) + "\n")


def load_state(run: Run) -> dict:
    return json.loads(run.p("state.json").read_text(encoding="utf-8"))


def clear_from(run: Run, wave: int) -> None:
    """Mark wave `wave` and every later wave not ended (the approval goes with the waves it stood on)."""
    st = load_state(run)
    st["waves"] = {w: v for w, v in st["waves"].items() if int(w) < wave}
    if wave <= APPROVAL_WAVE:
        st["approval"] = None
    save_state(run, st)


def end_wave(run: Run, wave: int) -> None:
    """Mark wave `wave` ended and every later wave not ended."""
    clear_from(run, wave + 1)
    st = load_state(run)
    st["waves"][str(wave)] = "ended"
    save_state(run, st)


def set_approval(run: Run, approval_id: str) -> None:
    st = load_state(run)
    st["approval"] = approval_id
    save_state(run, st)


def ended_waves(run: Run) -> list[int]:
    return sorted(int(w) for w, v in load_state(run)["waves"].items() if v == "ended")


def next_wave(run: Run) -> int | None:
    """The wave a resume starts at: the first one not ended; None when every wave ended."""
    done = set(ended_waves(run))
    return next((w for w in WAVES if w not in done), None)


# ---------------------------------------------------------------- the plan code
def plan_code(run: Run) -> str:
    """First 12 hex characters of the sha256 of `apply-plan.tsv` plus `plan/map.json`: a changed plan has another code, so an
    approval given for the old one cannot authorize writes."""
    h = hashlib.sha256()
    for rel in ("apply-plan.tsv", "plan/map.json"):
        p = run.p(rel)
        h.update(
            rel.encode()
            + b"\0"
            + (p.read_bytes() if p.is_file() else b"absent")
            + b"\0"
        )
    return h.hexdigest()[:12]


# ---------------------------------------------------------------- the record log
def record_text(run: Run) -> str:
    p = run.p("record.md")
    return p.read_text(encoding="utf-8") if p.exists() else ""


def append_record(run: Run, line: str) -> None:
    with open(run.p("record.md"), "a", encoding="utf-8") as fh:
        fh.write(line.rstrip("\n") + "\n")


def ended(run: Run, wave: int) -> bool:
    return wave in ended_waves(run)
