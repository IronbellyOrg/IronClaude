"""Pending model names for the paired filing procedure: read, filter and watch.

It runs the Coder checkout's own ``pending`` command and reads its file. It probes,
scores and files nothing and makes no GitHub call. A name never grants filing rights:
that comes only from the person's instruction, which the caller passes as ``named``.
"""

from __future__ import annotations

import json
import os
import sys
import tempfile
import time
from collections.abc import Callable
from pathlib import Path

from superclaude.cli.issue_watch import cycle
from superclaude.cli.issue_watch.launch import check_origin
from superclaude.cli.issue_watch.runner import Runner

from .paired_models import _safe_text

SCHEMA = "gateway-model-candidates/1"
WRAPPER = ".github/scripts/model-watch-run.py"
TIMEOUT_S = 120


class Unreadable(Exception):
    """The read failed or cannot be trusted. It is never read as "nothing waits"."""


def safe_name(value: object) -> bool:
    return _safe_text(value)


def read(runner: Runner, checkout: Path, repo: str) -> dict:
    """The stored waiting names of the Coder checkout, as its wrapper writes them."""
    if check_origin(runner, checkout, cycle.GH_TIMEOUT_S, repo) is not None:
        raise Unreadable
    with tempfile.TemporaryDirectory(prefix="model-pending.") as folder:
        out = Path(folder) / "pending.json"
        argv = [sys.executable, "-I", str(checkout / WRAPPER), "pending"]
        argv += ["--repo", str(checkout), "--out", str(out)]
        done = runner.run(argv, TIMEOUT_S)
        if done.returncode != 0 or done.timed_out or done.spawn_error is not None:
            raise Unreadable
        try:
            data = json.loads(out.read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            raise Unreadable from exc
    try:
        rows = data["candidates"]
        # A list only: an empty object or string would read as "nothing waits".
        if data["schema"] != SCHEMA or data["result"] != "ok" or type(rows) is not list:
            raise Unreadable
        if not all(safe_name(row["upstream_id"]) for row in rows):
            raise Unreadable
    except (KeyError, TypeError) as exc:
        raise Unreadable from exc
    return data


def write_new(path: Path, text: str) -> bool:
    """Create ``path`` owner-only; False, changing nothing, when anything is there."""
    try:
        handle = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    except OSError:
        return False
    with os.fdopen(handle, "w", encoding="utf-8") as stream:
        stream.write(text)
    return True


def lines(data: dict, named: set[str]) -> list[str]:
    """One line per waiting name; ``authorized`` only for a name the person typed."""
    names = sorted({row["upstream_id"] for row in data["candidates"]})
    return [
        f"{'authorized' if name in named else 'waiting'} {name}" for name in names
    ] or ["pending-none"]


def filtered(data: dict, named: set[str]) -> dict | None:
    """The same file holding only the typed names, or None when none of them waits."""
    rows = [row for row in data["candidates"] if row["upstream_id"] in named]
    return {**data, "candidates": rows, "held": []} if rows else None


def watch(
    reader: Callable[[], dict],
    named: set[str],
    emit: Callable[[str], None],
    interval: int,
    sleep: Callable[[float], None] = time.sleep,
) -> None:
    """Read for ever; print only when the lines change. A new process prints again."""
    last = None
    while True:
        try:
            current = lines(reader(), named)
        except Unreadable:
            current = ["pending-unreadable"]
        if current != last:
            for line in current:
                emit(line)
            last = current
        sleep(interval)
