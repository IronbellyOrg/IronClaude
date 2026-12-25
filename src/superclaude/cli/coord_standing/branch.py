"""Does a Coordinator checkout hold everything on a target branch (issue 1368)?

``branch_state`` answers that question and changes nothing in the checkout: the only thing written is
what one ``git fetch`` of the target writes. Every git call of this module goes through ``_git``,
which refuses any git command outside ``ALLOWED_GIT_COMMANDS``, so the module cannot run git reset,
rebase, stash, clean, commit, push or checkout.

``fast_forward`` moves the Coordinator branch forward to the target when git can do so without a merge
commit, and reports every other outcome. Nothing calls it except the command built on it, and nothing
calls that command yet: two owner questions are open.
"""

from __future__ import annotations

import contextlib
import os
import re
import subprocess
from pathlib import Path

from superclaude.cli.asks.decision_store import COORDINATOR_BRANCH
from superclaude.cli.engine.schedule import TickBusy, tick_lock
from superclaude.cli.engine.state import LockTimeout, root_key
from superclaude.cli.sweep.ledger import ledger_path, locked

SCHEMA = "coordinator-branch/1"
STATES = (
    "contains-target",
    "fast-forward-possible",
    "diverged",
    "wrong-branch",
    "fetch-failed",
    "not-a-checkout",
)
ALLOWED_GIT_COMMANDS = frozenset(
    {"rev-parse", "symbolic-ref", "fetch", "rev-list", "status", "merge"}
)
GIT_TIMEOUT_SECONDS = 10
MERGE_TIMEOUT_SECONDS = 300  # the update call writes files and must not be cut short
_TARGET_RE = re.compile(r"[A-Za-z0-9._/][A-Za-z0-9._/-]*")


class TargetRefused(ValueError):
    """The target is not a plain branch name (the commands answer it with a usage error)."""


def _git(
    worktree_path: str | os.PathLike, *args: str, pass_fds: tuple[int, ...] = ()
) -> subprocess.CompletedProcess:
    """Run one allowed git command in ``worktree_path``; the caller reads the exit code.

    Modelled on ``_git`` of ``cli/sweep/probes.py``: an argument list (never a shell string), optional
    index writes off, fsmonitor off, no terminal prompt. ``ValueError`` before anything runs when the
    git command is not allowed. A call that runs past its time limit raises
    ``subprocess.TimeoutExpired``. ``pass_fds`` names open files the git process keeps (the update
    call hands it the engine lock this way).
    """
    if not args or args[0] not in ALLOWED_GIT_COMMANDS:
        raise ValueError(f"git command not allowed here: {args[0] if args else ''!r}")
    argv = [
        "git",
        "--no-optional-locks",
        "-C",
        str(worktree_path),
        "-c",
        "core.fsmonitor=false",
        *args,
    ]
    env = {**os.environ, "GIT_OPTIONAL_LOCKS": "0", "GIT_TERMINAL_PROMPT": "0"}
    timeout = MERGE_TIMEOUT_SECONDS if args[0] == "merge" else GIT_TIMEOUT_SECONDS
    return subprocess.run(
        argv,
        capture_output=True,
        text=True,
        timeout=timeout,
        check=False,
        env=env,
        pass_fds=pass_fds,
    )


def _first_line(proc: subprocess.CompletedProcess) -> str:
    lines = (proc.stderr or proc.stdout).strip().splitlines()
    return lines[0] if lines else f"git exited {proc.returncode}"


def _current_branch(worktree_path: str | os.PathLike) -> str | None:
    """The branch name, or None for a detached head."""
    proc = _git(worktree_path, "symbolic-ref", "--quiet", "--short", "HEAD")
    return proc.stdout.strip() if proc.returncode == 0 else None


def _status_lines(worktree_path: str | os.PathLike) -> list[str]:
    proc = _git(worktree_path, "status", "--porcelain", "--untracked-files=no")
    if proc.returncode != 0:
        raise RuntimeError(f"git status failed: {_first_line(proc)}")
    return proc.stdout.splitlines()


