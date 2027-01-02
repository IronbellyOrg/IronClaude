"""The tick controller and the process-group worker (issue 1210, Stage 1).

``run_tick`` is the controller. It takes the tick lock, reads each tick module's state, marks a
leftover ``running`` as ``interrupted``, picks the due modules and, only when one is due, starts the
worker as a child in its own process group with the lock descriptor passed through ``pass_fds``. At
``TERM_AFTER_S`` it terminates the group, waits ``KILL_GRACE_S``, kills survivors and waits for a
limited time; a group still alive then gets a warning, and keeps the lock only while its processes
hold the passed descriptor. A tick that finds the lock held returns ``skipped_overlap`` and reads
nothing.

The worker (``main``, started as ``python -I -c <boot>`` so nothing in the scanned checkout can reach its
imports) runs every due module in
process through gather, ingest, process and output. It writes ``state.json`` with status ``running``
before module work and the final status after output, enforces its own monotonic deadline (it ends
its process group, so a killed controller cannot leave it or a module's child unbounded), and
forwards no module stdout. A kill writes nothing:
``running`` stays and the next tick records ``interrupted``. Nothing here starts a tick by itself.
"""

from __future__ import annotations

import argparse
import contextlib
import importlib
import os
import re
import signal
import site
import subprocess
import sys
import threading
import time
import uuid
from collections.abc import Callable, Mapping
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any

from superclaude.cli.dev_submodule import guard

from .clock import iso_utc, parse_time, utc_now
from .contract import ModuleContext, ModuleOutput, ModuleSpec
from .schedule import TickBusy, is_due, tick_lock
from .state import (
    ModuleState,
    finish_attempt,
    interrupt_leftover,
    module_state_path,
    read_module_state,
    root_key,
    start_attempt,
    state_base,
    write_module_state,
)

TERM_AFTER_S = (
    300.0  # the controller terminates the group at this age (tests shorten it)
)
KILL_GRACE_S = (
    5.0  # then waits this long before it kills what is left (tests shorten it)
)
WORKER_ENTRY = "superclaude.cli.engine.worker"
_TOKEN_OK = "abcdefghijklmnopqrstuvwxyz0123456789_"
WORKER_PATH_VAR = "SUPERCLAUDE_ENGINE_PATH"
WORKER_CWD = "/"  # the worker's working folder: never the scanned checkout (issue 1330)
# The worker runs in ``WORKER_CWD`` and starts as ``python -I -c <boot>``: -I still ignores every PYTHON*
# variable (PYTHONPATH, PYTHONHOME, PYTHONUSERBASE ...), the user site and the cwd, any of which could
# otherwise resolve inside the checkout (through an absolute value) before engine code loads. The caller's
# PYTHONPATH, resolved by ``_worker_env``, comes back through WORKER_PATH_VAR; the boot adds its absolute
# entries and runs ``main``.
_WORKER_BOOT = (
    "import os, sys; "
    f"sys.path[:0] = [p for p in os.environ.get({WORKER_PATH_VAR!r}, '').split(os.pathsep) if os.path.isabs(p)]; "
    "from superclaude.cli.engine.worker import main; sys.exit(main())"
)


@dataclass(frozen=True)
class TickResult:
    """What a tick did: ``status`` is ``skipped_overlap``, ``nothing_due`` or ``ran``."""

    status: str
    modules: tuple[dict[str, Any], ...] = ()
    worker_exit: int | None = None


def load_object(ref: str) -> Any:
    """``"package.module:attr"`` to the object; the attribute defaults to ``MODULE``."""
    module_name, _, attr = ref.partition(":")
    return getattr(importlib.import_module(module_name), attr or "MODULE")


def _token(value: object, default: str) -> str:
    """A module's reason as a bounded token; anything else (raw text) becomes ``default``."""
    if (
        isinstance(value, str)
        and 0 < len(value) <= 64
        and value[0].isalpha()
        and all(c in _TOKEN_OK for c in value)
    ):
        return value
    return default


