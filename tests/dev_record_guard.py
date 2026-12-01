"""Reject accidental Python-test reads of checkout working records.

CPython audit events catch real I/O, including collection-time imports. This is
not a security sandbox: native code and unaudited child processes are outside its
scope. Temporary .dev trees outside the checkout remain normal test inputs.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path


class WorkingRecordReadError(AssertionError):
    """A test tried to use a checkout working record as an input."""


def check_record_read(event: str, args: tuple, records_root: Path) -> None:
    """Validate one audit event without reading the target's contents."""
    if event == "open":
        path, mode, flags = args
        reads = (
            "r" in mode or "+" in mode
            if isinstance(mode, str)
            else flags & os.O_ACCMODE != os.O_WRONLY
        )
        if not reads:
            return
    elif event in {"os.listdir", "os.scandir", "os.stat"}:
        path = args[0]
    elif event in {"pathlib.Path.glob", "pathlib.Path.rglob"}:
        base, pattern = args[:2]
        path = os.path.join(os.fspath(base), os.fspath(pattern))
    elif event == "import":
        path = args[1]
    else:
        return
    if path is None:
        # listdir(None) and scandir(None) enumerate the current directory.
        if event not in {"os.listdir", "os.scandir"}:
            return
        path = os.curdir
    if isinstance(path, int):
        # CPython also accepts directory/file descriptors for some operations.
        try:
            path = os.readlink(f"/proc/self/fd/{path}")
        except OSError:
            return
    lexical_target = Path(os.path.abspath(os.fsdecode(path)))
    target = Path(os.path.realpath(lexical_target))
    if lexical_target.is_relative_to(records_root) or target.is_relative_to(
        Path(os.path.realpath(records_root))
    ):
        raise WorkingRecordReadError(
            f"Tests must not read checkout working records: {event} {target}. "
            "Use tests-owned fixtures or a temporary .dev tree."
        )


def install_record_guard(repo_root: Path) -> None:
    """Install once when the root test conftest is imported, before collection."""
    records_root = repo_root.resolve() / ".dev"
    original_stat = os.stat
    original_open = os.open

    def audit(event: str, args: tuple) -> None:
        check_record_read(event, args, records_root)

    def stat(path, *args, **kwargs):
        # stat has no CPython audit event. Cover exists/is_file/is_dir as well:
        # archive-presence assertions are dependencies even without open().
        effective_path = path
        if (
            kwargs.get("dir_fd") is not None
            and not isinstance(path, int)
            and not os.path.isabs(path)
        ):
            effective_path = os.path.join(
                os.readlink(f"/proc/self/fd/{kwargs['dir_fd']}"), os.fsdecode(path)
            )
        try:
            check_record_read("os.stat", (effective_path,), records_root)
        except WorkingRecordReadError:
            # Only the real collector's exact hidden-root bookkeeping is exempt.
            # Skip known pathlib adapters, never arbitrary pytest/test frames.
            frame = sys._getframe(1)
            adapters = (path_stat.__code__, Path.is_file.__code__, Path.is_dir.__code__)
            while frame is not None and frame.f_code in adapters:
                frame = frame.f_back
            collector = sys.modules.get("_pytest.main")
            target = (
                Path(os.path.abspath(os.fsdecode(effective_path)))
                if not isinstance(effective_path, int)
                else None
            )
            if collector is None or frame is None:
                raise
            if frame.f_code is collector._in_venv.__code__:
                caller = frame.f_back
                if not (
                    target
                    in (
                        records_root / "pyvenv.cfg",
                        records_root / "conda-meta/history",
                    )
                    and frame.f_locals.get("path") == records_root
                    and caller is not None
                    and caller.f_code is collector.pytest_ignore_collect.__code__
                    and caller.f_locals.get("collection_path") == records_root
                ):
                    raise
            elif not (
                target == records_root
                and frame.f_code is collector.pytest_ignore_collect.__code__
                and frame.f_locals.get("collection_path") == records_root
            ):
                raise
        return original_stat(path, *args, **kwargs)

    def path_stat(self, *, follow_symlinks=True):
        # Python 3.10 pathlib retains os.stat in its accessor at import time.
        # Use the public method so predicates reach the same checked syscall.
        return stat(self, follow_symlinks=follow_symlinks)

    def open_fd(path, flags, mode=0o777, *, dir_fd=None):
        # The open audit event omits dir_fd. Supply an absolute equivalent so
        # scratch '.dev' reads/cleanup cannot be mistaken for checkout reads.
        if dir_fd is not None and not os.path.isabs(path):
            path = os.path.join(f"/proc/self/fd/{dir_fd}", os.fsdecode(path))
        return original_open(path, flags, mode, dir_fd=dir_fd)

    sys.addaudithook(audit)
    os.stat = stat
    Path.stat = path_stat
    os.open = open_fd
    # Preserve the platform capability probes used by shutil and other callers.
    for capabilities in (
        os.supports_dir_fd,
        os.supports_fd,
        os.supports_follow_symlinks,
    ):
        for original, wrapped in ((original_stat, stat), (original_open, open_fd)):
            if original in capabilities:
                capabilities.add(wrapped)
