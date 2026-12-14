"""Worker waves: the guard preflight, the pointer files, the wave-start snapshot and the wave-end check (design section 8).

A worker is the `iterplan-worker` agent. It fills one stub the driver wrote, with `Edit`, and a guard hook confines it. Before the
first pointer file of a worker wave the driver runs `preflight`, which writes nothing and says whether workers may run. Each worker
then gets its own pointer file in the fixed pointer folder; `end_check` closes the wave. Pointer files and bindings are the guard's
working state, outside the run folder.

The home folder comes from the HOME environment variable (as the guard's does), so a test can point it at a temporary home.
No person, repository or branch name is typed here.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
from pathlib import Path

from . import state, tables

WORKER_WAVES = (2, 3, 4, 9)
AGENT_FILE = "iterplan-worker.md"
GUARD_FILE = "iterplan-worker-guard.sh"
GUARD_TOOLS = {"Read", "Grep", "Glob", "Edit"}
# the front matter keys of the shipped agent file; any other key is refused
GUARD_KEYS = {"name", "description", "category", "tools", "model", "maxTurns", "hooks"}
# the hooks block of the shipped agent file, line by line (blank lines left out); a drift test compares it with the file
GUARD_HOOKS_BLOCK = [
    "hooks:",
    "  PreToolUse:",
    '    - matcher: "Read|Grep|Glob|Edit"',
    "      hooks:",
    "        - type: command",
    "          command: ~/.claude/hooks/iterplan-worker-guard.sh",
    "          onFailure: block",
]
# sha256 of the shipped guard script: an installed guard with any other bytes (a no-op hook, an older copy) is refused, because the
# wave start would record it as the trusted baseline; a drift test compares it with the shipped file
GUARD_SHA256 = "c0fc51ed4b96764a5ec961eee16a75eac60ae3b190bb5c846856b2f65a694778"
NEEDED_TOOLS = ("jq", "realpath", "find", "timeout")
FILL = re.compile(r"\{\{RF_PLACEHOLDER:[^{}]*\}\}|<!-- fill -->")
# run-folder paths the driver or the guard writes during a wave: never counted as foreign
DRIVER_OWN = ("record.md", "state.json", "run.lock", "workers.tsv")
DRIVER_OWN_DIRS = ("receipts", "guard", "backup", "tmp")
STUB_FIRST_LINE = "Status: incomplete"


def stalled(message: str) -> state.StateError:
    return state.StateError("E-ITER-WORKER-STALLED", message, 4)


def home_dir() -> Path:
    home = os.environ.get("HOME")
    if not home:
        raise stalled(
            "HOME is not set, so the installed guard and agent cannot be found"
        )
    return Path(home)


def pointer_dir(home: str | os.PathLike | None = None) -> Path:
    return (
        Path(home or home_dir())
        / ".local"
        / "state"
        / "superclaude"
        / "iteration-plan"
        / "pointers"
    )


# ---------------------------------------------------------------- the preflight
def _is_executable_file(path: Path) -> bool:
    try:
        return path.is_file() and bool(path.stat().st_mode & 0o111)
    except OSError:
        return False


def declares_guard(text: str) -> bool:
    """True when the front matter of an agent file lists exactly the four tools and declares the guard hook.

    The tools line must be exactly Read, Grep, Glob and Edit (a worker with a shell, or without Edit, is not held by the guard
    or cannot fill its stub), no key beyond `GUARD_KEYS` (so no `permissionMode`, `mcpServers` or `skills`) and none twice, and a
    `hooks` block equal line by line to `GUARD_HOOKS_BLOCK`.
    """
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return False
    try:
        end = next(i for i, line in enumerate(lines[1:], 1) if line.strip() == "---")
    except StopIteration:
        return False
    head = lines[1:end]
    key_lines = [
        (i, line.split(":", 1)[0].strip())
        for i, line in enumerate(head)
        if line and not line[0].isspace() and ":" in line and not line.startswith("#")
    ]
    names = [name for _i, name in key_lines]
    if not set(names) <= GUARD_KEYS or len(names) != len(set(names)):
        return False
    tools = [
        {t.strip() for t in line.split(":", 1)[1].split(",") if t.strip()}
        for line in head
        if line.startswith("tools:")
    ]
    if len(tools) != 1 or tools[0] != GUARD_TOOLS:
        return False
    starts = [i for i, name in key_lines if name == "hooks"]
    if len(starts) != 1:
        return False
    after = [i for i, _name in key_lines if i > starts[0]]
    block = head[starts[0] : after[0] if after else len(head)]
    return [line.rstrip() for line in block if line.strip()] == GUARD_HOOKS_BLOCK


def _plugin_copy(home: Path) -> bool:
    base = home / ".claude" / "plugins"
    if not base.is_dir():
        return False
    seen = 0
    for dirpath, _dirs, files in os.walk(base):
        seen += 1
        if seen > 20000:
            return False
        if AGENT_FILE in files and Path(dirpath).name == "agents":
            return True
    return False


def preflight(
    root: str | os.PathLike,
    home: str | os.PathLike | None = None,
    path: str | None = None,
) -> dict:
    """Whether workers may run, which copy of the agent would serve them, and the cause when they may not. Writes nothing.

    (a) the installed guard is an executable file; (b) jq, GNU realpath (one that accepts -m), find and timeout are on the PATH;
    (c) the copy Claude Code would use is the user-level agent file when the checkout has no project copy, or a project copy
    byte-identical to the user-level file or, in a checkout of this project, to the shipped source copy (a plugin-only copy, a
    project copy that differs from both and no copy are stops); (d) that copy declares the guard (`declares_guard`).
    Returns {"run": bool, "copy": "user" | "project" | "", "cause": None | str, "agent": str, "guard": str}.
    """
    home_p = Path(home) if home else home_dir()
    base = Path(root)
    user = home_p / ".claude" / "agents" / AGENT_FILE
    guard = home_p / ".claude" / "hooks" / GUARD_FILE
    project = base / ".claude" / "agents" / AGENT_FILE
    # in-checkout fallback only: the shipped source of the agent, present in a checkout of this project and absent elsewhere
    shipped = base / "src" / ("super" + "claude") / "agents" / AGENT_FILE

    def skip(cause: str) -> dict:
        return {
            "run": False,
            "copy": "",
            "cause": cause,
            "agent": "",
            "guard": str(guard),
        }

    if not _is_executable_file(guard):
        return skip(f"the guard script {guard} is not an executable file")
    try:
        guard_hash = state.sha256_file(guard)
    except OSError as exc:
        return skip(f"cannot read the guard script {guard}: {exc.strerror or exc}")
    if guard_hash != GUARD_SHA256:
        return skip(
            f"the installed guard script {guard} differs from the shipped guard (run `superclaude install` to refresh it)"
        )
    for tool in NEEDED_TOOLS:
        if shutil.which(tool, path=path) is None:
            return skip(
                f"{tool} is not on the PATH, so the guard would refuse every call"
            )
    try:
        ok = (
            subprocess.run(
                [shutil.which("realpath", path=path), "-m", "--", "/"],
                capture_output=True,
                timeout=10,
                check=False,
            ).returncode
            == 0
        )
    except (OSError, subprocess.TimeoutExpired):
        ok = False
    if not ok:
        return skip("realpath does not accept -m (GNU realpath is needed)")
    try:
        if project.is_file():
            data = project.read_bytes()
            if not any(
                other.is_file() and other.read_bytes() == data
                for other in (user, shipped)
            ):
                return skip(
                    "a project copy of the worker agent differs from the user-level file and from the shipped source and would be used"
                )
            chosen, copy = project, "project"
        elif user.is_file():
            chosen, copy = user, "user"
        elif _plugin_copy(home_p):
            return skip(
                "only a plugin copy of the worker agent exists; a plugin copy ignores the guard hook"
            )
        else:
            return skip("the worker agent is not installed as a user-level agent")
        if not declares_guard(chosen.read_text(encoding="utf-8", errors="replace")):
            return skip(
                "the worker agent copy does not list exactly the tools Read, Grep, Glob and Edit and declare the guard hook, and nothing more"
            )
    except OSError as exc:
        return skip(f"cannot read the worker agent copies: {exc.strerror or exc}")
    return {
        "run": True,
        "copy": copy,
        "cause": None,
        "agent": str(chosen),
        "guard": str(guard),
    }


# ---------------------------------------------------------------- the wave start
def _compared_files(run: state.Run) -> dict[str, str]:
    """{relative path: sha256} of every run-folder file the driver or an earlier stage wrote, minus the files recorded as the
    driver's own writes during a wave (record.md, state.json, receipts, workers.tsv, the guard logs, backups, the lock)."""
    out: dict[str, str] = {}
    for f in sorted(run.path.rglob("*")):
        if not f.is_file() or f.name.startswith(".tmp-"):
            continue
        rel = f.relative_to(run.path).as_posix()
        if rel in DRIVER_OWN or rel.split("/", 1)[0] in DRIVER_OWN_DIRS:
            continue
        out[rel] = state.sha256_file(f)
    return out


