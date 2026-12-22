"""Check that a tracked script is stored as executable in git and runnable by its owner.

Issue 1639: a checkout made under a restrictive umask (such as 077, as in a new Orca
worktree) shows an executable file as mode 700 on disk, although git still stores it as
100755. A test that compares the on-disk bits with exactly 0o755 then fails for no real
reason. These checks read the mode git stores and the owner's execute bit, and ignore the
group and other bits.
"""

from __future__ import annotations

import os
import stat
import subprocess
from pathlib import Path

import pytest

# A hook (for example a pre-push hook) that runs the tests sets these; they would make git
# answer for another repository than the one that holds the checked file.
_GIT_ENV_VARS = (
    "GIT_DIR",
    "GIT_WORK_TREE",
    "GIT_INDEX_FILE",
    "GIT_PREFIX",
    "GIT_COMMON_DIR",
)

STORED_EXECUTABLE_MODE = "100755"


def _work_tree_root(path: Path) -> Path | None:
    """Nearest parent that holds a `.git` folder or file (a worktree has a file)."""
    for parent in path.parents:
        if (parent / ".git").exists():
            return parent
    return None


def assert_git_executable(path: Path) -> None:
    """Assert that git stores `path` as 100755 and that its owner can execute it.

    Skips, with a reason, when `path` is outside a git work tree (for example a source
    archive), because the stored mode cannot be read there. It never passes silently.
    """
    path = Path(path).resolve()
    root = _work_tree_root(path)
    if root is None:
        pytest.skip(
            f"{path} is outside a git work tree: the stored mode cannot be read"
        )

    env = {k: v for k, v in os.environ.items() if k not in _GIT_ENV_VARS}
    try:
        done = subprocess.run(
            [
                "git",
                "--literal-pathspecs",
                "-C",
                str(root),
                "ls-files",
                "-s",
                "--",
                str(path.relative_to(root)),
            ],
            capture_output=True,
            text=True,
            env=env,
            check=False,
        )
    except FileNotFoundError:
        raise AssertionError(
            f"{path}: git is not on PATH, so the stored mode cannot be read"
        ) from None
    if done.returncode != 0:
        raise AssertionError(f"{path}: git ls-files failed: {done.stderr.strip()}")

    modes = {line.split()[0] for line in done.stdout.splitlines() if line.strip()}
    if not modes:
        raise AssertionError(f"{path}: not tracked by git, so it has no stored mode")
    if modes != {STORED_EXECUTABLE_MODE}:
        raise AssertionError(
            f"{path}: git stores mode {', '.join(sorted(modes))}, "
            f"expected {STORED_EXECUTABLE_MODE}"
        )
    if not stat.S_IMODE(path.stat().st_mode) & stat.S_IXUSR:
        raise AssertionError(f"{path}: owner execute permission missing on disk")
