"""Show the frozen scorer the study's case folder (LIVE layer, used by `runner.score_main`).

The six-word audit and the frozen scorer read `cases/` and `keys/` of the private root they are
given. A study whose `study.json` sets `case_dir` keeps both in a sibling folder (the case root,
`freeze.case_root_of`), which freeze, verify, run and judge already use. `case_view` links the two
folders into the private root for the length of the score call and removes the links afterwards,
so no frozen scorer byte changes (the scorer closure is `freeze.SCORER_ROOTS`; this module is
imported by none of them).

Rules, in order:

- A study without `case_dir` (the case root is the private root): nothing is done.
- `<case root>/cases` and `<case root>/keys` must be folders.
- A link already at the private-root name that points at exactly the expected folder is a
  leftover of a killed run: it is reused and removed at the end.
- Any other entry at those names (folder, file or another link) is refused with `E-CASE-VIEW`:
  the scorer would otherwise read files that the freeze never hashed. Nothing is deleted.
- Each link is made inside the `try`, so a failure on the second one removes the first.
- The study lock (`supervisor.lock`) is held from before the first link to after the last
  unlink, so two overlapping score commands (or a score and a run) cannot remove each other's
  links: the second exits 1 with `E-LOCKED` and changes nothing.
- At the end only a link that still points at the expected folder is unlinked; never a folder
  and never the target.

This module opens no key file. It is not registered in `cases.KEY_OPENERS`.
"""

from __future__ import annotations

import fcntl
import os
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path

from superclaude.cli.review.decide.eval import cases, leak
from superclaude.cli.review.decide.eval.runner_env import RunnerError, SupervisorLocked
from superclaude.cli.review.decide.eval.runner_supervisor import LOCK_FILE

CODE = "E-CASE-VIEW"
# Built from the registered constants, not from new literals.
_NAMES = (leak.CASES_DIRNAME, cases.KEYS_DIRNAME)


def _is_own_link(link: Path, target: Path) -> bool:
    return link.is_symlink() and os.readlink(link) == str(target)


@contextmanager
def case_view(private: Path, case_root: Path) -> Iterator[None]:
    """Link `<case_root>/cases` and `<case_root>/keys` into `private` while the block runs."""
    if os.path.realpath(private) == os.path.realpath(case_root):
        yield
        return
    with _study_lock(Path(private)):
        with _linked(Path(private), Path(case_root)):
            yield


@contextmanager
def _study_lock(private: Path) -> Iterator[None]:
    """Hold the study's own lock (`supervisor.lock`, the one a `run` takes) for the whole view:
    the link creation, the score call and the cleanup. A second score, or a run, at the same
    time exits 1 with `E-LOCKED` instead of removing links the first still needs."""
    fd = os.open(private / LOCK_FILE, os.O_RDWR | os.O_CREAT, 0o600)
    try:
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError as exc:
            raise SupervisorLocked(
                "another score or run holds this study's lock"
            ) from exc
        yield
    finally:
        os.close(fd)  # closing the descriptor releases the flock


@contextmanager
def _linked(private: Path, case_root: Path) -> Iterator[None]:
    plan: list[tuple[Path, Path, bool]] = []  # (link, target, already there)
    for name in _NAMES:
        link, target = Path(private) / name, Path(case_root) / name
        if not target.is_dir():
            raise RunnerError(
                f"study.json names case_dir {Path(case_root).name}, which holds no {name}/ folder",
                CODE,
            )
        if _is_own_link(link, target):
            plan.append((link, target, True))
        elif os.path.lexists(link):
            raise RunnerError(
                f"the private root holds its own {name} entry, but study.json names case_dir "
                f"{Path(case_root).name}; move it away",
                CODE,
            )
        else:
            plan.append((link, target, False))
    made = [(link, target) for link, target, there in plan if there]
    try:
        for link, target, there in plan:
            if not there:
                os.symlink(target, link, target_is_directory=True)
                made.append((link, target))
        yield
    finally:
        for link, target in made:
            if _is_own_link(link, target):
                link.unlink()