def _snapshots(st: dict) -> dict:
    return st.setdefault("wave_snapshots", {})


def start_wave(
    run: state.Run,
    wave: int,
    root: str | os.PathLike,
    config_path: str | os.PathLike,
    home: str | os.PathLike | None = None,
) -> dict:
    """Run the preflight and, once per wave, record the install-folder hashes and the snapshot of the driver-written files with a
    backup copy of each. A refusal stops the wave with E-ITER-WORKER-STALLED (exit 4) and starts no worker."""
    if wave not in WORKER_WAVES:
        raise state.StateError(
            "E-ITER-RUN-NOT-FOUND",
            f"wave {wave} is not a worker wave ({', '.join(map(str, WORKER_WAVES))})",
            2,
        )
    pre = preflight(root, home)
    if not pre["run"]:
        raise stalled(pre["cause"])
    st = state.load_state(run)
    if str(wave) in _snapshots(st):
        return pre
    state.check_install(
        run,
        state.install_hashes(state.SKILL_BASE, pre["agent"], pre["guard"], config_path),
    )
    state.record_install(
        run,
        state.install_hashes(state.SKILL_BASE, pre["agent"], pre["guard"], config_path),
    )
    files = _compared_files(run)
    backup = state.backup_before(run, "worker", sorted(files))
    st = state.load_state(run)
    _snapshots(st)[str(wave)] = {
        "files": files,
        "backup": backup.name,
        "agent": pre["agent"],
        "guard": pre["guard"],
        "config": str(config_path),
    }
    state.save_state(run, st)
    return pre


