"""The shared safe file writer: temporary file, flush to disk, rename (issue 1773).

Standard library only.
"""

from __future__ import annotations

import os
import secrets
import tempfile
from pathlib import Path


def fsync_dir(path: str | os.PathLike[str]) -> None:
    """Flush a folder's own entries (a rename or a new file) to disk."""
    fd = os.open(path, os.O_RDONLY | os.O_DIRECTORY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def fsync_file(path: str | os.PathLike[str]) -> None:
    """Flush a finished file's contents to disk."""
    fd = os.open(path, os.O_RDONLY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def write_bytes(
    path: str | os.PathLike[str],
    data: bytes,
    *,
    mode: int = 0o666,
    exact_mode: int | None = None,
    sync_dir: bool = False,
) -> int:
    """Replace ``path`` with ``data`` without ever exposing a partial file; return the length.

    ``mode`` is cut by the umask, as for a plain ``open``. With ``exact_mode`` the temporary
    file stays owner-only until it is complete, then gets exactly that mode. The parent folder
    must exist.
    """
    path = Path(path)
    # At most 32 bytes of the name, so the temporary name fits where the target name is long.
    stem = os.fsencode(path.name)[:32].decode(errors="ignore")
    tmp = path.parent / f".{stem}.tmp.{secrets.token_hex(8)}"
    create_mode = mode if exact_mode is None else 0o600
    fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_EXCL, create_mode)
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(data)
            handle.flush()
            if exact_mode is not None:
                os.chmod(tmp, exact_mode)
            os.fsync(handle.fileno())
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise
    if sync_dir:
        fsync_dir(path.parent)
    return len(data)


def write_prepared_bytes(path: Path, data: bytes) -> int:
    """Write ``data`` to ``path`` via tmp file + ``os.replace``; return its length.

    The parent directory must already exist. The tmp file lives in the same
    directory as ``path`` so ``os.replace`` stays atomic across filesystem
    boundaries. On a caught ``Exception`` the tmp file is unlinked (a failed
    unlink is ignored) and the original exception is re-raised.
    """
    fd, tmp_name = tempfile.mkstemp(
        prefix=path.name + ".",
        suffix=".tmp",
        dir=str(path.parent),
    )
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp_name, str(path))
    except Exception:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise
    return len(data)