def branch_state(
    worktree_path: str | os.PathLike, target: str, fetch: bool = True
) -> dict:
    """One ``coordinator-branch/1`` answer for ``worktree_path`` against ``origin/<target>``.

    ``ValueError`` for a target that is not a plain branch name. Writes nothing except what the fetch
    writes (``FETCH_HEAD``, downloaded objects and, when the clone's fetch setting covers the target,
    the remote-tracking reference).
    """
    if _TARGET_RE.fullmatch(target) is None:
        raise TargetRefused(f"not a plain branch name: {target!r}")
    answer: dict = {
        "schema": SCHEMA,
        "worktree_path": str(worktree_path),
        "branch": None,
        "target": target,
        "state": "not-a-checkout",
        "behind": None,
        "ahead": None,
        "dirty": False,
        "detail": "",
    }
    inside = (
        _git(worktree_path, "rev-parse", "--is-inside-work-tree")
        if Path(worktree_path).is_dir()
        else None
    )
    if inside is None or inside.returncode != 0 or inside.stdout.strip() != "true":
        return answer
    answer["dirty"] = bool(_status_lines(worktree_path))
    answer["branch"] = _current_branch(worktree_path)
    if answer["branch"] != COORDINATOR_BRANCH:
        answer["state"] = "wrong-branch"
        answer["detail"] = (
            "detached head"
            if answer["branch"] is None
            else f"the checkout is on {answer['branch']}, not {COORDINATOR_BRANCH}"
        )
        return answer
    if fetch:
        try:
            fetched = _git(worktree_path, "fetch", "origin", target)
        except subprocess.TimeoutExpired:
            answer["state"] = "fetch-failed"
            answer["detail"] = (
                f"fetch ran past its time limit of {GIT_TIMEOUT_SECONDS} s"
            )
            return answer
        if fetched.returncode != 0:
            answer["state"] = "fetch-failed"
            answer["detail"] = _first_line(fetched)
            return answer
    ref = f"refs/remotes/origin/{target}"
    if _git(worktree_path, "rev-parse", "--verify", "--quiet", ref).returncode != 0:
        answer["state"] = "fetch-failed"
        answer["detail"] = f"the reference origin/{target} is missing"
        return answer
    counted = _git(
        worktree_path, "rev-list", "--left-right", "--count", f"origin/{target}...HEAD"
    )
    if counted.returncode != 0:
        raise RuntimeError(f"git rev-list failed: {_first_line(counted)}")
    behind, ahead = (int(part) for part in counted.stdout.split())
    answer["behind"], answer["ahead"] = behind, ahead
    if behind == 0:
        answer["state"] = "contains-target"
    elif ahead == 0:
        answer["state"] = "fast-forward-possible"
    else:
        answer["state"] = "diverged"
    return answer


# --- The forward-only update -------------------------------------------------------------------

REASONS = (
    "updated",
    "already-contains-target",
    "diverged",
    "wrong-branch",
    "fetch-failed",
    "not-a-checkout",
    "engine-busy",
    "ledger-busy",
    "git-refused",
    "start-check-unavailable",
    "merge-interrupted",
    "local-deletion",
)
START_CHECK_TIMEOUT_SECONDS = 60
# Where the interpreter finds the package, without importing the command line.
_FIND_PACKAGE = (
    "import importlib.util as u\n"
    "s = u.find_spec('superclaude')\n"
    "print((s.origin or list(s.submodule_search_locations)[0]) if s else '')\n"
)
_START_CHECK = (
    "import superclaude.cli.main\n"
    "import superclaude.cli.engine.registry as registry\n"
    "registry.modules()\n"
)


def _head(worktree_path: str | os.PathLike) -> str | None:
    proc = _git(worktree_path, "rev-parse", "--verify", "--quiet", "HEAD")
    return proc.stdout.strip() if proc.returncode == 0 else None


def _run_check(argv: list[str], checkout: Path) -> subprocess.CompletedProcess | None:
    """Run ``argv`` in a new process with the checkout as working folder; None when it cannot run or runs too long."""
    try:
        return subprocess.run(
            argv,
            cwd=checkout,
            capture_output=True,
            text=True,
            timeout=START_CHECK_TIMEOUT_SECONDS,
            check=False,
        )
    except (OSError, subprocess.TimeoutExpired):
        return None


def _finds_the_checkouts_package(python: Path, checkout: Path) -> bool:
    """True when ``python`` exists and the ``superclaude`` it finds lies inside ``checkout``."""
    if not python.is_file():
        return False
    proc = _run_check([str(python), "-c", _FIND_PACKAGE], checkout)
    if proc is None or proc.returncode != 0 or not proc.stdout.strip():
        return False
    return Path(proc.stdout.strip()).resolve().is_relative_to(checkout)


def _start_argv(python: Path) -> list[str]:
    """The default start check: load the command line and all three engine modules."""
    return [str(python), "-c", _START_CHECK]