def run_stages(module: Any, ctx: ModuleContext) -> ModuleOutput:
    """Gather, ingest, process, output in order."""
    raw = module.gather(ctx)
    return module.output(module.process(module.ingest(raw, ctx), ctx), ctx)


# --- the worker ---------------------------------------------------------------------------------------


def run_attempt(
    spec: ModuleSpec,
    module: Any,
    *,
    key: str,
    root: Path,
    state_home: str | os.PathLike | None,
    retry: bool,
    deadline_cap: float,
    clock: Callable[[], datetime] = utc_now,
    monotonic: Callable[[], float] = time.monotonic,
    upstream: Mapping[str, ModuleOutput] | None = None,
    outputs: dict[str, ModuleOutput] | None = None,
) -> ModuleState:
    """One attempt of one module; returns the final record it wrote.

    ``upstream`` is handed to the module as ``ctx.upstream``. When ``outputs`` is given and the attempt
    ends ``success`` or ``degraded``, the module's ``ModuleOutput`` is stored in it under the module's
    name, in worker memory only: a payload is never written to ``state.json``.

    ``running`` is written before module work. ``ok`` false, an exception, or an exception past the
    module's deadline gives ``failed``; ``ok`` true with a ``reason`` gives ``degraded`` (the reason
    is the ``reason_code``); otherwise ``success``. A module's stdout is discarded and its text never
    reaches ``reason_code``. An error that is not an ``Exception`` (a kill, ``SystemExit``) writes
    nothing, so ``running`` stays.
    """
    path = module_state_path(key, spec.name, state_home)
    previous, _ = read_module_state(path)
    started = clock()
    running = start_attempt(
        previous,
        module_id=spec.name,
        key=key,
        attempt_id=uuid.uuid4().hex,
        started_at=iso_utc(started),
        retry=retry,
    )
    write_module_state(path, running)
    deadline = min(monotonic() + spec.timeout_s, deadline_cap)
    ctx = ModuleContext(
        now=started,
        deadline=deadline,
        root=root,
        state_dir=path.parent,
        params={},
        upstream=dict(upstream or {}),
    )
    status: str
    reason: str | None
    try:
        with open(os.devnull, "w") as sink, contextlib.redirect_stdout(sink):
            out = run_stages(module, ctx)
        if not out.ok:
            status, reason = "failed", _token(out.reason, "not_ok")
        elif out.reason is not None:
            status, reason = "degraded", _token(out.reason, "degraded")
            if outputs is not None:
                outputs[spec.name] = out
        else:
            status, reason = "success", None
            if outputs is not None:
                outputs[spec.name] = out
    except Exception:
        status = "failed"
        reason = "deadline_exceeded" if monotonic() > deadline else "exception"
    final = finish_attempt(running, status, reason, clock())
    write_module_state(path, final)
    return final


def _expire() -> None:
    """The worker's own deadline: end the whole group, then this process.

    ``os._exit`` ends only this process, so a module's child (Orca, Git) would outlive it and the tick
    lock, which only the worker holds, would free while that child runs. The group is signalled only
    when this worker leads its own group (the controller starts it with ``start_new_session``), so a
    worker run from a test or a shell never signals its caller's group. A leader dies with the group
    (exit -9, and nobody reads it); any other worker exits 124.
    """
    if os.getpgrp() == os.getpid():
        with contextlib.suppress(OSError):
            os.killpg(os.getpgrp(), signal.SIGKILL)
    os._exit(124)


def main(argv: list[str] | None = None) -> int:
    """The worker entry: run every due module named on the command line."""
    with guard():
        return _run(argv)


