"""The study supervisor: lock, run state, one call with retries, completion records (LIVE layer).

Split out of `runner.py` (the entry module). No CORE module imports this file.

Requirements: FR-A-050 to FR-A-053, FR-A-100 to FR-A-105 (attribution, durability, retry), M33
(advisory `flock`).

One `Supervisor` owns one study folder (the private root):

- an advisory `flock` on `supervisor.lock`, released by the operating system at process death,
  so a killed supervisor leaves no stale lock and a second supervisor exits 1 (`E-LOCKED`);
- `run-state.json` (format owned by `calls.py`), written atomically after every change;
- `Unit`: one model call (an arm call, a panel seat or chair, a judge call, a calibration
  call) with its folders. `run_unit` runs it: at most `slots` calls at once, each with its
  own proxy; every attempt in its own exclusive folder `<eval>/attempt-<n>/`; retries of an
  infrastructure-fault INVALID call after 60 s and 300 s with identical inputs; an attempt's
  completion record `attempt-<n>/complete.json` is the last file written; the unit's own
  completion record (`eval/complete.json`, or `verdict.json` for a judge call) follows.

A reply that arrived (`stdout.jsonl` exists) without a committed completion record is
`interrupted`: it is listed, blocks scoring and is never launched again.
"""

from __future__ import annotations

import fcntl
import json
import os
import queue
import re
import shutil
import signal
import sys
import threading
import time
from collections.abc import Callable, Iterable
from concurrent.futures import CancelledError, Future, ThreadPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, NamedTuple

from superclaude.cli.review.decide.eval import calls, evidence
from superclaude.cli.review.decide.eval.runner_env import (
    CALL_TIMEOUT_S,
    ISOLATION_ARGS,
    RETRY_DELAYS,
    Deps,
    DuplicateDispatch,
    InputChanged,
    InputGuard,
    ResumeMismatch,
    RunnerError,
    SupervisorLocked,
    atomic_write,
    build_call_env,
    gateway_credentials,
    redact,
    secret_values,
    settings_file,
    sha256_bytes,
    sha256_file,
    write_json_atomic,
)

LOCK_FILE = "supervisor.lock"
COMPLETE_SCHEMA = "decide-eval-complete/1"
ATTEMPT_SCHEMA = "decide-eval-attempt/1"
MAX_ATTEMPTS = 1 + len(RETRY_DELAYS)
_ATTEMPT_RE = re.compile(r"attempt-(\d+)$")
_SAFE = re.compile(r"[^A-Za-z0-9._-]")


PROXY_SCRIPT_NAME = "local-gateway-alias-proxy.py"


def _proxy_log_of(pid_dir: Path) -> str | None:
    """`GW_PROXY_LOGFILE` of a running proxy process (found by its script name), else None."""
    try:
        argv = (pid_dir / "cmdline").read_bytes().split(b"\0")
        if not any(a.endswith(PROXY_SCRIPT_NAME.encode()) for a in argv):
            return None
        for item in (pid_dir / "environ").read_bytes().split(b"\0"):
            if item.startswith(b"GW_PROXY_LOGFILE="):
                return item.split(b"=", 1)[1].decode("utf-8", "replace")
    except OSError:  # gone, or another user's process
        return None
    return None


def _alive(pid_dir: Path) -> bool:
    try:
        return (pid_dir / "stat").read_text().rsplit(")", 1)[1].split()[0] != "Z"
    except (OSError, IndexError):
        return False


