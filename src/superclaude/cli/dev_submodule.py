"""``.dev`` as a submodule (issue 1442): is its checkout missing?

A plain file written into an unfetched ``.dev`` makes the later
``git submodule update --init --checkout .dev`` refuse, so a ``superclaude`` process refuses such a write at the moment it happens (:func:`guard`).
"""

from __future__ import annotations

import contextlib
import os
import sys
from collections.abc import Iterator
from pathlib import Path

import click

FETCH_HINT = (
    ".dev is a submodule that is not fetched; run: git submodule update --init --checkout .dev"
)


class DevUnfetched(click.UsageError, PermissionError):
    """Also an ``OSError``, so a writer that treats its file as optional skips it."""


def dev_unfetched(start: Path) -> bool:
    """True when the checkout holding ``start`` declares ``.dev`` and has not fetched it."""
    here = start.resolve()
    for root in (here, *here.parents):
        if (root / ".git").exists():
            if root.name == ".dev" and dev_unfetched(root.parent):
                return True
            try:
                declared = (root / ".gitmodules").read_text("utf-8").split()
            except (OSError, UnicodeDecodeError):
                return False
            return ".dev" in declared and not (root / ".dev" / ".git").exists()
    return False


def require_fetched(target: Path | str) -> None:
    """Refuse to create ``target`` when it lies in a ``.dev`` submodule that is not fetched."""
    # Both spellings: the path as given (``.dev`` itself may be a link) and where it lands.
    for path in (Path(os.path.abspath(target)), Path(os.path.realpath(target))):
        for folder in (path, *path.parents):
            if folder.name == ".dev" and dev_unfetched(folder.parent):
                raise DevUnfetched(FETCH_HINT)


def main_checkout(folder: Path) -> Path:
    """``folder``, or the checkout that mounts ``.dev`` when ``folder`` is inside that submodule."""
    for here in (folder, *folder.parents):
        if here.name == ".dev" and (here / ".git").exists():
            try:
                declared = (here.parent / ".gitmodules").read_text("utf-8").split()
            except (OSError, UnicodeDecodeError):
                break
            if ".dev" in declared:
                return here.parent
    return folder


_WRITE = os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND
_active = 0
_installed = False


# shortcut: a name given relative to an open folder handle is resolved against the current
# folder; child programs (git, claude, tmux) are not covered.
def _audit(event: str, args: tuple) -> None:
    if not _active:
        return
    if event == "open":
        if not (args[2] or 0) & _WRITE:
            return
        target = args[0]
    elif event in ("os.mkdir", "sqlite3.connect"):
        target = args[0]
    elif event in ("os.rename", "os.link", "os.symlink"):
        target = args[1]
    else:
        return
    if isinstance(target, (str, bytes, os.PathLike)):
        require_fetched(os.fsdecode(target))


@contextlib.contextmanager
def guard() -> Iterator[None]:
    """Refuse, for the duration, every file this process would create in an unfetched ``.dev``.

    Switched on by each command's entry point, not on import: code that only imports the
    package (the pytest plugin, test fixtures) is not restricted.
    """
    global _active, _installed
    if not _installed:
        sys.addaudithook(_audit)
        _installed = True
    _active += 1
    try:
        yield
    finally:
        _active -= 1
