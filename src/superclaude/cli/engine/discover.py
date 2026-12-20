"""Find the projects of a workspace (issue 1561): the ready checkouts directly under it.

``discover(workspace)`` returns the resolved path of every ready checkout, so a tick can scan each one
with its own state, lock and reports (``worker.run_tick``). It reads the disk and writes nothing: no
state folder, no lock, no report. Like every engine file it imports nothing from ``superclaude.cli.sweep``
or ``superclaude.cli.asks`` (``tests/engine/test_import_boundaries.py``).

Two sources feed it: the folder scan (required, works with no Orca) and the repos Orca lists (optional,
adds projects outside the workspace and nested clones). A candidate of either source is ready when
``.git/HEAD`` resolves, so a clone that is still being written is left for the next tick. Roots named in
the exclude file (one absolute path per line) are never returned.
"""

from __future__ import annotations

import json
import os
import re
import stat
import subprocess
from collections.abc import Callable
from pathlib import Path

from .orca import orca_runner

HEAD_LIMIT = 4096  # bytes read from ``.git/HEAD``; a real one is a sha or one ref line
ORCA_REPO_LIST = ["repo", "list", "--json"]  # the one Orca read of discovery
_SHA = re.compile(r"[0-9a-f]{40}")


class NoWorkspace(Exception):
    """The workspace is missing, is a symlink or is not a folder."""


class ExcludeUnreadable(Exception):
    """The exclude file exists but cannot be read: nothing is scanned, so an excluded root never is."""


def default_exclude_file() -> Path:
    return Path.home() / ".aidev" / "engine-exclude"


def _real_dir(path: str | os.PathLike) -> bool:
    """True when ``path`` is a folder itself, not a symlink to one (``lstat``)."""
    try:
        return stat.S_ISDIR(os.lstat(path).st_mode)
    except OSError:
        return False


def _packed(git: Path, name: str) -> bool:
    """True when ``.git/packed-refs`` has a line ``<sha> <name>``."""
    try:
        with open(git / "packed-refs", encoding="utf-8", errors="replace") as handle:
            for line in handle:
                sha, _, ref = line.rstrip("\n").partition(" ")
                if ref == name and _SHA.fullmatch(sha):
                    return True
    except OSError:
        return False
    return False


def is_ready(path: str | os.PathLike) -> bool:
    """True when ``path/.git`` is a real folder whose ``HEAD`` resolves.

    ``HEAD`` resolves when it holds a 40-hex sha, or ``ref: <name>`` with ``<name>`` under ``refs/``
    that is a file below ``.git`` or a line of ``.git/packed-refs``. A missing or empty ``HEAD``, an
    unborn branch and a ref that is not there yet (a clone still receiving objects) are not ready. A
    ``.git`` that is a file (a linked worktree) or a symlink is never ready.
    """
    git = Path(path) / ".git"
    if not _real_dir(git):
        return False
    try:
        with open(git / "HEAD", "rb") as handle:
            raw = handle.read(HEAD_LIMIT + 1)
    except OSError:
        return False
    if len(raw) > HEAD_LIMIT:
        return False
    text = raw.decode("utf-8", "replace").strip()
    if _SHA.fullmatch(text):
        return True
    if not text.startswith("ref:"):
        return False
    name = text[len("ref:") :].strip()
    parts = name.split("/")
    if parts[0] != "refs" or len(parts) < 2 or any(p in ("", ".", "..") for p in parts):
        return False
    return (git / name).is_file() or _packed(git, name)


Report = Callable[[str], None]  # receives the Orca state: ok, missing or failed


def folder_checkouts(
    workspace: str | os.PathLike,
    runner: Callable[[list[str]], tuple[int, str]] | None = None,
    report: Report | None = None,
) -> list[Path]:
    """The direct children of ``workspace`` that hold a real ``.git`` folder (not yet tested for readiness).

    Names that start with ``.`` are skipped. A child that is a symlink to a folder counts; the caller
    resolves it. A child with a ``.git`` file (a linked worktree) or no ``.git`` is left out. The
    ``runner`` and ``report`` arguments are the common shape of a source and are not used here.
    """
    found: list[Path] = []
    with os.scandir(workspace) as entries:
        for entry in entries:
            if entry.name.startswith(".") or not entry.is_dir():
                continue
            if _real_dir(Path(entry.path) / ".git"):
                found.append(Path(entry.path))
    return found


