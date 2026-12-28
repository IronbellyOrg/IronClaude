"""Replace a file in one step, so a crash never leaves half of it (issue 1777).

Standard library only; the scripts of this folder import it as a sibling.
"""

from __future__ import annotations

import errno
import os
import stat
import tempfile
from pathlib import Path


def write_text(path: str | Path, text: str) -> None:
    """Write ``text`` (UTF-8) to ``path``.

    A new file, or one put where a link was, gets the mode the umask allows; an
    existing regular file keeps its mode, and a read-only one raises
    ``PermissionError``. A device, a pipe or any path under ``/dev`` or ``/proc``
    is written in place and never replaced.
    """
    target = Path(path)
    data = text.encode("utf-8")
    try:
        info = target.stat()
    except FileNotFoundError:
        info = None
    if Path(os.path.abspath(target)).parts[1:2] in (("dev",), ("proc",)) or (
        info is not None and not stat.S_ISREG(info.st_mode)
    ):
        target.write_bytes(data)  # a folder raises here, as it always did
        return
    mode = None
    if info is not None and not target.is_symlink():
        mode = stat.S_IMODE(info.st_mode)
        if not mode & 0o222:
            raise PermissionError(errno.EACCES, "the file is read-only", str(target))
    with tempfile.TemporaryDirectory(dir=target.parent, prefix=".atomic-") as folder:
        temp = Path(folder) / "new"
        temp.write_bytes(data)
        if mode is not None:
            temp.chmod(mode)
        temp.replace(target)
