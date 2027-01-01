"""The supervisor of a decide eval study (LIVE layer).

`runner_supervisor.py` is read by another study and stays unedited; this subclass adds what a
decide run needs: a failed start releases the study lock, and Ctrl-C loses no running call
unasked. The first Ctrl-C starts nothing more and waits for the running calls; a second one
kills every child process and exits at once, as a killed run does.
"""

from __future__ import annotations

import os
import signal
import subprocess
import sys
import threading
from concurrent.futures import FIRST_EXCEPTION, Future, wait
from pathlib import Path
from typing import Any

from superclaude.cli.review.decide.eval import evidence, proxy
from superclaude.cli.review.decide.eval.runner_env import RunnerError
from superclaude.cli.review.decide.eval.runner_supervisor import Supervisor, Unit


def error_code(exc: BaseException) -> str:
    """The `CODE` of the one line a command prints for `exc`."""
    for kind, code in (
        (proxy.ProxyError, "E-PROXY"),
        (evidence.EvidenceError, "E-EVIDENCE"),
        (subprocess.TimeoutExpired, "E-TIMEOUT"),
        ((FileNotFoundError, PermissionError), "E-FILE"),
        (UnicodeDecodeError, "E-NOT-UTF8"),
    ):
        if isinstance(exc, kind):
            return getattr(exc, "code", code)
    return getattr(exc, "code", "E-RUNNER")


def _children(proc: Path = Path("/proc")) -> list[tuple[int, int]]:
    """`(pid, process group)` of every child of this process."""
    try:
        folders = [p for p in proc.iterdir() if p.name.isdigit()]
    except OSError:
        return []
    found = []
    for folder in folders:
        try:
            stat = (folder / "stat").read_text().rsplit(")", 1)[1].split()
            if int(stat[1]) == os.getpid():
                found.append((int(folder.name), int(stat[2])))
        except (OSError, IndexError, ValueError):
            continue  # it ended meanwhile
    return found


def _kill_and_exit() -> None:
    """SIGKILL every child, with its group when that is not our own, and exit.

    A thread that waits for a killed child would go on to write; so the processes are listed
    first and no other thread is let in between the kills and the exit."""
    children, own = _children(), os.getpgrp()
    sys.setswitchinterval(1000)
    for pid, group in children:
        try:
            if group == own:
                os.kill(pid, signal.SIGKILL)
            else:
                os.killpg(group, signal.SIGKILL)
        except OSError:
            continue
    os._exit(130)  # nothing more is written; the next start cleans up


def _stop_at_once() -> None:
    try:
        signal.signal(signal.SIGINT, signal.SIG_IGN)
    except ValueError:
        pass  # not the main thread, which alone receives Ctrl-C
    print(
        "stopping now: a call stopped mid-reply stays `interrupted` and blocks scoring",
        file=sys.stderr,
        flush=True,
    )
    _kill_and_exit()


class DecideSupervisor(Supervisor):
    running = (
        0  # model calls in flight now: not the calls that wait for a slot or a retry
    )
    _count_lock = threading.Lock()

    def begin_call(self) -> None:
        """Count a call that holds a slot; `E-STOPPED` when the run is stopping. The wait for
        a slot can be long, so every launcher comes here after it."""
        if self.abort.is_set():
            raise RunnerError("the run is stopping", "E-STOPPED")
        with self._count_lock:
            self.running += 1

    def end_call(self) -> None:
        with self._count_lock:
            self.running -= 1

    def _launch(self, unit: Unit, n: int, slot: int) -> dict[str, Any]:
        self.begin_call()
        try:
            return super()._launch(unit, n, slot)
        finally:
            self.end_call()

    def acquire(self) -> None:
        held = self._fd
        try:
            super().acquire()
        except BaseException:
            # `close` removes the study's scratch folder: only the lock's owner may call it
            if held is None and self._fd is not None:
                self.close()
            raise

    def gather(self, futures: list[Future[Any]]) -> list[Any]:
        interrupted: KeyboardInterrupt | None = None
        pending = set(futures)
        while pending:
            try:
                done, pending = wait(pending, return_when=FIRST_EXCEPTION)
                if any(not f.cancelled() and f.exception() for f in done):
                    self._stop_launches(futures)
            except KeyboardInterrupt as exc:
                if interrupted is not None:
                    _stop_at_once()
                interrupted = exc
                self._stop_launches(futures)
                print(
                    f"stopping after {self.running} running call(s); "
                    "press Ctrl-C again to stop them now",
                    file=sys.stderr,
                    flush=True,
                )
        if interrupted is not None:
            raise interrupted
        return super().gather(futures)

    def _stop_launches(self, futures: list[Future[Any]]) -> None:
        self.abort.set()
        for future in futures:
            future.cancel()