def reap_orphan_proxies(
    private: Path, *, proc: Path = Path("/proc"), grace_s: float = 5.0
) -> int:
    """Stop every proxy process whose log file lies under `private`; returns how many.

    Call it only with the study lock held: such a process then belongs to a supervisor that
    died (a SIGKILL leaves its proxies running, each holding its slot's port, and the next
    run's proxy would answer on the old process and write the old log). Linux only (`proc`);
    without `/proc` nothing is found."""
    root = private.absolute()
    mine = str(os.getpid())
    found: list[Path] = []
    try:
        folders = [p for p in proc.iterdir() if p.name.isdigit() and p.name != mine]
    except OSError:
        return 0
    for folder in folders:
        log = _proxy_log_of(folder)
        if log and Path(log).absolute().is_relative_to(root):
            found.append(folder)
    for folder in found:
        try:
            os.kill(int(folder.name), signal.SIGTERM)
        except OSError:
            continue
    deadline = time.monotonic() + grace_s
    while time.monotonic() < deadline and any(_alive(f) for f in found):
        time.sleep(0.05)
    for folder in found:
        if _alive(folder):
            try:
                os.kill(int(folder.name), signal.SIGKILL)
            except OSError:
                pass
    return len(found)


class UnitKey(NamedTuple):
    arm_id: str
    case_id: str
    repeat: int
    unit: str


def _is_secondary(exc: BaseException) -> bool:
    """A call that did not run (cancelled) or stopped because another one failed."""
    return isinstance(exc, CancelledError) or getattr(exc, "code", None) == "E-STOPPED"


def call_prefix(key: UnitKey) -> str:
    """`<arm>-<case>-r<i>-<unit>`, safe as a folder name."""
    return _SAFE.sub("_", f"{key.arm_id}-{key.case_id}-r{key.repeat}-{key.unit}")


@dataclass
class Unit:
    """One model call and its folders.

    Arm layout: `base` holds `out/` and `eval/`; completion record `eval/complete.json`.
    Judge layout: `base` is the one folder; completion record `verdict.json`.
    `inputs` are files written once, relative to `base` (a retry must find the same bytes).
    `finish(sup, unit, reply, valid)` writes the layout-specific outputs and returns the
    extra fields of the completion record; it must be safe to call twice.
    """

    key: UnitKey
    role: str
    config: str
    arm_kind: str
    model: str  # the requested id
    launch: str  # the `--model` id
    effort: str
    prompt: str
    run_id: str
    base: Path
    eval_dir: Path
    models_path: Path
    completion: Path
    inputs: dict[str, str]
    finish: Callable[[Supervisor, Unit, str | None, bool], dict[str, Any]]
    layout: str = "arm"

    @property
    def prefix(self) -> str:
        return call_prefix(self.key)

    def call_id(self, attempt: int) -> str:
        return f"{self.prefix}-a{attempt}"


@dataclass
class Outcome:
    state: str  # "valid", "invalid" or "interrupted"
    failed: bool = False  # a VALID call whose result row failed
    cause: str | None = None
    reply: str | None = None
    record: dict[str, Any] = field(default_factory=dict)

    @property
    def valid(self) -> bool:
        return self.state == "valid"


