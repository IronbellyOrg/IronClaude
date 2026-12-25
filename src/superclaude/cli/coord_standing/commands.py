"""``superclaude coordinator-standing``: which coordinator session is the standing one (issue 1399).

``decide`` and ``begin-create`` are called by the cron script of the Coder repository, which already holds
the lock ``${HOME}/.aidev/coordinator-ensure.lock``; they never take it. The verb never launches a session,
never resumes a session by id and never closes a tab.

``branch-status`` (issue 1368) reports whether a Coordinator checkout holds everything on a target branch
(schema ``coordinator-branch/1``); it takes no lock and writes no state file.
``branch-update`` moves that branch forward to the target when git can do so without a merge commit, and
reports every other outcome; nothing calls it yet, because two owner questions are open.

Exit codes (interface version 1): 0 an answer was printed, 2 usage error or refused argument, 3 internal
error or state directory not writable (no answer is printed), 4 ``begin-create`` found the marker already
spent, 5 a person-run command found the lock busy, 6 the update command printed its answer and the checkout
needs a person (the branch was updated but superclaude no longer loads, or the update was interrupted).
"""

from __future__ import annotations

import contextlib
import json
import re
import sys
from collections.abc import Iterator
from pathlib import Path

import click

from superclaude.cli.engine.state import LockTimeout, locked

from . import branch as branch_mod
from . import decide as decide_mod
from . import owned as owned_mod
from . import store, waiting
from .evidence import read_conversations

EXIT_USAGE = 2
EXIT_INTERNAL = 3
EXIT_SPENT = 4
EXIT_BUSY = 5
EXIT_BROKEN = 6

# The person-run commands take the lock the cron and boot runs hold. The wait is short: a busy lock
# means a run is in progress, and the person retries.
LOCK_NAME = "coordinator-ensure.lock"
LOCK_TIMEOUT_SECONDS = 3.0
_SESSION_RE = re.compile(r"[A-Za-z0-9_-]+")


@contextlib.contextmanager
def _script_lock() -> Iterator[None]:
    """``${HOME}/.aidev/coordinator-ensure.lock``; exit 5 with "busy, retry" when it is not free in time."""
    path = Path.home() / ".aidev" / LOCK_NAME
    try:
        with locked(path, LOCK_NAME, LOCK_TIMEOUT_SECONDS):
            yield
    except LockTimeout:
        _fail(EXIT_BUSY, "busy, retry")


def _fail(code: int, message: str) -> None:
    click.echo(message, err=True)
    sys.exit(code)


def _checked_repo(repo: str, state_dir: str | None) -> None:
    """A repo name that is not a plain name is a refused argument (exit 2)."""
    try:
        store.marker_path(repo, state_dir)
    except store.StandingUsageError as exc:
        raise click.UsageError(str(exc)) from exc


@click.group("coordinator-standing")
def coordinator_standing_group() -> None:
    """Decide which coordinator session is the standing one after a restart (interface version 1)."""


@coordinator_standing_group.command("decide")
@click.option("--repo", required=True, help="Repo name, for example IronClaude.")
@click.option(
    "--worktree-path",
    default=None,
    help="Path of the Coordinator worktree. Required unless --worktree-missing is given.",
)
@click.option(
    "--worktree-id",
    default=None,
    help="Orca id of the Coordinator worktree (rows of the terminal list carry it as worktreeId).",
)
@click.option(
    "--worktree-missing",
    is_flag=True,
    help="The Coordinator worktree does not exist; no terminal list is read.",
)
@click.option(
    "--terminals-json",
    default=None,
    help="Reply file of `orca terminal list --json` (needed unless --worktree-missing).",
)
@click.option(
    "--worktrees-json",
    default=None,
    help="Reply file of `orca worktree list --json`; finds the worktree id when --worktree-id is absent.",
)
@click.option(
    "--state-dir",
    default=None,
    help="Folder of the record, marker and state files (default ~/.aidev/coordinator-ensure).",
)
@click.option(
    "--tab-records-dir",
    default=None,
    help="ccsession tab records (default $XDG_STATE_HOME/ccsession/orca-tabs).",
)
@click.option(
    "--projects-dir",
    default=None,
    help="Saved conversations (default ~/.claude/projects).",
)
def decide_command(
    repo: str,
    worktree_path: str | None,
    worktree_id: str | None,
    worktree_missing: bool,
    terminals_json: str | None,
    worktrees_json: str | None,
    state_dir: str | None,
    tab_records_dir: str | None,
    projects_dir: str | None,
) -> None:
    """Print one JSON object: keep, wait, ambiguous, unknown or create (schema coordinator-standing/1).

    Exit 0 for every answer, including unknown. The answer ``create`` is the only one that lets the script
    launch a session, and only after `begin-create` exits 0.
    """
    _checked_repo(repo, state_dir)
    if worktree_missing and worktree_id:
        raise click.UsageError(
            "--worktree-id and --worktree-missing exclude each other"
        )
    if not worktree_missing:
        if not worktree_path:
            raise click.UsageError(
                "--worktree-path is required unless --worktree-missing is given"
            )
        if not terminals_json:
            raise click.UsageError(
                "--terminals-json is required unless --worktree-missing is given"
            )
        if not (worktree_id or worktrees_json):
            raise click.UsageError(
                "pass --worktree-id or --worktrees-json (or --worktree-missing)"
            )
    try:
        answer = decide_mod.answer(
            repo,
            worktree_path=worktree_path,
            worktree_id=worktree_id,
            worktree_missing=worktree_missing,
            terminals_json=terminals_json,
            worktrees_json=worktrees_json,
            state_dir=state_dir,
            tab_records_dir=tab_records_dir,
            projects_dir=projects_dir,
        )
        answer = waiting.apply_alert(answer, repo, state_dir)
    except store.StandingWriteError as exc:
        _fail(EXIT_INTERNAL, f"state folder not writable: {exc}")
    except Exception as exc:  # noqa: BLE001 - no answer may be printed after an internal error
        _fail(EXIT_INTERNAL, f"internal error: {type(exc).__name__}")
    click.echo(json.dumps(answer.as_dict(repo)))
    sys.exit(0)