def _workers(run: state.Run) -> list[dict]:
    p = run.p("workers.tsv")
    return tables.read(p) if p.is_file() else []


def _save_workers(run: state.Run, rows: list[dict]) -> None:
    tables.write(run.p("workers.tsv"), rows)


def _rel(run: state.Run, path: str) -> str:
    """A path inside the run folder, as run-relative text; anything that leaves the folder is refused."""
    target = run.p(*Path(path).parts) if not os.path.isabs(path) else Path(path)
    real = Path(os.path.realpath(target))
    if real != run.path and run.path not in real.parents:
        raise state.StateError(
            "E-ITER-RUN-NOT-FOUND", f"{path} is outside the run folder", 2
        )
    return real.relative_to(run.path).as_posix()


def _remove_pointer(pointers: Path, pointer: Path) -> None:
    for f in (pointer, pointer.with_suffix(".binding")):
        if f.exists():
            f.unlink()


def register_worker(
    run: state.Run,
    wave: int,
    worker_id: str,
    prompt: str,
    stubs: list[str],
    inputs: list[str],
    session: str,
    started_at: str,
    home: str | os.PathLike | None = None,
) -> Path:
    """Write the worker's pointer file and record it in workers.tsv. A replacement (a stub that already has a worker) removes the
    previous pointer and binding of that stub, needs a new prompt file name, and is allowed once per stub."""
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,63}", worker_id or ""):
        raise state.StateError(
            "E-ITER-RUN-NOT-FOUND",
            "the worker id may hold only letters, digits, dot, underscore and hyphen",
            2,
        )
    if not stubs:
        raise state.StateError(
            "E-ITER-RUN-NOT-FOUND", "a worker needs at least one --stub", 2
        )
    st = state.load_state(run)
    snap = _snapshots(st).get(str(wave))
    if snap is None:
        raise stalled(f"wave {wave} has no start record: run the preflight first")
    prompt_rel = _rel(run, prompt)
    stub_rels = [_rel(run, s) for s in stubs]
    input_rels = [_rel(run, i) for i in inputs]
    for rel in stub_rels:
        if state.sha256_file(run.p(rel)) == "absent":
            raise state.StateError(
                "E-ITER-RUN-NOT-FOUND",
                f"the stub {rel} does not exist: the driver writes every stub first",
                2,
            )
        if rel not in snap["files"]:
            raise state.StateError(
                "E-ITER-RUN-NOT-FOUND",
                f"the stub {rel} was written after the wave started",
                2,
            )
        first = run.p(rel).read_text(encoding="utf-8").split("\n", 1)[0]
        if first != STUB_FIRST_LINE:
            raise state.StateError(
                "E-ITER-RUN-NOT-FOUND",
                f"the first line of {rel} is not '{STUB_FIRST_LINE}'",
                2,
            )
    pointers = pointer_dir(home)
    pointers.mkdir(parents=True, exist_ok=True)
    rows = _workers(run)
    ptr_path = pointers / f"{run.id}-{worker_id}.json"
    previous = [
        r
        for r in rows
        if r["stub"] in stub_rels
        and r["state"] in ("started", "filled", "replaced", "abandoned")
    ]
    # every refusal comes before anything is changed
    if ptr_path.exists() or any(r["worker_id"] == worker_id for r in rows):
        raise state.StateError(
            "E-ITER-RUN-NOT-FOUND",
            f"worker id {worker_id} already has a pointer file in this run",
            2,
        )
    if any(r["state"] == "replaced" for r in previous):
        raise stalled(
            f"a worker for {next(r['stub'] for r in previous if r['state'] == 'replaced')} was already replaced once: the wave stops"
        )
    used = snap.setdefault("prompts", {})
    if any(prompt_rel in used.get(rel, []) for rel in stub_rels):
        raise state.StateError(
            "E-ITER-RUN-NOT-FOUND",
            "a replacement worker needs its prompt written under a new file name",
            2,
        )
    # a replacement: the previous pointer and binding of the same stub are removed, the stub goes back to what the driver wrote
    if previous:
        old_ids = {r["worker_id"] for r in previous}
        for old in old_ids:
            _remove_pointer(pointers, pointers / f"{run.id}-{old}.json")
        for r in rows:
            if (
                r["stub"] in stub_rels
                and r["worker_id"] in old_ids
                and r["state"] in ("started", "filled")
            ):
                r["state"] = "replaced"
        backup = run.p("backup", snap["backup"])
        for rel in stub_rels:
            if (backup / rel).is_file():
                shutil.copy2(backup / rel, run.p(rel))
    for rel in stub_rels:
        used.setdefault(rel, []).append(prompt_rel)
    body = {
        "run_id": run.id,
        "worker_id": worker_id,
        "wave": wave,
        "run_dir": str(run.path),
        "prompt": prompt_rel,
        "inputs": input_rels,
        "stubs": stub_rels,
        "skill_base": str(state.SKILL_BASE),
        "started_at": started_at,
    }
    ptr_path.write_text(
        json.dumps(body, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    # the prompt (and any input) the driver wrote after the wave snapshot is a driver write, not a foreign one
    for rel in [prompt_rel, *input_rels]:
        if rel not in snap["files"] and state.sha256_file(run.p(rel)) != "absent":
            snap["files"][rel] = state.sha256_file(run.p(rel))
    state.save_state(run, st)
    for rel in stub_rels:
        rows.append(
            {
                "worker_id": worker_id,
                "wave": str(wave),
                "stub": rel,
                "session_id": session,
                "started_at": started_at,
                "state": "started",
            }
        )
    _save_workers(run, rows)
    return ptr_path


# ---------------------------------------------------------------- the filled-stub check
def matches_stub(original: str, filled: str, flipped_ok: bool = False) -> bool:
    """True when `filled` equals `original` outside the fill markers, each marker standing for any text. Every byte counts, the first
    line too: only the checker verb flips `Status: incomplete`, never a worker, so a worker's stub still carries it. `flipped_ok`
    (a job already recorded as filled) accepts `Status: complete` in place of it. A linear match: prefix, suffix, then each fixed
    piece in order."""
    if (
        flipped_ok
        and original.startswith(STUB_FIRST_LINE + "\n")
        and filled.startswith("Status: complete\n")
    ):
        filled = STUB_FIRST_LINE + filled[len("Status: complete") :]
    pieces = FILL.split(original)
    text = filled
    if len(pieces) == 1:
        return text == pieces[0]
    if (
        not text.startswith(pieces[0])
        or not text.endswith(pieces[-1])
        or len(text) < len(pieces[0]) + len(pieces[-1])
    ):
        return False
    pos, limit = len(pieces[0]), len(text) - len(pieces[-1])
    for piece in pieces[1:-1]:
        at = text.find(piece, pos, limit)
        if at < 0:
            return False
        pos = at + len(piece)
    return True


def end_check(
    run: state.Run,
    wave: int,
    config_path: str | os.PathLike | None = None,
    remove_pointers: bool = True,
    home: str | os.PathLike | None = None,
) -> dict:
    """The wave-end check of every worker of `wave`.

    Returns {"ok": bool, "filled": [stubs], "failed": [{"worker_id", "stub", "why"}], "restored": [paths], "foreign_new": [paths]}.
    Raises E-ITER-OVERWRITE-REFUSED (exit 4) when a driver-written file outside the stubs changed (it is restored from the backup),
    a new file appeared, or an install-folder hash differs; the wave then stops. A worker whose calls left no line in its guard log
    fails. Pointer files and bindings of the wave are removed once the check ran."""
    st = state.load_state(run)
    snap = _snapshots(st).get(str(wave))
    if snap is None:
        raise stalled(f"wave {wave} has no start record")
    rows = [
        r
        for r in _workers(run)
        if r["wave"] == str(wave) and r["state"] in ("started", "filled")
    ]
    own_stubs = {r["stub"] for r in rows}
    backup = run.p("backup", snap["backup"])
    result: dict = {
        "ok": True,
        "filled": [],
        "failed": [],
        "restored": [],
        "foreign_new": [],
    }
    # install-folder hashes: a difference stops the run
    if config_path is None:
        config_path = snap["config"]
    try:
        state.check_install(
            run,
            state.install_hashes(
                state.SKILL_BASE, snap["agent"], snap["guard"], config_path
            ),
        )
    except state.StateError:
        if remove_pointers:  # the run is stopped: nothing can clean up later, and a pointer is the guard's live authority
            state.remove_wave_pointers(pointer_dir(home), run.id, wave)
        raise
    # foreign changes: restore, then stop
    changed = [
        rel
        for rel, sha in snap["files"].items()
        if rel not in own_stubs and state.sha256_file(run.p(rel)) != sha
    ]
    now_files = _compared_files(run)
    new = sorted(rel for rel in now_files if rel not in snap["files"])
    for rel in changed:
        if (backup / rel).is_file():
            shutil.copy2(backup / rel, run.p(rel))
            result["restored"].append(rel)
    if changed or new:
        result["foreign_new"] = new
        state.append_record(
            run,
            f"STOP E-ITER-OVERWRITE-REFUSED: wave {wave}: changed outside its stubs: {', '.join(changed) or '-'}; new: {', '.join(new) or '-'}; "
            f"restored: {', '.join(result['restored']) or '-'}",
        )
        if remove_pointers:
            state.remove_wave_pointers(pointer_dir(home), run.id, wave)
        raise state.StateError(
            "E-ITER-OVERWRITE-REFUSED",
            f"wave {wave}: a file changed outside the workers' stubs: "
            + ", ".join(changed + new),
            4,
        )
    # every worker: guard log lines, then the stubs
    by_worker: dict[str, list[dict]] = {}
    for r in rows:
        by_worker.setdefault(r["worker_id"], []).append(r)
    for wid, wrows in by_worker.items():
        log = run.p("guard", f"{wid}.log")
        if (
            not log.is_file()
            or not log.read_text(encoding="utf-8", errors="replace").strip()
        ):
            for r in wrows:
                result["failed"].append(
                    {
                        "worker_id": wid,
                        "stub": r["stub"],
                        "why": "no line in the guard log: the guard hook did not run for this worker",
                    }
                )
            continue
        for r in wrows:
            original = (backup / r["stub"]).read_text(encoding="utf-8")
            filled = run.p(r["stub"]).read_text(encoding="utf-8")
            if FILL.search(filled):
                result["failed"].append(
                    {
                        "worker_id": wid,
                        "stub": r["stub"],
                        "why": "a fill marker is left: the job did not fill its stub",
                    }
                )
            elif not matches_stub(original, filled, flipped_ok=r["state"] == "filled"):
                result["failed"].append(
                    {
                        "worker_id": wid,
                        "stub": r["stub"],
                        "why": "text outside the fill markers changed",
                    }
                )
            else:
                result["filled"].append(r["stub"])
    done = set(result["filled"])
    allrows = _workers(run)
    for r in allrows:
        if r["wave"] == str(wave) and r["stub"] in done and r["state"] == "started":
            r["state"] = "filled"
    _save_workers(run, allrows)
    result["ok"] = not result["failed"]
    if remove_pointers:
        state.remove_wave_pointers(pointer_dir(home), run.id, wave)
    return result


def failed_jobs_stall(run: state.Run, failed: list[dict]) -> None:
    """A failed job is replaced once; a stub whose replacement also failed stops the wave with E-ITER-WORKER-STALLED."""
    rows = _workers(run)
    for f in failed:
        if any(r["stub"] == f["stub"] and r["state"] == "replaced" for r in rows):
            raise stalled(
                f"the replacement worker for {f['stub']} also failed: {f['why']}"
            )


def abandon_started(run: state.Run, home: str | os.PathLike | None = None) -> list[str]:
    """`worker --take-over`: every worker still `started` is abandoned, its pointer and binding removed and its stub put back to what
    the driver wrote, so the new session restarts those jobs."""
    st = state.load_state(run)
    rows = _workers(run)
    pointers = pointer_dir(home)
    restored = []
    for r in rows:
        if r["state"] != "started":
            continue
        snap = _snapshots(st).get(r["wave"])
        _remove_pointer(pointers, pointers / f"{run.id}-{r['worker_id']}.json")
        if snap and (run.p("backup", snap["backup"]) / r["stub"]).is_file():
            shutil.copy2(run.p("backup", snap["backup"]) / r["stub"], run.p(r["stub"]))
            restored.append(r["stub"])
        r["state"] = "abandoned"
    _save_workers(run, rows)
    return restored


def reset_wave(
    run: state.Run, wave: int, home: str | os.PathLike | None = None
) -> None:
    """A rebuilt wave starts over: its started workers are abandoned, its pointers and bindings removed and its start record dropped,
    so the next `start_wave` records the rewritten stubs. Rows stay in workers.tsv, so a worker id is never reused."""
    rows = _workers(run)
    for r in rows:
        if r["wave"] == str(wave) and r["state"] in ("started", "filled"):
            r["state"] = "abandoned"
    if rows:
        _save_workers(run, rows)
    state.remove_wave_pointers(pointer_dir(home), run.id, wave)
    st = state.load_state(run)
    _snapshots(st).pop(str(wave), None)
    state.save_state(run, st)


def worker_ids_for(run: state.Run, stub_rel: str) -> list[str]:
    """The worker ids that ever held a stub, in order (a rebuilt wave names its workers after them)."""
    seen: list[str] = []
    for r in _workers(run):
        if r["stub"] == stub_rel and r["worker_id"] not in seen:
            seen.append(r["worker_id"])
    return seen