class Supervisor:
    """See the module docstring."""

    def __init__(
        self,
        private: Path,
        *,
        study_id: str,
        freeze_root: str,
        deps: Deps,
        upstream: str,
        proxy_script: Path | None = None,
        slots: int = 3,
        bare: bool = False,
        guard: InputGuard | None = None,
        echo: bool = True,
    ) -> None:
        self.private = private
        self.study_id = study_id
        self.freeze_root = freeze_root
        self.deps = deps
        self.upstream = upstream
        self.proxy_script = proxy_script
        self.slot_count = max(1, min(int(slots), 3))
        self.bare = bare
        self.guard = guard or InputGuard()
        self.echo = echo
        self.slots: queue.Queue[int] = queue.Queue()
        for n in range(1, self.slot_count + 1):
            self.slots.put(n)
        self.abort = threading.Event()
        self._active: set[str] = set()
        self.interrupted: list[str] = []
        self.state: dict[str, Any] = {}
        self._fd: int | None = None
        self._state_lock = threading.Lock()
        self._log_lock = threading.Lock()
        settings = deps.settings_path or settings_file(deps.environ)
        self.gateway = gateway_credentials(deps.environ, settings)
        self.secrets = secret_values(deps.environ, self.gateway)

    # ------------------------------------------------------------ lock and state

    def acquire(self) -> None:
        """Take the study lock (`E-LOCKED` when another supervisor holds it) and load the state."""
        self.private.mkdir(parents=True, exist_ok=True)
        fd = os.open(self.private / LOCK_FILE, os.O_RDWR | os.O_CREAT, 0o600)
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError as exc:
            os.close(fd)
            raise SupervisorLocked(
                "another supervisor holds this study's lock"
            ) from exc
        self._fd = fd
        os.ftruncate(fd, 0)
        os.write(fd, f"{os.getpid()}\n".encode())
        shutil.rmtree(self.private / "scratch", ignore_errors=True)
        path = self.private / calls.RUN_STATE_FILE
        if path.exists():
            try:
                state = calls.read_run_state(path)
            except calls.CallsError as exc:
                raise RunnerError(str(exc), exc.code) from exc
            if state["freeze_root"] != self.freeze_root:
                raise RunnerError(
                    f"{calls.RUN_STATE_FILE} has another freeze_root", "E-FREEZE-ROOT"
                )
        else:
            state = calls.new_run_state(self.study_id, self.freeze_root)
        self.state = state
        self._write_state()
        stopped = reap_orphan_proxies(self.private)
        if stopped:
            self.departure(
                f"{stopped} proxy process(es) left by an earlier supervisor were stopped at start"
            )

    def close(self) -> None:
        if self._fd is not None:
            try:
                fcntl.flock(self._fd, fcntl.LOCK_UN)
            finally:
                os.close(self._fd)
                self._fd = None
        shutil.rmtree(self.private / "scratch", ignore_errors=True)

    def __enter__(self) -> Supervisor:
        self.acquire()
        return self

    def __exit__(self, *exc: object) -> None:
        self.close()

    def _write_state(self) -> None:
        calls.write_run_state(self.private / calls.RUN_STATE_FILE, self.state)

    def _entry(self, key: UnitKey, attempt: int, state: str) -> dict[str, Any]:
        return {
            "call_id": f"{call_prefix(key)}-a{attempt}",
            "arm_id": key.arm_id,
            "case_id": key.case_id,
            "repeat": key.repeat,
            "unit": key.unit,
            "attempt": attempt,
            "state": state,
            "updated_at": self.deps.stamp(),
        }

    def set_state(self, key: UnitKey, attempt: int, state: str) -> None:
        with self._state_lock:
            calls.record_call(self.state, self._entry(key, attempt, state))
            self._write_state()

    def plan(self, keys: Iterable[UnitKey]) -> None:
        """Add a `pending` first attempt for every unit that has no entry (FR-A-105)."""
        with self._state_lock:
            known = {
                UnitKey(e["arm_id"], e["case_id"], e["repeat"], e["unit"])
                for e in self.state["calls"]
            }
            for key in keys:
                if key not in known:
                    calls.record_call(self.state, self._entry(key, 1, "pending"))
            self._write_state()

    def snapshot(self) -> dict[str, Any]:
        """A consistent copy of the run state."""
        with self._state_lock:
            return json.loads(json.dumps(self.state))

    def entries_of(self, key: UnitKey) -> list[dict[str, Any]]:
        with self._state_lock:
            return [
                e
                for e in self.state["calls"]
                if (e["arm_id"], e["case_id"], e["repeat"], e["unit"]) == tuple(key)
            ]

    def close_pending(self, arm_id: str) -> int:
        """Mark every still-pending unit of a stopped arm `complete-invalid`."""
        with self._state_lock:
            todo = [
                e
                for e in self.state["calls"]
                if e["arm_id"] == arm_id and e["state"] == "pending"
            ]
            for entry in todo:
                entry["state"] = "complete-invalid"
                entry["updated_at"] = self.deps.stamp()
            self._write_state()
        return len(todo)

    # ------------------------------------------------------------ logs

    def log(self, message: str) -> None:
        line = redact(f"{self.deps.stamp()} {message}", self.secrets)
        with self._log_lock:
            with open(self.private / "run.log", "a", encoding="utf-8") as handle:
                handle.write(line + "\n")
        if self.echo:
            print(line, file=sys.stderr)

    def departure(self, message: str) -> None:
        """FR-A-104: one line per deviation, with the time and the reason."""
        line = redact(f"- {self.deps.stamp()}: {message}", self.secrets)
        with self._log_lock:
            with open(self.private / "departures.md", "a", encoding="utf-8") as handle:
                handle.write(line + "\n")

    # ------------------------------------------------------------ completion records

    def verified(self, path: Path, base: Path, label: str) -> dict[str, Any]:
        """A completion record whose `freeze_root` and output hashes match the files under
        `base`; anything else is `E-RESUME-MISMATCH` (a call is never silently run again)."""
        try:
            rec = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            raise ResumeMismatch(f"{path.name} of {label} is unreadable") from exc
        if not isinstance(rec, dict) or rec.get("freeze_root") != self.freeze_root:
            raise ResumeMismatch(f"{path.name} of {label} has another freeze_root")
        for rel, digest in (rec.get("outputs") or {}).items():
            target = base / rel
            if not target.is_file() or sha256_file(target) != digest:
                raise ResumeMismatch(
                    f"{rel} of {label} does not match its completion record"
                )
        return rec

    def _verified(self, path: Path, unit: Unit) -> dict[str, Any]:
        return self.verified(path, unit.base, unit.prefix)

    def drop(self, key: UnitKey) -> None:
        """Remove the entries of a unit that will never run (a chair after a failed seat)."""
        with self._state_lock:
            self.state["calls"] = [
                e
                for e in self.state["calls"]
                if (e["arm_id"], e["case_id"], e["repeat"], e["unit"]) != tuple(key)
            ]
            self._write_state()

    def _outputs(self, unit: Unit, folder: Path | None = None) -> dict[str, str]:
        """sha256 of the files of a unit (or of one attempt folder), keyed relative to `base`."""
        if folder is not None:
            roots = [folder]
        elif unit.layout == "arm":
            roots = [unit.base / "out", unit.eval_dir]
        else:
            roots = [unit.base]
        skip = {unit.completion, unit.eval_dir / "timing.json"}
        found: dict[str, str] = {}
        for root in roots:
            for path in sorted(root.rglob("*")):
                if (
                    path.is_file()
                    and path not in skip
                    and not path.name.endswith(".tmp")
                ):
                    if folder is not None and path.name == "complete.json":
                        continue
                    found[path.relative_to(unit.base).as_posix()] = sha256_file(path)
        return found

    def _reply_of(self, unit: Unit, attempt: int) -> str | None:
        path = unit.eval_dir / f"attempt-{attempt}" / "raw-reply.txt"
        try:
            return path.read_text(encoding="utf-8")
        except OSError:
            return None

    def _outcome(self, unit: Unit, rec: dict[str, Any]) -> Outcome:
        return Outcome(
            "valid" if rec["valid"] else "invalid",
            failed=bool(rec.get("failed")),
            cause=rec.get("cause"),
            reply=self._reply_of(unit, int(rec["attempt"])),
            record=rec,
        )

    # ------------------------------------------------------------ one unit

    def run_unit(self, unit: Unit) -> Outcome:
        """Run one unit to its completion record, or return what is already there.

        A unit that is already running in this supervisor is refused (`E-DUPLICATE-CALL`)."""
        with self._state_lock:
            if unit.prefix in self._active:
                raise DuplicateDispatch(f"{unit.prefix} is already running")
            self._active.add(unit.prefix)
        try:
            return self._run_unit(unit)
        finally:
            with self._state_lock:
                self._active.discard(unit.prefix)

    def _run_unit(self, unit: Unit) -> Outcome:
        if unit.completion.is_file():
            # A finished call is never relaunched, but it is not accepted for inputs it never saw.
            self._check_inputs(unit)
            rec = self._verified(unit.completion, unit)
            self._sync(unit, rec)
            return self._outcome(unit, rec)
        dirs = sorted(
            (int(m[1]), p)
            for p in unit.eval_dir.glob("attempt-*")
            if p.is_dir() and (m := _ATTEMPT_RE.search(p.name))
        )
        committed = []
        open_dirs = []
        for n, path in dirs:
            if (path / "complete.json").is_file():
                committed.append((n, self._verified(path / "complete.json", unit)))
            else:
                open_dirs.append((n, path))
        for n, path in open_dirs:
            self.set_state(unit.key, n, "interrupted")
            # A killed supervisor never renames `stdout.jsonl.part`, so a reply that arrived
            # sits there: a non-empty partial stream counts as an arrived reply (the safe side).
            part = path / "stdout.jsonl.part"
            if (path / "stdout.jsonl").exists() or (
                part.is_file() and part.stat().st_size > 0
            ):
                self.interrupted.append(unit.call_id(n))
                self.departure(
                    f"{unit.call_id(n)}: a reply arrived without a completion record; "
                    "it blocks scoring and is not launched again"
                )
                return Outcome("interrupted")
            self.departure(
                f"{unit.call_id(n)}: stopped before any reply; launched again as a new attempt"
            )
        attempt = dirs[-1][0] + 1 if dirs else 1
        if committed and not open_dirs:
            n, rec = committed[-1]
            # A recovered attempt is not finalized for inputs it never saw either.
            self._check_inputs(unit)
            if rec["valid"] or not rec["retryable"] or n >= MAX_ATTEMPTS:
                return self._finalize(unit, rec)
            self.set_state(
                unit.key, n, "complete-invalid"
            )  # this attempt is closed: retried
            self.deps.sleep(RETRY_DELAYS[n - 1])
        while True:
            rec = self._attempt(unit, attempt)
            if rec["valid"] or not rec["retryable"] or attempt >= MAX_ATTEMPTS:
                break
            self.set_state(
                unit.key, attempt, "complete-invalid"
            )  # closed: a retry follows
            self.departure(
                f"{rec['call_id']}: infrastructure fault ({'; '.join(rec['reasons'])}); "
                f"retry in {RETRY_DELAYS[attempt - 1]} s with identical inputs"
            )
            self.deps.sleep(RETRY_DELAYS[attempt - 1])
            attempt += 1
        return self._finalize(unit, rec)

    def _sync(self, unit: Unit, rec: dict[str, Any]) -> None:
        want = "complete-valid" if rec["valid"] else "complete-invalid"
        mine = [e for e in self.entries_of(unit.key) if e["attempt"] == rec["attempt"]]
        if not mine or mine[0]["state"] != want:
            self.set_state(unit.key, int(rec["attempt"]), want)

    def _wanted_inputs(self, unit: Unit) -> dict[str, str]:
        wanted = dict(unit.inputs)
        sha_rel = (unit.eval_dir / "prompt.sha256").relative_to(unit.base).as_posix()
        wanted[sha_rel] = sha256_bytes(unit.prompt.encode("utf-8")) + "\n"
        # The full prompt, so the six-word audit (`leak.PROMPT_GLOBS` has `runs/**/prompt.txt`)
        # also sees what a chair is given: the raw seat replies are in no other saved file.
        txt_rel = (unit.eval_dir / "prompt.txt").relative_to(unit.base).as_posix()
        wanted[txt_rel] = unit.prompt
        return wanted

    def _check_inputs(self, unit: Unit) -> None:
        """Refuse a unit whose current inputs differ from the ones saved with its first attempt
        (a saved file that is absent is not compared: older runs saved fewer files)."""
        for rel, text in self._wanted_inputs(unit).items():
            path = unit.base / rel
            if path.exists() and path.read_text(encoding="utf-8") != text:
                raise InputChanged(
                    f"{rel} of {unit.prefix} differs from its first attempt"
                )

    def _write_inputs(self, unit: Unit) -> None:
        self._check_inputs(unit)
        for rel, text in self._wanted_inputs(unit).items():
            path = unit.base / rel
            if not path.exists():
                atomic_write(path, text)

    def _attempt(self, unit: Unit, n: int) -> dict[str, Any]:
        if self.abort.is_set():
            raise RunnerError("the run stopped after an error", "E-STOPPED")
        self.guard.check()
        slot = self.slots.get()
        try:
            return self._launch(unit, n, slot)
        finally:
            self.slots.put(slot)

    def _launch(self, unit: Unit, n: int, slot: int) -> dict[str, Any]:
        call_id = unit.call_id(n)
        adir = unit.eval_dir / f"attempt-{n}"
        try:
            adir.mkdir(parents=True)
        except FileExistsError as exc:
            raise DuplicateDispatch(
                f"{call_id}: its folder exists (call folders are created exclusively)"
            ) from exc
        started = self.deps.stamp()
        self._write_inputs(unit)
        timing = unit.eval_dir / "timing.json"
        stamped = {"freeze_root": self.freeze_root, "started_at": started}
        if not timing.exists():
            write_json_atomic(timing, stamped)
        write_json_atomic(adir / "timing.json", stamped)
        self.set_state(unit.key, n, "running")
        self.log(f"start {call_id} slot={slot}")
        scratch = self.private / "scratch" / call_id
        part, final = adir / "stdout.jsonl.part", adir / "stdout.jsonl"
        popen: Any = None
        rc: int | None = None
        seconds = 0.0
        problem: str | None = None
        proxy_args: dict[str, Any] = {
            "upstream": self.upstream,
            "logfile": adir / "proxy.log",
        }
        if self.proxy_script:
            proxy_args["script"] = self.proxy_script
        try:
            url, _ = self.deps.proxy_start(slot, **proxy_args)
        except Exception as exc:  # the proxy did not start: an infrastructure fault
            problem = f"proxy did not start: {type(exc).__name__}"
            self.log(f"{call_id}: {problem}")
            return self._commit(unit, n, call_id, adir, None, None, 0.0, slot, problem)
        try:
            (scratch / "cwd").mkdir(parents=True)
            env = build_call_env(scratch, url, unit.model, self.gateway, bare=self.bare)
            process = self.deps.process_cls(
                prompt=unit.prompt,
                output_file=part,
                error_file=scratch / "stderr.log",
                max_turns=1,
                model=unit.launch,
                timeout_seconds=CALL_TIMEOUT_S,
                output_format="stream-json",
                extra_args=[
                    *(["--bare"] if self.bare else []),
                    *ISOLATION_ARGS,
                    "--tools",
                    "",
                    "--effort",
                    unit.effort,
                ],
                env_vars=env,
                reviewer_profile=True,
                cwd=scratch / "cwd",
            )
            t0 = self.deps.monotonic()
            try:
                popen = process.start()
                rc = process.wait()
            except OSError as exc:
                raise RunnerError(
                    f"{call_id}: cannot launch the call ({exc})", "E-LAUNCH"
                ) from exc
            finally:
                if rc is None:
                    process.terminate()
            seconds = self.deps.monotonic() - t0
        finally:
            if part.exists():
                os.replace(part, final)
            try:
                self.deps.proxy_stop(slot, child=popen)
            except Exception as exc:  # the log may be incomplete: evidence will say so
                problem = f"proxy stop failed: {type(exc).__name__}"
                self.log(f"{call_id}: {problem}")
        return self._commit(unit, n, call_id, adir, rc, scratch, seconds, slot, problem)

    def _commit(
        self,
        unit: Unit,
        n: int,
        call_id: str,
        adir: Path,
        rc: int | None,
        scratch: Path | None,
        seconds: float,
        slot: int,
        problem: str | None,
    ) -> dict[str, Any]:
        """Capture the evidence, keep the logs, write the attempt's completion record last."""
        final = adir / "stdout.jsonl"
        if rc is None:
            valid, rules, reasons, retryable = (
                False,
                ["PROXY"],
                [problem or "no call"],
                True,
            )
        else:
            cap = self.deps.capture(
                unit.models_path,
                run_id=unit.run_id,
                config=unit.config,
                role=unit.role,
                call_id=call_id,
                requested_model=unit.model,
                launched_model=unit.launch,
                effort=unit.effort,
                proxy_slot=slot,
                log_path=adir / "proxy.log",
                stream_path=final,
                returncode=rc,
                seconds=seconds,
                evidence_ref=adir.resolve(),
                timed_out=rc == 124,
                arm_kind=unit.arm_kind,
                private_root=self.private,
            )
            valid, rules, reasons, retryable = (
                cap.valid,
                list(cap.rules),
                list(cap.reasons),
                cap.retryable,
            )
        if scratch is not None:
            try:
                text = (scratch / "stderr.log").read_text(
                    encoding="utf-8", errors="replace"
                )
            except OSError:
                text = ""
            atomic_write(adir / "stderr.log", redact(text, self.secrets))
            shutil.rmtree(scratch, ignore_errors=True)
        reply = evidence.read_stream_file(final).reply if final.exists() else None
        if reply is not None:
            atomic_write(adir / "raw-reply.txt", reply)
        rec = {
            "schema": ATTEMPT_SCHEMA,
            "freeze_root": self.freeze_root,
            "call_id": call_id,
            "attempt": n,
            "valid": bool(valid),
            "rules": rules,
            "reasons": reasons,
            "retryable": bool(retryable),
            "returncode": rc,
            "seconds": round(seconds, 3),
            "proxy_slot": slot,
            "outputs": self._outputs(unit, adir),
        }
        # The state stays `running` (open, it blocks scoring) until `_finalize` has written the
        # unit's completion record; a stop in between must not look like a closed call.
        write_json_atomic(adir / "complete.json", rec)
        self.log(f"end {call_id} {'valid' if valid else 'INVALID ' + ','.join(rules)}")
        return rec

    def _finalize(self, unit: Unit, rec: dict[str, Any]) -> Outcome:
        reply = self._reply_of(unit, int(rec["attempt"]))
        extras = unit.finish(self, unit, reply, bool(rec["valid"]))
        timing = unit.eval_dir / "timing.json"
        try:
            started = json.loads(timing.read_text(encoding="utf-8")).get("started_at")
        except (OSError, ValueError, AttributeError):
            started = None
        write_json_atomic(
            timing,
            {
                "freeze_root": self.freeze_root,
                "started_at": started,
                "ended_at": self.deps.stamp(),
            },
        )
        record = {
            "schema": COMPLETE_SCHEMA,
            "freeze_root": self.freeze_root,
            "complete": True,
            "call_id": rec["call_id"],
            "arm_id": unit.key.arm_id,
            "case_id": unit.key.case_id,
            "repeat": unit.key.repeat,
            "unit": unit.key.unit,
            "attempt": rec["attempt"],
            "valid": rec["valid"],
            "rules": rec["rules"],
            "reasons": rec["reasons"],
            "retryable": rec["retryable"],
            **extras,
        }
        record["outputs"] = self._outputs(unit)
        write_json_atomic(unit.completion, record)
        self._sync(unit, record)  # only now does the call stop blocking scoring
        return self._outcome(unit, record)

    # ------------------------------------------------------------ several units

    def gather(self, futures: list[Future[Any]]) -> list[Any]:
        """Results in submission order; the first error stops every launch and is re-raised.

        A call that stopped because of that error (`E-STOPPED`) never hides the error itself,
        even when it comes earlier in submission order."""
        results: list[Any] = []
        error: BaseException | None = None
        for future in futures:
            try:
                results.append(future.result())
            except BaseException as exc:  # noqa: BLE001 - re-raised below
                self.abort.set()
                if error is None or (_is_secondary(error) and not _is_secondary(exc)):
                    error = exc
                for other in futures:
                    other.cancel()
        if error is not None:
            raise error
        return results

    def run_parallel(self, units: list[Unit]) -> list[Outcome]:
        with ThreadPoolExecutor(max_workers=self.slot_count) as pool:
            return self.gather([pool.submit(self.run_unit, u) for u in units])