@coordinator_standing_group.command("begin-create")
@click.option("--repo", required=True, help="Repo name, for example IronClaude.")
@click.option(
    "--state-dir",
    default=None,
    help="Folder of the marker (default ~/.aidev/coordinator-ensure).",
)
def begin_create_command(repo: str, state_dir: str | None) -> None:
    """Write the creation marker. Exit 0 when this call wrote it, 4 when it already exists.

    The script launches a session only after this exits 0. A failed launch keeps the marker spent; a
    person clears it with `clear --marker`.
    """
    _checked_repo(repo, state_dir)
    try:
        wrote = store.try_create_marker(repo, state_dir)
    except store.StandingStateError as exc:
        _fail(EXIT_INTERNAL, f"state folder not writable: {exc}")
    click.echo(
        json.dumps(
            {
                "schema": decide_mod.SCHEMA,
                "repo": repo,
                "marker": "written" if wrote else "already-spent",
            }
        )
    )
    sys.exit(0 if wrote else EXIT_SPENT)


@coordinator_standing_group.command("record")
@click.option("--repo", required=True, help="Repo name, for example IronClaude.")
@click.option(
    "--session", required=True, help="Session id of the standing coordinator."
)
@click.option(
    "--force",
    is_flag=True,
    help="Record the session even though no saved conversation of the Coordinator folder has that id.",
)
@click.option(
    "--worktree-path",
    default=None,
    help="Path of the Coordinator worktree (default: found by repo name).",
)
@click.option(
    "--state-dir",
    default=None,
    help="Folder of the record (default ~/.aidev/coordinator-ensure).",
)
@click.option(
    "--projects-dir",
    default=None,
    help="Saved conversations (default ~/.claude/projects).",
)
def record_command(
    repo: str,
    session: str,
    force: bool,
    worktree_path: str | None,
    state_dir: str | None,
    projects_dir: str | None,
) -> None:
    """Name the standing coordinator session (a person runs this, for example before a restart).

    Refuses (exit 2) a session id that has no saved conversation for the Coordinator folder unless --force
    is given. Takes the lock of the cron script; exit 5 when it is busy. Never closes a tab or launches a
    session.
    """
    _checked_repo(repo, state_dir)
    if _SESSION_RE.fullmatch(session) is None:
        raise click.UsageError("a session id holds only letters, digits, - and _")
    with _script_lock():
        if not force:
            try:
                known = {
                    c.session_id
                    for c in read_conversations(projects_dir, repo, worktree_path)
                }
            except store.StandingStateError:
                known = set()
            if session not in known:
                raise click.UsageError(
                    f"no saved conversation of the Coordinator folder has session {session}; "
                    "check the id, or pass --force to record it anyway"
                )
        try:
            store.write_record(repo, session, "person", state_dir)
        except store.StandingStateError as exc:
            _fail(EXIT_INTERNAL, f"state folder not writable: {exc}")
    click.echo(
        json.dumps({"schema": decide_mod.SCHEMA, "repo": repo, "recorded": session})
    )
    sys.exit(0)


@coordinator_standing_group.command("clear")
@click.option("--repo", required=True, help="Repo name, for example IronClaude.")
@click.option(
    "--record", "what_record", is_flag=True, help="Remove only the standing record."
)
@click.option(
    "--marker",
    "what_marker",
    is_flag=True,
    help="Remove only the spent creation marker.",
)
@click.option(
    "--state-dir",
    default=None,
    help="Folder of the record and marker (default ~/.aidev/coordinator-ensure).",
)
def clear_command(
    repo: str, what_record: bool, what_marker: bool, state_dir: str | None
) -> None:
    """Remove the record, the marker, or both when both options are named; with neither it is a usage error.

    A failed launch leaves the marker spent: after the person has looked at it, `clear --marker` allows
    one more automatic creation. Takes the lock of the cron script; exit 5 when it is busy.
    """
    _checked_repo(repo, state_dir)
    if not (what_record or what_marker):
        raise click.UsageError(
            "pass --record, --marker or both: nothing is removed by default"
        )
    removed = {"record": False, "marker": False}
    with _script_lock():
        try:
            if what_record:
                removed["record"] = store.remove_record(repo, state_dir)
            if what_marker:
                removed["marker"] = store.remove_marker(repo, state_dir)
        except store.StandingStateError as exc:
            _fail(EXIT_INTERNAL, f"state folder not writable: {exc}")
    click.echo(
        json.dumps({"schema": decide_mod.SCHEMA, "repo": repo, "removed": removed})
    )
    sys.exit(0)