def _move_forward(
    worktree_path: str | os.PathLike, target: str, answer: dict, lock_fd: int
) -> bool:
    """The update itself, run while both locks are held; True when the branch moved and git finished.

    ``lock_fd`` is the engine lock: the git process that writes the files inherits it.
    """
    current = _current_branch(worktree_path)
    start = _head(worktree_path)
    answer["from"] = answer["to"] = start
    if current != COORDINATOR_BRANCH:
        answer.update(
            branch=current,
            state="wrong-branch",
            reason="wrong-branch",
            detail=f"the checkout left the {COORDINATOR_BRANCH} branch before the update",
        )
        return False
    # git writes a deleted tracked file back without refusing, so this one case is checked here
    deleted = [line[3:] for line in _status_lines(worktree_path) if line[1:2] == "D"]
    if deleted:
        answer.update(
            reason="local-deletion",
            detail="tracked files deleted in the working folder: "
            + ", ".join(deleted[:5]),
        )
        return False
    try:
        merged = _git(
            worktree_path,
            "merge",
            "--ff-only",
            "--no-overwrite-ignore",
            "--no-autostash",
            f"origin/{target}",
            pass_fds=(lock_fd,),  # the engine lock outlives a killed command
        )
    except subprocess.TimeoutExpired:
        try:
            now = _head(worktree_path)
        except subprocess.TimeoutExpired:
            now = None
        answer.update(
            reason="merge-interrupted",
            updated=now is not None and now != start,
            to=now,
            detail="the update ran past its time limit: files may be a mix of old and new "
            "and a git lock file may remain",
        )
        return False
    if merged.returncode != 0:
        message = (merged.stderr or merged.stdout).strip().splitlines()[:5]
        answer.update(reason="git-refused", detail="\n".join(message)[:500])
        return False
    answer.update(updated=True, reason="updated", to=_head(worktree_path))
    return True


def fast_forward(
    worktree_path: str | os.PathLike,
    target: str,
    engine_root: str | os.PathLike,
    fetch: bool = True,
    state_home: str | os.PathLike | None = None,
    ledger: str | os.PathLike | None = None,
    start_check: list[str] | None = None,
    lock_timeout: float = 10.0,
    python: str | os.PathLike | None = None,
) -> dict:
    """Move the Coordinator branch forward to ``origin/<target>`` when git can do so without a merge commit.

    Returns the ``branch_state`` answer plus ``updated``, ``reason`` (one of ``REASONS``), ``from``,
    ``to``, ``starts`` and ``engine_root``. Only state ``fast-forward-possible`` goes further than a
    report. Then, in this order: the interpreter check (before any lock), the engine tick lock of
    ``engine_root`` (the folder the scheduled engine job scans, not the checkout), the run-ledger
    lock, a second look at the branch, the deleted-file check, and one ``git merge --ff-only``. The
    run-ledger lock is released before the start check, which runs in a new process while the
    engine lock is still held. The git process of the update inherits the engine lock, so a command
    killed from outside leaves that lock held until git ends; the run-ledger lock is not handed
    over. git decides which files an update may overwrite; this function builds
    no list of its own. ``start_check`` is an argument list for tests only: it replaces both the
    interpreter check and the default start check.
    """
    root = Path(engine_root).resolve()
    answer = branch_state(worktree_path, target, fetch=fetch)
    head = None if answer["state"] == "not-a-checkout" else _head(worktree_path)
    reason = (
        "already-contains-target"
        if answer["state"] == "contains-target"
        else answer["state"]
    )
    answer.update(
        {
            "updated": False,
            "reason": reason,
            "from": head,
            "to": head,
            "starts": None,
            "engine_root": str(root),
        }
    )
    if answer["state"] != "fast-forward-possible":
        return answer
    checkout = Path(worktree_path).resolve()
    # both checks run with the checkout as working folder, so a relative path is fixed to the
    # caller's folder here; absolute(), not resolve(): a venv interpreter is a symlink that must stay
    interpreter = (
        Path(python) if python else Path(worktree_path) / ".venv" / "bin" / "python"
    ).absolute()
    if start_check is None and not _finds_the_checkouts_package(interpreter, checkout):
        answer.update(
            reason="start-check-unavailable",
            detail=f"{interpreter} is missing, or the superclaude it finds is not the checkout's",
        )
        return answer
    with contextlib.ExitStack() as engine_lock:
        try:
            lock_fd = engine_lock.enter_context(tick_lock(root_key(root), state_home))
        except TickBusy:
            answer["reason"] = "engine-busy"
            return answer
        import fcntl  # not at module level: importing this module must work off Linux

        # git inherits the lock, so after a kill it stays held until git ends. Leaving this block
        # unlocks at once, even when a process git left behind still holds the descriptor.
        engine_lock.callback(fcntl.flock, lock_fd, fcntl.LOCK_UN)
        with contextlib.ExitStack() as ledger_lock:
            try:
                ledger_lock.enter_context(
                    locked(
                        Path(ledger) if ledger else ledger_path(), timeout=lock_timeout
                    )
                )
            except LockTimeout:
                answer["reason"] = "ledger-busy"
                return answer
            if not _move_forward(worktree_path, target, answer, lock_fd):
                return answer
        # the run-ledger lock is released; the engine lock is still held for the start check
        argv = (
            list(start_check) if start_check is not None else _start_argv(interpreter)
        )
        proc = _run_check(argv, checkout)
        answer["starts"] = proc is not None and proc.returncode == 0
    return answer
