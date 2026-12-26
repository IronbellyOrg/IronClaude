"""The per-call gateway proxy (LIVE layer).

Requirements: FR-A-100 (attribution: one proxy process per call, its own port from its slot, a
new log file, an explicit upstream; the proxy stops only after the call's child process has
exited, so a late stream-end line cannot enter another call's log), FR-A-052 (at most
`proxy_slots` = 3 calls at once).

`start(slot, upstream=...)` starts one process from the proxy script (a study passes its
`frozen/proxy/` copy; the default is the packaged source file) and returns `(url, logfile)`.
`stop(slot, child=...)` ends it. A `ProxyHandle` per slot lets several slots run side by side.

The proxy script imports `models` from `CCSESSION_DIR` (else from its own folder), and the
frozen copy holds only the script, so `start` points `CCSESSION_DIR` at the packaged skill
folder unless `support_dir` says otherwise. The child inherits this process's environment, as
a launch by the session wrapper does; the proxy redacts credentials in its own log.
"""

from __future__ import annotations

import os
import re
import socket
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path
from typing import Any

MAX_SLOTS = 3  # `proxy_slots` (FR-A-052)
# slot n listens on BASE_PORT + n. Below 32768, where the ports of outgoing connections
# start: a port inside that range can be handed to the start check itself, which then
# connects to itself and keeps the proxy from binding
BASE_PORT = 31100
_SKILL_DIR = Path(__file__).resolve().parents[4] / "skills" / "ccsession-tag"
PACKAGED_SUPPORT_DIR = _SKILL_DIR
PACKAGED_PROXY = _SKILL_DIR / "local-gateway-alias-proxy.py"


class ProxyError(Exception):
    """A proxy that cannot start, or a stop that would break the FR-A-100 ordering."""


class ProxyHandle:
    """One running proxy: its slot, port, URL, log file, upstream and process."""

    def __init__(
        self,
        slot: int,
        port: int,
        upstream: str,
        logfile: Path,
        process: subprocess.Popen[bytes],
        stderr_file: Any,
    ) -> None:
        self.slot = slot
        self.port = port
        self.url = f"http://127.0.0.1:{port}"
        self.upstream = upstream
        self.logfile = logfile
        self.process = process
        self._stderr_file = stderr_file

    def stop(self, child: Any = None, grace_s: float = 10.0) -> int:
        """Stop the proxy and return only after its process has exited.

        `child` is the call's own process (anything with `poll()`); while it still runs the
        proxy is not stopped (FR-A-100). The proxy is asked to end with SIGTERM, then killed
        after `grace_s`; either way this waits for the exit, so no line can reach the log
        once it returns.
        """
        if child is not None and child.poll() is None:
            raise ProxyError(
                f"slot {self.slot}: the call's process is still running; "
                "the proxy stops only after it has exited"
            )
        if self.process.poll() is None:
            self.process.terminate()
            try:
                self.process.wait(timeout=grace_s)
            except subprocess.TimeoutExpired:
                self.process.kill()
                self.process.wait()
        self._stderr_file.close()
        return int(self.process.returncode)


_lock = threading.Lock()
_active: dict[int, ProxyHandle] = {}


def port_for(slot: int, base_port: int = BASE_PORT) -> int:
    if not (
        isinstance(slot, int) and not isinstance(slot, bool) and 1 <= slot <= MAX_SLOTS
    ):
        raise ProxyError(f"slot must be an integer from 1 to {MAX_SLOTS}, got {slot!r}")
    return base_port + slot