def _run(argv: list[str] | None) -> int:
    parser = argparse.ArgumentParser(prog=WORKER_ENTRY)
    parser.add_argument("--root", required=True)
    parser.add_argument("--deadline-s", type=float, required=True)
    parser.add_argument("--state-home", default=None)
    parser.add_argument("--spec", action="append", default=None)
    parser.add_argument("--due", action="append", required=True)  # NAME:RETRY (0 or 1)
    args = parser.parse_args(argv)

    cap = time.monotonic() + args.deadline_s
    # Its own deadline: a killed controller cannot leave this process or its children unbounded.
    watchdog = threading.Timer(args.deadline_s, _expire)
    watchdog.daemon = True
    watchdog.start()

    from . import registry

    specs = {
        s.name: s for s in (load_object(r) for r in (args.spec or registry.MODULES))
    }
    root = Path(args.root)
    key = root_key(root)
    outputs: dict[
        str, ModuleOutput
    ] = {}  # worker memory only, never written to state.json
    for item in args.due:
        name, _, flag = item.partition(":")
        spec = specs[name]
        if any(need not in outputs for need in spec.needs):
            continue  # a need did not end success or degraded: this module's record stays as it was
        run_attempt(
            spec,
            load_object(spec.module),
            key=key,
            root=root,
            state_home=args.state_home,
            retry=flag == "1",
            deadline_cap=cap,
            upstream={need: outputs[need] for need in spec.needs},
            outputs=outputs,
        )
    return 0


# --- the controller -----------------------------------------------------------------------------------


