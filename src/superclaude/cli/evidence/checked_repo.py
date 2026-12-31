"""Where ``superclaude evidence capture`` and ``check --files`` run git, and how.

A call names a repository found and checked here from ``.git`` entries, never one git
finds on its own, and switches off the repository settings that can start a program.
The ``.dev`` rule is that of ``sc_dev`` in ``scripts/checked_git.sh`` of the
sc-implement-protocol skill.
"""

from __future__ import annotations

import os
from pathlib import Path

_OFF = (
    "core.fsmonitor=false",
    "core.hooksPath=/dev/null",
    "core.editor=true",
    "core.sshCommand=false",
    "core.askPass=",
    "credential.helper=",
    "log.showSignature=false",
    "submodule.recurse=false",
    "gc.auto=0",
)
# Nothing is fetched (a partial clone) and nothing asks for input.
_ENV = {
    "GIT_NO_LAZY_FETCH": "1",
    "GIT_ALLOW_PROTOCOL": "none",
    "GIT_TERMINAL_PROMPT": "0",
}


def _line(path: Path) -> str:
    try:
        text = path.read_text("utf-8", "surrogateescape")
    except OSError:
        return ""
    return text.split("\n")[0].rstrip("\r")


def repository(root: Path) -> tuple[Path, Path] | None:
    """``(git folder, common folder)`` of the work tree ``root``, from ``.git`` alone."""
    dot = root / ".git"
    if dot.is_symlink():
        return None
    if dot.is_dir():
        if os.path.lexists(dot / "commondir"):
            return None
        own = common = dot.resolve()
    else:
        named = _line(dot)
        if not named.startswith("gitdir: "):
            return None
        own = common = (root.resolve() / named.removeprefix("gitdir: ")).resolve()
        if (own / "commondir").is_file():
            common = (own / _line(own / "commondir")).resolve()
    if (
        (own / "HEAD").is_file()
        and (common / "objects").is_dir()
        and (common / "refs").is_dir()
    ):
        return own, common
    return None


def own_dev(top: Path) -> bool:
    """True when ``top/.dev`` is a repository of its own: a ``.git`` folder, or a
    ``.git`` file naming a folder inside the checkout's git data."""
    dev = top / ".dev"
    if dev.is_symlink() or not dev.is_dir():
        return False
    found = repository(dev)
    if not found:
        return False
    if (dev / ".git").is_dir():
        return True
    outer = repository(top)
    return bool(outer) and outer[1] in found[0].parents


def top() -> Path | None:
    """The checkout holding the current folder, or None."""
    here = Path.cwd().resolve()
    for folder in (here, *here.parents):
        if not os.path.lexists(folder / ".git"):
            continue
        parent = folder.parent
        if folder.name == ".dev" and (parent / ".git").exists() and not own_dev(parent):
            continue  # not a repository of its own: the checkout answers
        return folder if repository(folder) else None
    return None


def command(root: Path) -> list[str] | None:
    """The start of a git command line on the work tree ``root``, or None."""
    found = repository(root)
    if not found:
        return None
    off = [part for setting in _OFF for part in ("-c", setting)]
    where = [f"--git-dir={found[0]}", f"--work-tree={root}", "-C", str(root)]
    return ["git", "--no-pager", *off, *where]


def environment() -> dict[str, str]:
    """The caller's environment without its git settings; HOME and PATH stay."""
    kept = {
        k: v
        for k, v in os.environ.items()
        if not k.startswith("GIT_") and k != "XDG_CONFIG_HOME"
    }
    return {**kept, **_ENV}
