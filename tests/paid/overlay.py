"""The overlay of the paid suite (issue 980, F2): the edited files must be in the scratch worktree.

The scratch worktree Orca creates holds the base branch, not the files this plan edits. Before
any session starts, the suite copies into it every changed file under ``src/`` and ``tests/``
(``git diff --name-only <merge-base with the base branch>`` plus the untracked files that
``git ls-files --others --exclude-standard`` lists) and every file ``make sync-dev`` writes under
``.claude/``. The suite takes these listings itself; there is no hand-kept list. It also installs
the edited ``src/superclaude/core/`` files (the worker contract) into an isolated configuration
directory that the paid sessions use as their ``~/.claude``, and reads each installed copy back by
hash. Every hash is recorded; the run stops before any session starts when a listing or a hash
differs.
"""

from __future__ import annotations

import hashlib
import shutil
import subprocess
from pathlib import Path

CORE_DIR = "src/superclaude/core"


class OverlayError(RuntimeError):
    """The overlay is not exactly the checkout: the run stops before any session starts."""


def sha256_of(path: Path) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def _git(repo: Path, *args: str) -> list[str]:
    out = subprocess.run(
        ["git", *args], cwd=repo, capture_output=True, text=True, check=True
    ).stdout
    return [line for line in out.splitlines() if line]


def changed_files(repo: Path, base_ref: str) -> list[str]:
    """Files under ``src/`` and ``tests/`` that differ from the merge-base, plus untracked ones."""
    base = _git(repo, "merge-base", "HEAD", base_ref)[0]
    diff = _git(repo, "diff", "--name-only", base, "--", "src", "tests")
    new = _git(repo, "ls-files", "--others", "--exclude-standard", "--", "src", "tests")
    return sorted({p for p in diff + new if (repo / p).is_file()})


def sync_dev_files(repo: Path, run_sync: bool = True) -> list[str]:
    """Files ``make sync-dev`` writes under ``.claude/`` (they are git-ignored, so not in a diff)."""
    if run_sync:
        subprocess.run(["make", "sync-dev"], cwd=repo, capture_output=True, check=True)
    ignored = _git(
        repo, "ls-files", "--others", "--ignored", "--exclude-standard", "--", ".claude"
    )
    # settings.local.json is a person's private file, never part of what sync-dev writes
    return sorted(
        p
        for p in ignored
        if (repo / p).is_file() and Path(p).name != "settings.local.json"
    )


def listing(repo: Path, base_ref: str, run_sync: bool = True) -> list[str]:
    """The full overlay listing: changed ``src/`` and ``tests/`` files plus the sync-dev files."""
    return sorted(
        set(changed_files(repo, base_ref)) | set(sync_dev_files(repo, run_sync))
    )


def copy_overlay(repo: Path, dest: Path, files: list[str]) -> dict[str, str]:
    """Copy each file to ``dest`` at the same relative path; return ``{path: sha256}``."""
    recorded: dict[str, str] = {}
    for rel in files:
        target = dest / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(repo / rel, target)
        recorded[rel] = sha256_of(target)
    return recorded


def verify_overlay(
    repo: Path, dest: Path, recorded: dict[str, str], fresh: list[str]
) -> None:
    """Stop (``OverlayError``) unless the recorded set equals a fresh listing and every hash holds."""
    if sorted(recorded) != sorted(fresh):
        extra = sorted(set(recorded) - set(fresh))
        missing = sorted(set(fresh) - set(recorded))
        raise OverlayError(
            f"overlay set differs: not listed now {extra}, not copied {missing}"
        )
    for rel, digest in recorded.items():
        if sha256_of(dest / rel) != digest or sha256_of(repo / rel) != digest:
            raise OverlayError(f"overlay hash differs from the checkout: {rel}")


def install_core(repo: Path, config_dir: Path, files: list[str]) -> dict[str, str]:
    """Install the edited core files into the isolated ``~/.claude`` and read each back by hash.

    Only files the overlay lists under ``src/superclaude/core/`` are installed, under their file
    names (``WORKER-CONTRACT.md`` lands at ``<config_dir>/WORKER-CONTRACT.md``, as
    ``superclaude install`` puts it in ``~/.claude``).
    """
    installed: dict[str, str] = {}
    config_dir.mkdir(parents=True, exist_ok=True)
    for rel in files:
        if (
            not rel.startswith(CORE_DIR + "/")
            or rel.count("/") != CORE_DIR.count("/") + 1
        ):
            continue
        target = config_dir / Path(rel).name
        shutil.copyfile(repo / rel, target)
        if sha256_of(target) != sha256_of(repo / rel):
            raise OverlayError(f"installed copy differs from the checkout: {rel}")
        installed[Path(rel).name] = sha256_of(target)
    return installed