def _group_alive(pgid: int) -> bool:
    try:
        os.killpg(pgid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    return True


def _signal_group(pgid: int, sig: int) -> None:
    # a refused signal is not an error here: end_group reports the group that survives it
    with contextlib.suppress(ProcessLookupError, PermissionError):
        os.killpg(pgid, sig)


def end_group(proc: subprocess.Popen, term_after_s: float, grace_s: float) -> bool:
    """Wait for the worker; at ``term_after_s`` terminate its group, then kill what is left.

    Returns True when no process of the group is left, so the caller can keep the lock until then,
    and False when the worker or a group member outlives the last grace period.
    """
    pgid = proc.pid
    try:
        proc.wait(timeout=term_after_s)
    except subprocess.TimeoutExpired:
        _signal_group(pgid, signal.SIGTERM)
        try:
            proc.wait(timeout=grace_s)
        except subprocess.TimeoutExpired:
            _signal_group(pgid, signal.SIGKILL)
            try:
                proc.wait(timeout=grace_s)
            except subprocess.TimeoutExpired:
                return False
    stop = time.monotonic() + grace_s
    while _group_alive(pgid) and time.monotonic() < stop:
        time.sleep(0.02)
    if _group_alive(pgid):
        _signal_group(pgid, signal.SIGKILL)
        stop = time.monotonic() + grace_s
        while _group_alive(pgid) and time.monotonic() < stop:
            time.sleep(0.02)
    return not _group_alive(pgid)


def worker_argv(
    root: Path,
    due: list[tuple[str, bool]],
    *,
    deadline_s: float,
    state_home: str | os.PathLike | None = None,
    refs: list[str] | None = None,
) -> list[str]:
    """The command line of the worker: ``python -I -c <boot> ...``; ``_WORKER_BOOT`` runs ``main``."""
    argv = [sys.executable, "-I", "-c", _WORKER_BOOT, "--root", str(root)]
    argv += ["--deadline-s", str(deadline_s)]
    if state_home is not None:
        argv += ["--state-home", str(state_home)]
    for ref in refs or []:
        argv += ["--spec", ref]
    for name, retry in due:
        argv += ["--due", f"{name}:{int(retry)}"]
    return argv


def _summary(spec: ModuleSpec, path: Path) -> dict[str, Any]:
    state, problem = read_module_state(path)
    if state is None:
        return {
            "name": spec.name,
            "status": None,
            "reason_code": None,
            "duration_s": None,
        }
    start, end = parse_time(state.started_at), parse_time(state.finished_at or "")
    seconds = (end - start).total_seconds() if start and end else None
    return {
        "name": spec.name,
        "status": state.status,
        "reason_code": state.reason_code,
        "duration_s": seconds,
    }


def plan_tick(
    specs: list[ModuleSpec],
    key: str,
    state_home: str | os.PathLike | None,
    stamp: datetime,
    *,
    only: str | None = None,
) -> list[tuple[ModuleSpec, bool]]:
    """Read each tick module's state, mark a leftover ``running`` as ``interrupted``, pick the due.

    Call it only while the tick lock is held: it writes the ``interrupted`` rewrite. Returns
    ``(spec, retry)`` for each due module; ``retry`` is True when the ``retry`` clause alone made it
    due. An unreadable state counts as absent (due) and never stops another module.

    A module with ``needs`` is due exactly when every one of its needs is due in this tick (its own
    cadence and retry rules are not used) and is never a retry. ``only`` keeps that module and the
    modules it needs, directly or through other needs; a need's own ``only`` run excludes its
    dependents, so ``--module <need>`` runs the need alone.
    """
    wanted = _with_needs(specs, only)
    due: list[tuple[ModuleSpec, bool]] = []
    due_names: set[str] = set()
    for spec in specs:
        if spec.trigger != "engine-tick" or (
            wanted is not None and spec.name not in wanted
        ):
            continue
        path = module_state_path(key, spec.name, state_home)
        state, _problem = read_module_state(path)
        fixed = interrupt_leftover(state, stamp)
        if fixed is not state and fixed is not None:
            write_module_state(path, fixed)
        if spec.needs:
            if all(need in due_names for need in spec.needs):
                due.append((spec, False))
                due_names.add(spec.name)
            continue
        clause = is_due(spec, fixed, stamp)
        if clause is not None:
            due.append((spec, clause == "retry"))
            due_names.add(spec.name)
    return due


def _with_needs(specs: list[ModuleSpec], only: str | None) -> set[str] | None:
    """The names ``--module only`` keeps: ``only`` and everything it needs; None when ``only`` is None."""
    if only is None:
        return None
    by_name = {s.name: s for s in specs}
    keep: set[str] = set()
    todo = [only]
    while todo:
        name = todo.pop()
        if name in keep or name not in by_name:
            continue
        keep.add(name)
        todo.extend(by_name[name].needs)
    return keep


# the variables with which the sweep binds to the Run of the terminal that started it
ORCA_IDENTITY = ("ORCA_AGENT_SESSION_ID", "ORCA_TERMINAL_HANDLE")


def _worker_env(
    env: dict[str, str] | None, root: str | os.PathLike | None = None
) -> dict[str, str]:
    """A copy of ``env`` (or of ``os.environ`` for ``None``) for the worker: ``PYTHONPATH`` carried, ``PATH`` and ``ORCA_CLI_COMMAND`` kept out of ``root``.

    The worker runs under ``python -I``, which ignores ``PYTHONPATH``; its boot reads ``WORKER_PATH_VAR``
    instead (and ``-I`` also drops the user site, so the controller's own is carried the same way). Meaning:
    a relative entry keeps the caller's meaning, so it is resolved here against the controller's cwd (the
    worker's own folder is ``WORKER_CWD``): empty elements are dropped, and a resolved entry that holds the
    path separator is dropped (it would split in two). ``WORKER_PATH_VAR`` is always set, to an empty string
    when there is nothing to carry, so a value inherited from the caller's shell is never trusted. The
    argument is never changed.
    """
    out = dict(os.environ if env is None else env)
    carried = [_absolute_entries(out.get("PYTHONPATH", "")), _user_site(root)]
    out[WORKER_PATH_VAR] = os.pathsep.join(p for p in carried if p)
    # The worker's own children (Git, Orca) are found through PATH. Meaning: a relative PATH entry or
    # ORCA_CLI_COMMAND keeps the caller's meaning, so it is resolved here against the controller's cwd.
    # Safety: the worker's folder is not the checkout, but that does not stop an absolute path into it, so
    # every PATH entry (relative or absolute) that then lies at or under ``root`` is dropped, as is an
    # ORCA_CLI_COMMAND path under it (the sweep's default ``orca-ide`` is then looked up). A bare command
    # name still goes through the filtered PATH.
    # With nothing left the default path is used, filtered the same way (a root of ``/`` holds ``/bin``);
    # with still nothing, PATH names one entry that is no directory, since an empty PATH means the cwd.
    out["PATH"] = (
        _absolute_entries(out.get("PATH", ""), outside=root)
        or _absolute_entries(os.defpath, outside=root)
        or os.devnull
    )
    orca = out.get("ORCA_CLI_COMMAND")
    if orca and os.sep in orca:
        orca = os.path.abspath(orca)
        if _inside(orca, root):
            del out["ORCA_CLI_COMMAND"]
        else:
            out["ORCA_CLI_COMMAND"] = orca
    _clean_loader_vars(out, root)
    # Node (the Orca launcher) loads the files named by NODE_OPTIONS (``--require=./x.js``) before it reads
    # its argv; an absolute file inside the checkout would still load whatever the working folder is, and
    # nothing the worker needs is carried in it.
    out.pop("NODE_OPTIONS", None)
    # A hand tick inside an Orca terminal must scan what a cron tick (no identity) scans: the sweep binds
    # to the Run of the terminal named by these variables.
    for name in ORCA_IDENTITY:
        out.pop(name, None)
    for name in _CWD_RELATIVE_VARS:
        value = out.get(name)
        if value and (name == "XDG_STATE_HOME" or not value.startswith("~")):
            out[name] = os.path.abspath(value)
    return out


# The dynamic loader reads these before any Python code runs. Meaning: a relative entry keeps the caller's
# meaning, so it is made absolute against the controller's cwd. Safety: an entry inside the checkout is
# dropped, because the worker's folder does not stop an absolute path into it. Directory lists split at
# the path separator; library lists also at blanks, and a library given as a bare name is searched in the
# loader's own directories.
_LOADER_DIR_VARS = (
    "LD_LIBRARY_PATH",
    "LD_ORIGIN_PATH",
    "GCONV_PATH",  # glibc loads its iconv modules (shared objects) from here
    "LOCPATH",
    "DYLD_LIBRARY_PATH",
    "DYLD_FALLBACK_LIBRARY_PATH",
    "DYLD_FRAMEWORK_PATH",
    "DYLD_FALLBACK_FRAMEWORK_PATH",
)
_LOADER_LIB_VARS = ("LD_PRELOAD", "LD_AUDIT", "DYLD_INSERT_LIBRARIES")
# The state home and the two ledger paths are read by the worker, which has another cwd than the
# controller: a relative value is made absolute here. A ledger value that starts with ``~`` is left to
# the worker, which expands it with its own HOME. The names are literals: engine/ may not import sweep
# or asks (tests/engine/test_import_boundaries.py).
_CWD_RELATIVE_VARS = ("XDG_STATE_HOME", "SUPERCLAUDE_RUN_LEDGER", "SUPERCLAUDE_ASK_LEDGER")  # fmt: skip


def _clean_loader_vars(out: dict[str, str], root: str | os.PathLike | None) -> None:
    """Make the loader variables of ``out`` absolute against the controller's cwd and drop what is in ``root``.

    A variable left with no entry is removed.
    """
    # An entry with ``$`` (``$ORIGIN``, ``${ORIGIN}``, ``$LIB``, ``$PLATFORM``) is expanded by the loader
    # only after this check, so it is dropped before the path is resolved.
    for name in _LOADER_DIR_VARS:
        if name in out:
            # glibc splits only LD_LIBRARY_PATH at ``;`` as well as ``:``; the others split at ``:`` alone
            sep = r"[:;]" if name == "LD_LIBRARY_PATH" else ":"
            entries = [e for e in re.split(sep, out[name]) if "$" not in e]
            out[name] = _absolute_entries(os.pathsep.join(entries), outside=root)
    for name in _LOADER_LIB_VARS:
        if name in out:
            # a ``;`` is part of a library path here, not a separator
            tokens = [t for t in re.split(r"[:\s]+", out[name]) if t and "$" not in t]
            paths = [os.path.abspath(t) if os.sep in t else t for t in tokens]
            kept = [p for p in paths if os.sep not in p or not _inside(p, root)]
            out[name] = os.pathsep.join(kept)
    for name in _LOADER_DIR_VARS + _LOADER_LIB_VARS:
        if name in out and not out[name]:
            del out[name]


def _user_site(root: str | os.PathLike | None = None) -> str:
    """The controller's own user site directory (``pip install --user``), which ``python -I`` leaves out.

    The controller imported SuperClaude through it, so the worker may too. Empty when the controller
    runs without a user site, the directory is not there, or it lies inside ``root`` (a
    ``PYTHONUSERBASE`` that points into the scanned checkout would put its code before the engine's).
    """
    if not site.ENABLE_USER_SITE:
        return ""
    path = site.getusersitepackages()
    ok = os.path.isabs(path) and os.pathsep not in path and os.path.isdir(path)
    return path if ok and not _inside(path, root) else ""


def _inside(path: str, root: str | os.PathLike | None) -> bool:
    """True when ``path`` (symlinks followed) is ``root`` or lies under it."""
    return root is not None and Path(os.path.realpath(path)).is_relative_to(
        os.path.realpath(root)
    )


def _absolute_entries(value: str, outside: str | os.PathLike | None = None) -> str:
    """The non-empty entries of a path list made absolute.

    An entry that holds the path separator is dropped (it would split in two), and so is one inside
    ``outside`` when that is given.
    """
    parts = (os.path.abspath(p) for p in value.split(os.pathsep) if p)
    return os.pathsep.join(
        p for p in parts if os.pathsep not in p and not _inside(p, outside)
    )


class UntrustedCwd(ValueError):
    """``WORKER_CWD`` cannot be the worker's folder; the message is one fixed token, never a path."""


def worker_cwd(root: str | os.PathLike) -> str:
    """``WORKER_CWD``, or ``UntrustedCwd`` when ``root`` holds it or its owner or mode is wrong (one ``stat``)."""
    if _inside(WORKER_CWD, root):
        raise UntrustedCwd("root_holds_cwd")
    top = os.stat(WORKER_CWD)
    if top.st_uid not in (0, os.geteuid()):
        raise UntrustedCwd("cwd_not_owned")
    if top.st_mode & 0o022:
        raise UntrustedCwd("cwd_group_or_other_writable")
    return WORKER_CWD


def run_tick(
    root: str | os.PathLike,
    *,
    specs: list[ModuleSpec] | None = None,
    refs: list[str] | None = None,
    only: str | None = None,
    state_home: str | os.PathLike | None = None,
    now: Callable[[], datetime] = utc_now,
    env: dict[str, str] | None = None,
    term_after_s: float | None = None,
    kill_grace_s: float | None = None,
) -> TickResult:
    """One tick of the checkout at ``root``; never waits for the lock.

    ``specs`` and ``refs`` default to the registry (``refs`` is what the worker is told to load);
    ``only`` restricts the tick to one module. The caller prints the result.
    """
    term = TERM_AFTER_S if term_after_s is None else term_after_s
    grace = KILL_GRACE_S if kill_grace_s is None else kill_grace_s
    resolved = Path(root).resolve()
    key = root_key(resolved)
    cwd = worker_cwd(resolved)
    # one absolute value for the lock, the plan and the worker
    state_home = state_base(state_home)
    try:
        with tick_lock(key, state_home) as lock_fd:
            if specs is None:
                from . import registry

                specs = list(registry.modules())
            due = plan_tick(specs, key, state_home, now(), only=only)
            if not due:
                return TickResult("nothing_due")
            argv = worker_argv(
                resolved,
                [(s.name, retry) for s, retry in due],
                deadline_s=term + grace,
                state_home=state_home,
                refs=refs,
            )
            proc = subprocess.Popen(
                argv,
                cwd=cwd,
                env=_worker_env(env, resolved),
                stdin=subprocess.DEVNULL,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                start_new_session=True,  # its own process group
                pass_fds=(lock_fd,),  # the lock outlives a killed controller
            )
            if not end_group(proc, term, grace):
                print(
                    f"[engine tick] warning: worker process group {proc.pid} is still alive",
                    file=sys.stderr,
                )
            modules = tuple(
                _summary(spec, module_state_path(key, spec.name, state_home))
                for spec, _retry in due
            )
            return TickResult("ran", modules, proc.returncode)
    except TickBusy:
        return TickResult("skipped_overlap")


if __name__ == "__main__":
    sys.exit(main())
