"""Project scope of one sweep: which folders belong to the project of ``--root``.

The sweep reads only the project of its checkout root: that project's main
checkout (M), the Orca worktree folder Orca keeps for it (W, which is
``M.parent / "worktrees" / M.name``) and the root itself (a linked worktree can
lie outside both). This module imports only the standard library so that
``models.py`` can import it without a cycle.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

GIT_POINTER_LIMIT = 4096  # bytes read from a `.git` pointer file

REASON_UNREADABLE = ".git not readable"
REASON_TOO_LARGE = ".git pointer too large"
REASON_SHAPE = ".git pointer has an unexpected shape"
REASON_NO_MAIN_GIT = "main checkout .git not found"


@dataclass(frozen=True)
class ProjectScope:
    root: Path
    main: Path | None
    worktree_folder: Path | None
    reason: str | None = None

    @property
    def known(self) -> bool:
        return self.main is not None

    @property
    def folders(self) -> tuple[Path, ...]:
        """Root first (always in scope), then M and W when the identity is known."""
        if self.main is None or self.worktree_folder is None:
            return (self.root,)
        folders: list[Path] = []
        for folder in (self.root, self.main, self.worktree_folder):
            if folder not in folders:
                folders.append(folder)
        return tuple(folders)

    def contains(self, path: str | Path) -> bool:
        """True when the resolved path is inside one of the folders.

        The path need not exist (a removed worktree must still count). A string
        prefix test is never used, so ``worktrees/Alpha-x`` is not inside
        ``worktrees/Alpha``.
        """
        try:
            resolved = Path(path).resolve()
        except (OSError, RuntimeError, ValueError):
            return False
        return any(resolved.is_relative_to(folder) for folder in self.folders)


def _unknown(root: Path, reason: str) -> ProjectScope:
    return ProjectScope(root=root, main=None, worktree_folder=None, reason=reason)


def _known(root: Path, main: Path) -> ProjectScope:
    folder = main.parent / "worktrees" / main.name
    try:
        # `contains` resolves every candidate, so the folder is compared resolved too
        folder = folder.resolve()
    except (OSError, RuntimeError, ValueError):
        pass
    return ProjectScope(root=root, main=main, worktree_folder=folder)


def project_scope(root: Path) -> ProjectScope:
    """Derive the project of ``root`` from its ``.git`` (a folder or a pointer file)."""
    try:
        root = Path(root).resolve()
    except (OSError, RuntimeError, ValueError):
        return _unknown(Path(root), REASON_UNREADABLE)
    git = root / ".git"
    try:
        if git.is_dir():
            return _known(root, root)
        with (root / ".git").open("rb") as handle:
            raw = handle.read(GIT_POINTER_LIMIT + 1)
    except OSError:
        return _unknown(root, REASON_UNREADABLE)
    if len(raw) > GIT_POINTER_LIMIT:
        return _unknown(root, REASON_TOO_LARGE)
    first = raw.decode("utf-8", "replace").splitlines()[0] if raw else ""
    if not first.startswith("gitdir:"):
        return _unknown(root, REASON_SHAPE)
    target_text = first[len("gitdir:") :].strip()
    if not target_text or "\x00" in target_text:
        return _unknown(root, REASON_SHAPE)
    target = Path(target_text)
    if not target.is_absolute():
        target = root / target
    try:
        target = target.resolve()
    except (OSError, RuntimeError, ValueError):
        return _unknown(root, REASON_SHAPE)
    if target.parent.name != "worktrees" or target.parent.parent.name != ".git":
        return _unknown(root, REASON_SHAPE)
    main = target.parent.parent.parent
    try:
        if not (main / ".git").is_dir():
            return _unknown(root, REASON_NO_MAIN_GIT)
    except OSError:
        return _unknown(root, REASON_NO_MAIN_GIT)
    return _known(root, main)


def path_of_ident(ident: str | None) -> str | None:
    """The absolute path of an identifier shaped ``<id>::<absolute path>``, else None."""
    if not isinstance(ident, str) or "::" not in ident:
        return None
    path = ident.split("::", 1)[1]
    if not path.startswith("/") or "\x00" in path:
        return None
    return path


def ledger_entry_in_scope(entry: dict, scope: ProjectScope) -> bool:
    """Keep a ledger Run unless every worktree id it names lies outside the scope.

    A Run with no usable id is kept here; the tie rule of the collection judges it later.
    """
    ids = entry.get("live_worktree_ids") if isinstance(entry, dict) else None
    if not isinstance(ids, list):
        return True
    paths = [p for p in (path_of_ident(i) for i in ids) if p is not None]
    if not paths:
        return True
    return any(scope.contains(p) for p in paths)