def _port_free(port: int) -> bool:
    """True when nothing listens on 127.0.0.1:`port`. A listener that someone else started
    first would be taken for our proxy and would receive the gateway credentials."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as probe:
        probe.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        try:
            probe.bind(("127.0.0.1", port))
        except OSError:
            return False
    return True


def _listener_is_ours(pid: int, port: int) -> bool | None:
    """Whether the socket listening on `port` belongs to process `pid` (Linux: the socket inode
    of `/proc/net/tcp` against the process's open files). None when this cannot be read."""
    inodes: set[str] = set()
    try:
        tables = [t for t in ("/proc/net/tcp", "/proc/net/tcp6") if os.path.exists(t)]
        if not tables:
            return (
                None  # not Linux: `_ready` then needs the proxy's own "listening" line
            )
        for table in tables:
            with open(table, encoding="ascii") as fh:
                for line in fh.readlines()[1:]:
                    cols = line.split()
                    if cols[3] == "0A" and int(cols[1].rsplit(":", 1)[1], 16) == port:
                        inodes.add(cols[9])
        if not inodes:
            return False
        fd_dir = f"/proc/{pid}/fd"
        owned: set[str] = set()
        for fd in os.listdir(fd_dir):
            try:
                owned.add(os.readlink(f"{fd_dir}/{fd}"))
            except (
                FileNotFoundError
            ):  # the fd closed since the listing (the listing's own)
                continue
    except (OSError, ValueError, IndexError):
        return None
    return any(f"socket:[{ino}]" in owned for ino in inodes)


def _announced(stderr_path: Path | None, port: int) -> bool:
    """True when the proxy wrote its "listening" line for `port` to its own stderr file. The
    proxy prints it only after its bind succeeded, so a listener that someone else bound first
    (the proxy then exits with an error) never produces it."""
    if stderr_path is None:
        return False
    try:
        text = stderr_path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return False
    return (
        re.search(rf"\[proxy\] listening on http://[^\s:]+:{port}\b", text) is not None
    )


def _ready(
    process: subprocess.Popen[bytes],
    port: int,
    timeout_s: float,
    stderr_path: Path | None = None,
) -> bool:
    """Ready = something accepts on `port` AND it is positively our process's listener: the
    socket owner (Linux), or else the proxy's own "listening" line. Unknown is not ready."""
    deadline = time.monotonic() + timeout_s
    while time.monotonic() < deadline:
        if process.poll() is not None:
            return False
        try:
            with socket.create_connection(("127.0.0.1", port), timeout=0.2):
                pass
        except OSError:
            time.sleep(0.05)
            continue
        ours = _listener_is_ours(process.pid, port)
        if ours is True or (ours is None and _announced(stderr_path, port)):
            return True
        time.sleep(0.05)  # someone else's listener, or not yet proven: not ready
    return False


def _tail(path: Path, limit: int = 400) -> str:
    try:
        return path.read_bytes()[-limit:].decode("utf-8", "replace").strip()
    except OSError:
        return ""


def open_proxy(
    slot: int,
    *,
    upstream: str,
    logfile: str | os.PathLike[str] | None = None,
    script: str | os.PathLike[str] = PACKAGED_PROXY,
    support_dir: str | os.PathLike[str] = PACKAGED_SUPPORT_DIR,
    base_port: int = BASE_PORT,
    ready_timeout_s: float = 15.0,
    env: dict[str, str] | None = None,
) -> ProxyHandle:
    """Start one proxy process for `slot` and return its handle (not registered)."""
    if not (isinstance(upstream, str) and upstream.startswith(("http://", "https://"))):
        raise ProxyError(
            "an explicit upstream URL is required (the proxy default is a placeholder)"
        )
    port = port_for(slot, base_port)
    if not _port_free(port):
        raise ProxyError(
            f"port {port} for slot {slot} already has a listener; "
            "not starting a proxy that could hand its credentials to it"
        )
    script = Path(script)
    if not script.is_file():
        raise ProxyError(f"proxy script not found: {script}")
    if logfile is None:
        logfile = Path(tempfile.mkdtemp(prefix="decide-proxy-")) / "proxy.log"
    log = Path(logfile).absolute()
    if log.exists():
        raise ProxyError(f"proxy log must be a new file, it exists: {log}")
    log.parent.mkdir(parents=True, exist_ok=True)
    child_env = dict(os.environ)
    child_env.update(env or {})
    child_env.update(
        GW_PROXY_PORT=str(port),
        GW_PROXY_LOGFILE=str(log),
        GW_PROXY_UPSTREAM=upstream,
        CCSESSION_DIR=str(support_dir),
    )
    stderr_file = open(f"{log}.stderr", "wb")  # noqa: SIM115 - closed by ProxyHandle.stop
    process = subprocess.Popen(  # noqa: S603 - fixed argv, no shell
        [sys.executable, str(script)],
        env=child_env,
        stdin=subprocess.DEVNULL,
        stdout=subprocess.DEVNULL,
        stderr=stderr_file,
    )
    handle = ProxyHandle(slot, port, upstream, log, process, stderr_file)
    if not _ready(process, port, ready_timeout_s, Path(f"{log}.stderr")):
        detail = _tail(Path(f"{log}.stderr"))
        try:
            handle.stop(grace_s=2.0)
        except ProxyError:
            pass
        raise ProxyError(
            f"proxy for slot {slot} did not start on port {port}: {detail}"
        )
    return handle


def start(slot: int, **kwargs: Any) -> tuple[str, Path]:
    """Start the proxy of `slot`; returns `(url, logfile)`. See `open_proxy` for the options
    (`upstream` is required). A slot runs one proxy at a time."""
    with _lock:
        if slot in _active:
            raise ProxyError(f"slot {slot} already has a running proxy")
        handle = open_proxy(slot, **kwargs)
        _active[slot] = handle
    return handle.url, handle.logfile


def handle_of(slot: int) -> ProxyHandle:
    with _lock:
        if slot not in _active:
            raise ProxyError(f"slot {slot} has no running proxy")
        return _active[slot]


def stop(slot: int | None = None, *, child: Any = None, grace_s: float = 10.0) -> None:
    """Stop the proxy of `slot`, or every running one when `slot` is None, each only after its
    process has exited. `child` is the call's own process (see `ProxyHandle.stop`)."""
    with _lock:
        slots = sorted(_active) if slot is None else [slot]
        for s in slots:
            if s not in _active:
                raise ProxyError(f"slot {s} has no running proxy")
        for s in slots:
            _active[s].stop(child=child, grace_s=grace_s)
            del _active[s]