def orca_repos(
    workspace: str | os.PathLike,
    runner: Callable[[list[str]], tuple[int, str]] = orca_runner,
    report: Report | None = None,
) -> list[Path]:
    """The folders of the git repos Orca lists (``orca repo list --json``), or none when it fails.

    The reply counts only when the exit code is 0, the text is JSON, ``ok`` is true and ``result.repos``
    is a list; a row counts when its ``kind`` is ``git`` and its ``path`` is an absolute string. No
    Orca binary is state ``missing`` (silent); a timeout, another start error, a non-zero exit, bad
    JSON or another shape is state ``failed``. The state goes to ``report`` once; either way the
    caller keeps the folder scan.
    """
    paths: list[Path] = []
    state = "ok"
    try:
        code, out = runner(list(ORCA_REPO_LIST))
        data = json.loads(out) if code == 0 else None
    except FileNotFoundError:
        state = "missing"
    except (OSError, subprocess.SubprocessError, ValueError, RecursionError):
        state = "failed"
    else:
        result = (
            data.get("result")
            if isinstance(data, dict) and data.get("ok") is True
            else None
        )
        repos = result.get("repos") if isinstance(result, dict) else None
        if isinstance(repos, list):
            for row in repos:
                path = row.get("path") if isinstance(row, dict) else None
                if (
                    isinstance(row, dict)
                    and row.get("kind") == "git"
                    and isinstance(path, str)
                    and os.path.isabs(path)
                ):
                    paths.append(Path(path))
        else:
            state = "failed"
    if report is not None:
        report(state)
    return paths if state == "ok" else []


# One function per source, in the shape of ``registry.MODULES``: a new source is one more entry.
SOURCES = (orca_repos, folder_checkouts)


def load_excludes(file: str | os.PathLike | None = None) -> set[Path]:
    """The resolved roots named in the exclude file: one absolute path per line.

    Blank lines and lines that are not absolute are ignored. An absent file means no exclusions; any
    other read error raises ``ExcludeUnreadable``.
    """
    path = Path(file) if file is not None else default_exclude_file()
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return set()
    except (OSError, ValueError) as exc:
        raise ExcludeUnreadable(type(exc).__name__) from None
    roots: set[Path] = set()
    for line in text.splitlines():
        line = line.strip()
        if line and os.path.isabs(line):
            roots.add(Path(line).resolve())
    return roots


def discover(
    workspace: str | os.PathLike,
    *,
    exclude_file: str | os.PathLike | None = None,
    runner: Callable[[list[str]], tuple[int, str]] = orca_runner,
    on_orca: Report | None = None,
) -> list[Path]:
    """The resolved, sorted roots of the ready checkouts of ``workspace`` that are not excluded.

    The candidates of every source are merged first (duplicates collapse by resolved path); readiness
    and the exclude list then apply to each of them, whatever its source, so an Orca repo outside the
    workspace is returned only when ready. ``runner`` is the Orca runner (called once, with
    ``ORCA_REPO_LIST``) and ``on_orca`` receives its state once. Raises ``NoWorkspace`` when
    ``workspace`` is missing, a symlink or not a folder, and ``ExcludeUnreadable`` when the exclude
    file cannot be read.
    """
    root = Path(workspace)
    if os.path.islink(root) or not root.is_dir():
        raise NoWorkspace(str(root))
    excluded = load_excludes(exclude_file)
    candidates: set[Path] = set()
    for source in SOURCES:
        candidates.update(Path(p).resolve() for p in source(root, runner, on_orca))
    return sorted(p for p in candidates if p not in excluded and is_ready(p))