@coordinator_standing_group.command("owned")
@click.option("--repo", required=True, help="Repo name, for example IronClaude.")
def owned_command(repo: str) -> None:
    """Report which worktrees of the project have a worker under the Run (read-only).

    Prints JSON with the Run id (or "unknown" when no single Run can be named), `under_run` (worktrees with a
    worker in the Run) and `not_under_run` (the rest). It is a measured report: the coordinator rules decide
    which listed worktrees get a new agent, and no existing agent or terminal is attached to a Run. It never
    gates `decide`. A failed Orca read exits 3 with a message, never an empty report.
    """
    _checked_repo(repo, None)
    try:
        report = owned_mod.build_report(repo)
    except owned_mod.OwnedFailure as exc:
        _fail(EXIT_INTERNAL, f"owned report failed: {exc}")
    click.echo(json.dumps(report))
    sys.exit(0)


@coordinator_standing_group.command("branch-status")
@click.option(
    "--worktree-path", required=True, help="Path of the Coordinator checkout."
)
@click.option(
    "--target",
    required=True,
    help="Target branch, a plain name such as master. There is no default.",
)
@click.option(
    "--no-fetch",
    is_flag=True,
    help="Skip the fetch of the target from origin; use the reference the clone already has.",
)
def branch_status_command(worktree_path: str, target: str, no_fetch: bool) -> None:
    """Print one JSON object: does the checkout hold everything on the target (schema coordinator-branch/1)?

    Exit 0 for every state. Changes nothing in the checkout except what one fetch of the target writes;
    takes no lock and writes no state file.
    """
    try:
        answer = branch_mod.branch_state(worktree_path, target, fetch=not no_fetch)
    except branch_mod.TargetRefused as exc:
        raise click.UsageError(str(exc)) from exc
    except Exception as exc:  # noqa: BLE001 - no answer may be printed after an internal error
        _fail(EXIT_INTERNAL, f"internal error: {type(exc).__name__}")
    click.echo(json.dumps(answer))
    sys.exit(0)


@coordinator_standing_group.command("branch-update")
@click.option(
    "--worktree-path", required=True, help="Path of the Coordinator checkout."
)
@click.option(
    "--target",
    required=True,
    help="Target branch, a plain name such as master. There is no default.",
)
@click.option(
    "--no-fetch",
    is_flag=True,
    help="Skip the fetch of the target from origin; use the reference the clone already has.",
)
@click.option(
    "--engine-root",
    required=True,
    type=click.Path(exists=True, file_okay=False),
    help="The folder the scheduled engine job scans; its tick lock is held during the update. No default.",
)
@click.option(
    "--python",
    "python_path",
    default=None,
    help="Interpreter for the start check (default <worktree-path>/.venv/bin/python).",
)
@click.option(
    "--state-home",
    default=None,
    help="Engine state folder, where the tick lock lives (default: the engine's own).",
)
@click.option(
    "--ledger",
    default=None,
    help="Run-ledger file whose lock is held during the update (default: the sweep's own).",
)
def branch_update_command(
    worktree_path: str,
    target: str,
    no_fetch: bool,
    engine_root: str,
    python_path: str | None,
    state_home: str | None,
    ledger: str | None,
) -> None:
    """Move the Coordinator branch forward to the target when git can do so without a merge commit.

    Prints one JSON object (schema coordinator-branch/1) with `updated` and `reason`. Exit 0 for every
    result except two, which exit 6 after the line is printed: the branch was updated but superclaude
    no longer loads (`"starts": false`), or the update was interrupted (`merge-interrupted`). Nothing
    calls this command yet.
    """
    try:
        answer = branch_mod.fast_forward(
            worktree_path,
            target,
            engine_root,
            fetch=not no_fetch,
            state_home=state_home,
            ledger=ledger,
            python=python_path,
        )
    except branch_mod.TargetRefused as exc:
        raise click.UsageError(str(exc)) from exc
    except Exception as exc:  # noqa: BLE001 - no answer may be printed after an internal error
        _fail(EXIT_INTERNAL, f"internal error: {type(exc).__name__}")
    click.echo(json.dumps(answer))
    broken = (answer["updated"] and answer["starts"] is False) or answer[
        "reason"
    ] == "merge-interrupted"
    sys.exit(EXIT_BROKEN if broken else 0)
