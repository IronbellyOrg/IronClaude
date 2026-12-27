"""Helpers for installers that keep or overwrite files a user may have edited.

``install`` keeps an existing file, so a kept file that differs from this
version's copy is stale or customized and should be named in the report.
``install --force`` and ``update`` overwrite, so the commands, rules,
output-styles, core, agent and template installers first save a differing file
next to itself (``<name>.bak.<UTC stamp>``, which Claude Code does not load) and
skip the overwrite when that save fails; ``save_and_replace`` is that one-file
step. Skill folders and hook scripts do not use it: they are overwritten with no
copy. The one exception is a hook
script that is a link: the differing file behind the link is saved first.
"""

from __future__ import annotations

import filecmp
import shutil
from datetime import datetime, timezone
from pathlib import Path


def same_content(a: Path, b: Path) -> bool:
    """True only when both files are readable and byte-identical."""
    # filecmp remembers each answer by the two paths and their (size, mtime). A
    # same-size rewrite inside one timestamp tick keeps that signature, so a
    # repeat call in the same process would return the old answer.
    filecmp.clear_cache()
    try:
        return filecmp.cmp(a, b, shallow=False)
    except OSError:
        return False


def _backup_target(target: Path) -> Path:
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    candidate = target.with_name(f"{target.name}.bak.{stamp}")
    n = 1
    while candidate.exists():
        n += 1
        candidate = target.with_name(f"{target.name}.bak.{stamp}-{n}")
    return candidate


def backup_if_differs(shipped: Path, target: Path) -> Path | None:
    """Copy ``target`` aside when it differs from ``shipped``; return the copy.

    Returns ``None`` when the files already match. Raises ``OSError`` when the
    copy cannot be made; the caller must then leave ``target`` untouched.
    """
    if same_content(shipped, target):
        return None
    backup = _backup_target(target)
    # Another installer can take the name after the check above, so the copy is
    # created only if new: a taken name raises and that file is left as it is.
    backup.touch(mode=0o600, exist_ok=False)
    try:
        shutil.copy2(target, backup)
    except BaseException:
        try:
            backup.unlink()
        except OSError:
            pass
        raise
    return backup


def save_and_replace(
    shipped: Path,
    target: Path,
    backed_up: list[str],
    errors: type[Exception],
    make_parent: bool = False,
) -> str | None:
    """Replace ``target``, saving it first if it exists and differs.

    ``None`` means replaced; otherwise the failure text, which can be empty.
    """
    try:
        # Looked at here, not taken from the caller: a file can appear after
        # the caller's skip check, and it must still be saved.
        if target.exists():
            backup = backup_if_differs(shipped, target)
            if backup is not None:
                backed_up.append(str(backup))
    except OSError as e:
        return f"could not save a copy first, left untouched ({e})"
    try:
        if make_parent:
            target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(shipped, target)
    except errors as e:
        return str(e)
    return None
