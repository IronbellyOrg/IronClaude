"""Command line shell of ``superclaude sweep`` (DESIGN 3.2, 5, 7.1).

``sweep run`` is the one impure step: it checks the arguments (exit 2), binds a Run,
calls ``probes.collect``, ``classify.classify_all`` and ``report.render`` (the pure
steps), publishes the report with ``_publish`` (a second call writes the optional
``<report stem>.json`` pair beside the report, and a failure there is one stderr line, not
an error), and prints one JSON object: the compact one (version number, report path,
summary), or with ``--json-version 1`` the full version 1 object. ``_publish``,
``_publish_latest`` and ``_trim_history`` are the only functions in the package that write
(the private ``_latest_*`` helpers are steps of ``_publish_latest`` and are called from
nowhere else): for the default folder ``<root>/.dev/sweeps`` only, the full version 1 JSON
is written in place over the fixed ``latest.json`` (the file the observer reads and a
viewer may keep open) after its current content is copied to ``latest.json.bak``, and the
sweep's own timestamped reports older than ``HISTORY_RETENTION_SECONDS`` are removed; a
failure of either is one stderr line. Exit 0 means the report was published; 1 is an
internal error with a ``[sweep <stage>]`` stderr prefix; 2 is a usage error. Only
``run`` ends the process.
"""

from __future__ import annotations

import json
import os
import re
import stat
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

import click

from superclaude.cli.dev_submodule import FETCH_HINT, dev_unfetched

from . import ledger, probes

# ``classify_all``, ``render`` and ``to_json`` are called from ``sweep/module.py`` through this module
# (``commands.classify_all`` and so on), so a test that patches them here still lands (issue 1210).
from .classify import classify_all  # noqa: F401
from .models import SweepContext
from .report import render, sanitize, to_compact, to_json  # noqa: F401
from .scope import ledger_entry_in_scope, project_scope

DEFAULT_WINDOW = "6h"  # FR-003, OQ-5
MAX_WINDOW_HOURS = 720  # 30 days
MAX_SUFFIX = 99  # report names: <stem>.md, then <stem>-2.md to <stem>-99.md (FR-017)
# The fixed name the observer reads (superclaude.cli.observe.sweepfile.LATEST_NAME is the same
# text; a test pins it). It is rewritten in place after every successful run.
LATEST_NAME = "latest.json"
# The one place that sets how long the sweep keeps its own timestamped reports; raise it to
# keep more history for debugging.
HISTORY_RETENTION_SECONDS = 3600
# The copy of the previous ``latest.json`` made before each in-place rewrite (owner decision A of
# issue 757): one fixed name, replaced by rename, never touched by the history trim.
LATEST_BACKUP_NAME = "latest.json.bak"
# How long ``_publish_latest`` waits for another process that holds ``latest.json`` (a second
# sweep, or a reader inside its short read) before it leaves the file untouched.
LATEST_LOCK_WAIT_S = 2.0
_LATEST_CHUNK = 64 * 1024
_HISTORY_NAME = re.compile(r"^(\d{8})-(\d{6})-sweep(-\d+)?\.(md|json)$")
_STALE_LATEST_TEMP = re.compile(r"^\.latest\.json(\.bak)?\.\d+\.\d+\.tmp$")


class _PublishError(Exception):
    """A failed publication; ``lines`` are the stderr lines, already prefixed."""

    def __init__(self, *lines: str) -> None:
        super().__init__(lines[0])
        self.lines = lines


class StageError(Exception):
    """An internal error in one stage of a sweep; ``run`` prints ``[sweep <stage>] <cause>``.

    The stages of ``sweep/module.py`` and ``_build_context`` raise it, so the stage that failed
    travels with the error to the one handler in ``run`` (issue 1210).
    """

    def __init__(self, stage: str, cause: BaseException) -> None:
        super().__init__(stage)
        self.stage = stage
        self.cause = cause


# --- Argument checks (every failure is a usage error, exit 2, nothing written) ----------


def _parse_window(text: str) -> timedelta:
    """``<N>h`` or ``<N>d``: ASCII digits, 1 to 9999, at most 720h or 30d (FR-003)."""
    if re.fullmatch(r"[1-9][0-9]{0,3}[hd]", text) is not None:
        count, unit = int(text[:-1]), text[-1]
        hours = count if unit == "h" else count * 24
        if hours <= MAX_WINDOW_HOURS:
            return timedelta(hours=hours)
    raise click.UsageError(
        f"invalid --window value: {sanitize(text)} (use <N>h or <N>d, at most 720h or 30d)"
    )


def _has_git(path: Path) -> bool:
    """Plain stat only: ``.git`` may be a folder or, in a linked worktree, a file."""
    try:
        os.stat(path / ".git")
    except OSError:
        return False
    return True


def _find_root(start: Path) -> Path:
    """Walk up from ``start`` to the first folder that holds ``.git`` (FR-004)."""
    here = start.resolve()
    for folder in (here, *here.parents):
        if _has_git(folder):
            return folder
    raise click.UsageError(f"no git checkout found above {sanitize(start)}")


def _check_root(root: str | None) -> Path:
    if root is None:
        return _find_root(Path.cwd())
    path = Path(root)
    try:
        resolved = path.resolve()
        usable = resolved.is_dir() and _has_git(resolved)
    except (OSError, RuntimeError):
        usable = False
    if not usable:
        raise click.UsageError(f"invalid --root: {sanitize(root)}")
    return resolved


def _check_run_ids(values: tuple[str, ...]) -> tuple[str, ...]:
    """Each id must match the Run id regex; duplicates collapse, first-seen order (FR-002)."""
    for value in values:
        if re.fullmatch(probes.RUN_ID_RE, value) is None:
            raise click.UsageError(f"invalid --run value: {sanitize(value)}")
    return tuple(dict.fromkeys(values))


def _within(path: Path, folder: Path) -> bool:
    return path == folder or path.is_relative_to(folder)


def _check_output(output: Path | None, root: Path, inputs: tuple[Path, ...]) -> Path:
    """The resolved output folder: ``<root>/.dev/sweeps/`` or below, and apart from inputs."""
    # a report written into an unfetched .dev submodule would block the later fetch
    if dev_unfetched(root):
        raise click.UsageError(FETCH_HINT)
    base = (
        root / ".dev" / "sweeps"
    )  # not resolved: a symlinked sweeps folder must fail below
    try:
        resolved = (output if output is not None else base).resolve()
    except (OSError, RuntimeError):
        raise click.UsageError(f"invalid --output: {sanitize(output)}") from None
    if not _within(resolved, base):
        raise click.UsageError(
            f"invalid --output: {sanitize(output if output is not None else base)} "
            f"(must be {sanitize(base)}/ or a folder below it)"
        )
    for source in inputs:
        try:
            where = source.resolve()
        except (OSError, RuntimeError):
            continue
        if _within(resolved, where) or _within(where, resolved):
            raise click.UsageError(
                f"invalid --output: {sanitize(resolved)} overlaps the input folder "
                f"{sanitize(where)}"
            )
    return resolved


def _input_folders(checkout: Path) -> tuple[Path, ...]:
    """The folders the sweep reads, which the output folder may not overlap."""
    home = Path.home()
    state = Path(os.environ.get("XDG_STATE_HOME") or (home / ".local" / "state"))
    return (
        checkout / ".dev" / "tasks",
        home / ".claude" / "projects",
        state / "ccsession" / "orca-tabs",
    )


# --- Publication: the one write (DESIGN 3.2) ---------------------------------------------


def _sweeps_base(output_dir: Path) -> Path | None:
    """The ``<root>/.dev/sweeps`` folder that holds ``output_dir`` (it was checked first)."""
    for folder in (output_dir, *output_dir.parents):
        if folder.name == "sweeps" and folder.parent.name == ".dev":
            return folder
    return None


def _drop_own_temp(tmp: Path) -> tuple[str, ...]:
    """Unlink this run's own temp file; a failure becomes one extra stderr line."""
    try:
        os.unlink(tmp)
    except OSError:
        return (f"[sweep publish] left temp file {tmp}",)
    return ()


def _write_all(fd: int, data: bytes) -> None:
    view = memoryview(data)
    while view:
        view = view[os.write(fd, view) :]
    os.fsync(fd)


def _publish(
    text: str, output_dir: Path, now: datetime, pair_with: Path | None = None
) -> Path:
    """Write ``text`` to a temp file, then link it to the first free report name.

    With ``pair_with`` (the path of the report just published) only one name is tried,
    ``<report stem>.json`` beside it; it is never swapped for another free name.
    """
    stem = (
        pair_with.stem
        if pair_with is not None
        else now.strftime("%Y%m%d-%H%M%S") + "-sweep"
    )
    base = _sweeps_base(output_dir)
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError as exc:  # no file was written; folders it made may remain
        raise _PublishError(f"[sweep publish] {exc}") from exc
    if base is None or not _within(output_dir.resolve(), base):
        raise _PublishError(
            f"[sweep publish] output dir escaped {base if base else output_dir}/"
        )
    data = text.encode(
        "utf-8"
    )  # before the temp file exists, so an encode error leaves none
    tmp = output_dir / f".{stem}.{os.getpid()}.tmp"
    try:
        fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o666)
    except FileExistsError as exc:  # not ours, so it is left alone
        raise _PublishError(f"[sweep publish] temp file exists: {tmp}") from exc
    except OSError as exc:
        raise _PublishError(f"[sweep publish] {exc}") from exc
    try:
        try:
            _write_all(fd, data)
        finally:
            os.close(fd)
    except OSError as exc:
        raise _PublishError(f"[sweep publish] {exc}", *_drop_own_temp(tmp)) from exc
    if pair_with is not None:
        names = [f"{stem}.json"]
    else:
        names = [f"{stem}.md"] + [f"{stem}-{n}.md" for n in range(2, MAX_SUFFIX + 1)]
    published: Path | None = None
    for name in names:
        try:
            os.link(
                tmp, output_dir / name
            )  # fails when the name exists: never overwrites
        except FileExistsError:
            continue
        except OSError as exc:
            raise _PublishError(
                f"[sweep publish] cannot link {'json' if pair_with else 'report'}: {exc}",
                *_drop_own_temp(tmp),
            ) from exc
        published = output_dir / name  # the commit point
        break
    if published is None:
        what = (
            f"json name already taken: {output_dir / names[0]}"
            if pair_with is not None
            else f"report name space exhausted: {output_dir}"
        )
        raise _PublishError(f"[sweep publish] {what}", *_drop_own_temp(tmp))
    try:
        os.unlink(tmp)
    except OSError as exc:  # the complete report stays; no success JSON
        if pair_with is not None:
            return published  # the json is linked and complete: it is written
        raise _PublishError(
            f"[sweep publish] could not remove temp file {tmp}"
        ) from exc
    return published


def _write_loop(fd: int, data: bytes, offset: int | None = None) -> None:
    """Write all of ``data`` (at ``offset`` when given, else at the current position); no sync."""
    view = memoryview(data)
    done = 0
    while view:
        if offset is None:
            written = os.write(fd, view)
        else:
            written = os.pwrite(fd, view, offset + done)
        view = view[written:]
        done += written


_LATEST_APPEARED = (
    object()
)  # ``_latest_create`` lost the race: another sweep made the file first


def _latest_create(data: bytes, output_dir: Path) -> str | None | object:
    """``latest.json`` did not exist a moment ago: create it whole, never over another file.

    The complete temp file is hard-linked to the fixed name, which fails when the name exists, so
    two first runs cannot replace each other's file (a replace would detach a viewer that
    already opened the first one). The loser gets ``_LATEST_APPEARED`` and updates in place.
    """
    tmp = output_dir / f".{LATEST_NAME}.{os.getpid()}.{time.time_ns()}.tmp"
    try:
        fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o666)
    except OSError as exc:
        return str(exc)
    try:
        try:
            _write_all(fd, data)
        finally:
            os.close(fd)
        try:
            os.link(tmp, output_dir / LATEST_NAME)  # fails when the name exists
        except FileExistsError:
            left = _drop_own_temp(tmp)
            if left:
                return "latest.json appeared; " + left[0].removeprefix(
                    "[sweep publish] "
                )
            return _LATEST_APPEARED
        _drop_own_temp(
            tmp
        )  # the file is linked and complete; a left temp is trimmed later
    except OSError as exc:
        left = _drop_own_temp(tmp)
        reason = str(exc)
        if left:
            reason += "; " + left[0].removeprefix("[sweep publish] ")
        return reason
    return None


def _latest_lock(fd: int, wait_s: float) -> bool:
    """Exclusive advisory lock on ``fd``, polled every 50 ms up to ``wait_s``; False when busy."""
    # Imported here, not at module level: ``main`` imports this module for every command, so a
    # platform without fcntl must still import the CLI.
    import fcntl  # shortcut: fcntl is Linux and macOS only, add msvcrt locking if Windows is ever needed

    deadline = time.monotonic() + wait_s
    while True:
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
            return True
        except BlockingIOError:
            if time.monotonic() >= deadline:
                return False
            time.sleep(0.05)


def _latest_backup(fd: int, size: int, output_dir: Path) -> str | None:
    """Copy the first ``size`` bytes of the open ``latest.json`` to ``latest.json.bak``.

    A copy, never a hard link: a link shares the inode, so the in-place write would change the
    backup too. The copy is made in a temp file and renamed onto the fixed backup name.
    """
    tmp = output_dir / f".{LATEST_BACKUP_NAME}.{os.getpid()}.{time.time_ns()}.tmp"
    try:
        out = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o666)
    except OSError as exc:
        return f"backup not made: {exc}"
    try:
        try:
            offset = 0
            while offset < size:
                chunk = os.pread(fd, min(_LATEST_CHUNK, size - offset), offset)
                if not chunk:
                    break
                _write_loop(out, chunk)
                offset += len(chunk)
            os.fsync(out)
        finally:
            os.close(out)
        os.replace(tmp, output_dir / LATEST_BACKUP_NAME)
    except OSError as exc:
        left = _drop_own_temp(tmp)
        reason = f"backup not made: {exc}"
        if left:
            reason += "; " + left[0].removeprefix("[sweep publish] ")
        return reason
    return None


def _latest_restore(fd: int, output_dir: Path) -> bool:
    """Best effort after a failed in-place write: write the backed-up bytes back. True when done."""
    try:
        with open(output_dir / LATEST_BACKUP_NAME, "rb") as handle:
            old = handle.read()
        _write_loop(fd, old, 0)
        os.ftruncate(fd, len(old))
        os.fsync(fd)
    except OSError:
        return False
    return True


def _publish_latest(text: str, output_dir: Path) -> str | None:
    """Rewrite the fixed ``latest.json`` in place; None on success, else a reason.

    Owner decision A of issue 757: a viewer that keeps the file open (an Orca tab) follows the
    same inode, so the file is no longer replaced by rename. Steps, all under an exclusive
    ``flock`` (readers that lock wait for it): copy the current content to ``latest.json.bak``,
    pad the new content with spaces up to the old length when it is shorter (trailing spaces are
    valid JSON, so the file is a complete document between the write and the cut), write it from
    offset 0, ``fsync``, ``ftruncate`` to the exact length, ``fsync``. A reader that does not
    lock can still see a mix of old and new bytes during the one write call. A failure before
    the write leaves the existing file untouched; a failure during it tries once to put the
    backup back. The reason is returned, never raised. The first run (no file yet) still creates
    the file by hard link, which fails if another sweep made it first; the loser then updates that
    file in place.
    """
    try:
        data = text.encode("utf-8")
    except UnicodeError as exc:
        return str(exc)
    path = output_dir / LATEST_NAME
    try:
        os.lstat(path)
    except FileNotFoundError:
        created = _latest_create(data, output_dir)
        if created is not _LATEST_APPEARED:
            return created  # type: ignore[return-value]  # None or a reason string
        # another sweep created the file first: update it like any later run
    except OSError as exc:
        return str(exc)
    try:
        fd = os.open(path, os.O_RDWR | os.O_NOFOLLOW | getattr(os, "O_CLOEXEC", 0))
    except OSError as exc:  # a symlink fails with ELOOP and is never followed
        return str(exc)
    try:
        if not stat.S_ISREG(os.fstat(fd).st_mode):
            return f"{LATEST_NAME} is not a regular file"
        if not _latest_lock(fd, LATEST_LOCK_WAIT_S):
            return f"{LATEST_NAME} is locked"
        old_size = os.fstat(fd).st_size
        if old_size:
            reason = _latest_backup(fd, old_size, output_dir)
            if reason is not None:
                return reason  # nothing was changed
        try:
            _write_loop(fd, data + b" " * (old_size - len(data)), 0)
            os.fsync(fd)
            if old_size > len(data):
                os.ftruncate(fd, len(data))
                os.fsync(fd)
        except OSError as exc:
            if not old_size:
                return str(exc)
            restored = _latest_restore(fd, output_dir)
            return f"{exc}; old content {'restored' if restored else 'not restored'}"
        return None
    except OSError as exc:
        return str(exc)
    finally:
        os.close(fd)


def _newest_stem(names: list[str]) -> str | None:
    """The stem (name without extension) of the latest report pair in ``names``, or None."""
    best: tuple[str, str, int] | None = None
    stem = None
    for name in names:
        match = _HISTORY_NAME.match(name)
        if match is None:
            continue
        number = int(match.group(3)[1:]) if match.group(3) else 1
        key = (match.group(1), match.group(2), number)
        if best is None or key > best:
            best, stem = key, name.rsplit(".", 1)[0]
    return stem


def _trim_history(
    output_dir: Path, now: datetime, retention: int, keep_newest: bool = False
) -> tuple[str, ...]:
    """Delete the sweep's own timestamped reports older than ``retention`` seconds.

    Only regular files (never a symlink or a folder) directly in ``output_dir`` whose name is
    ``<YYYYMMDD>-<HHMMSS>-sweep[-N].md|json`` and whose name time (UTC) is more than
    ``retention`` before ``now``, and a leftover ``.latest.json.<pid>.<ns>.tmp`` or
    ``.latest.json.bak.<pid>.<ns>.tmp`` of a killed run that old by modification time. It never
    removes ``latest.json`` or ``latest.json.bak``. A failed delete adds one stderr line and the
    others go on. With ``keep_newest`` the newest report pair (the ``.md`` and ``.json`` of the
    latest name) is never removed, however old: a quiet engine tick publishes no new pair, so
    ``latest.json`` still names that one (issue 1347). A report that git tracks is never
    removed: the tracked list is read once, at the first file that would go, and if git cannot
    give it nothing more is removed and one stderr line says so (issue 1278).
    """
    cutoff = now.timestamp() - retention
    tracked: set[bytes] | None = None
    try:
        names = sorted(os.listdir(output_dir))
    except OSError as exc:
        return (f"[sweep publish] could not remove old report: {sanitize(exc)}",)
    newest = _newest_stem(names) if keep_newest else None
    failed: list[str] = []
    for name in names:
        path = output_dir / name
        match = _HISTORY_NAME.match(name)
        if (
            match is not None
            and newest is not None
            and name.rsplit(".", 1)[0] == newest
        ):
            continue
        if match is not None:
            try:
                stamp = (
                    datetime.strptime(match.group(1) + match.group(2), "%Y%m%d%H%M%S")
                    .replace(tzinfo=timezone.utc)
                    .timestamp()
                )
            except ValueError:
                continue  # a name it cannot parse is not its own
            old = stamp < cutoff
        elif _STALE_LATEST_TEMP.match(name) is not None:
            try:
                old = os.lstat(path).st_mtime < cutoff
            except OSError:
                continue
        else:
            continue
        if not old:
            continue
        try:
            if not stat.S_ISREG(os.lstat(path).st_mode):
                continue
            if tracked is None:
                # shortcut: the 10 s limit is a literal, probes keeps no shared constant for it;
                # upgrade if the git calls ever get one.
                listing = probes._git(
                    output_dir, *probes.LS_FILES, timeout=10.0, binary=True
                )
                tracked = set(listing.split(b"\0"))
            if os.fsencode(name) in tracked:
                continue
            os.unlink(path)
        except FileNotFoundError:
            continue
        except probes.GitCallFailed as exc:
            return (
                *failed,
                f"[sweep publish] could not remove old report: {sanitize(exc)}",
            )
        except OSError:
            failed.append(
                f"[sweep publish] could not remove old report: {sanitize(name)}"
            )
    return tuple(failed)


# --- The command -------------------------------------------------------------------------


def _objective(entry: dict) -> str:
    return str(entry.get("objective") or "")


def _is_coordinator(entry: dict, scope) -> bool:
    """The entry is the coordinator Run of this project: ``COORD-<main checkout folder name>``."""
    if scope.main is None:
        return False
    name = re.escape(scope.main.name)
    return re.match(rf"COORD-{name}(?![A-Za-z0-9._-])", _objective(entry)) is not None


def _read_order(entry: dict, scope) -> tuple[bool, bool, float]:
    """Sort key of the ledger Runs: the coordinator Run, then Runs with a running worker, then
    newest activity first; an entry without ``last_active_at`` counts as newest (issue 1699)."""
    active = probes.parse_time(entry.get("last_active_at"))
    return (
        not _is_coordinator(entry, scope),
        entry.get("live_workers") is not True,
        float("-inf") if active is None else -active.timestamp(),
    )


def _build_context(
    now: datetime,
    span: timedelta,
    checkout: Path,
    scope,
    runs: tuple[str, ...],
    *,
    guess_terminal: bool = True,
) -> tuple[SweepContext, probes.Budget]:
    """The Run binding with its Run-ledger fallback, the ``Budget`` and the ``SweepContext``.

    The lines of ``run`` between the argument checks and ``collect``, kept here so that ``run``
    and the sweep module's ``gather`` build the same context (issue 1210). A usage error and a
    ``BindingError`` pass through (exit 2); any other error carries the stage it came from.
    """
    stage = "args"
    try:
        # 25 s of the total are kept for the worktree and transcript reads (issue 1699)
        budget = probes.Budget(reserve_s=25.0)
        run_source = None
        bound: tuple[
            str, ...
        ] = ()  # explicit --run ids and ledger Runs are never bound
        exempt: tuple[str, ...] = ()
        if not runs:
            stage = "bind"
            try:
                # The engine's worker runs in ``/``: with no Orca identity the Orca CLI would pick a
                # terminal from the folder and skip the scope, so take the Run ledger instead. The two
                # tests mirror the CLI: the session id is stripped, the terminal handle is not.
                if not (guess_terminal or os.environ.get("ORCA_AGENT_SESSION_ID", "").strip() or os.environ.get("ORCA_TERMINAL_HANDLE")):  # fmt: skip
                    raise probes.BindingError("no Orca identity")
                runs = (probes.bind_run(budget),)
                bound = (runs[0],)
            except probes.BindingError as exc:
                # No --run and no bound Run: take the Run ids from the Run ledger (no Orca call).
                data = ledger.read_ledger(ledger.ledger_path(None))
                if data is None:
                    raise probes.BindingError(
                        f'{exc} run "superclaude sweep ledger" first'
                    ) from None
                # Keep a ledger Run unless every worktree id it names lies outside the project, and
                # leave out a Run idle for more than 7 days (`entry_recent`; the header counts them).
                in_scope = [e for e in data["runs"] if ledger_entry_in_scope(e, scope)]
                # A coordinator Run (``COORD-...``) is kept however old it is.
                recent = [
                    e
                    for e in in_scope
                    if ledger.entry_recent(e, now) or _objective(e).startswith("COORD-")
                ]
                recent.sort(key=lambda e: _read_order(e, scope))
                runs = tuple(entry["id"] for entry in recent)
                exempt = tuple(
                    e["id"]
                    for e in recent
                    if _is_coordinator(e, scope) or e.get("live_workers") is True
                )
                run_source = ledger.source_line(data, now, len(in_scope) - len(recent))
        last_scan = ledger.last_scan(
            ledger.ledger_path(None)
        )  # read only; None if unknown
        ctx = SweepContext(
            now,
            span,
            now - span,
            checkout,
            runs,
            run_source,
            last_scan,
            scope,
            bound,
            exempt,
        )
    except (click.UsageError, probes.BindingError):
        raise
    except Exception as exc:
        raise StageError(stage, exc) from exc
    return ctx, budget


@click.group("sweep")
def sweep_group() -> None:
    """Read-only sweep of Orca Runs, worktrees and sessions."""


sweep_group.add_command(ledger.ledger_command)


def _stdout_text(payload: str, json_version: str) -> str:
    """What ``sweep run`` prints: the version 1 payload text as is, or its compact form."""
    if json_version == "1":
        return payload
    return json.dumps(to_compact(json.loads(payload)))


@sweep_group.command("run")
@click.option(
    "--run",
    "run_ids",
    multiple=True,
    help="Orca Run id to read; repeat for several. Default: the Run bound to this terminal.",
)
@click.option(
    "--window",
    default=DEFAULT_WINDOW,
    show_default=True,
    help="Activity window: <N>h or <N>d, at most 720h or 30d.",
)
@click.option(
    "--root",
    default=None,
    help="Checkout root. Default: found from the current folder.",
)
@click.option(
    "--output",
    default=None,
    help="Report folder, <root>/.dev/sweeps/ or below. Default: <root>/.dev/sweeps/.",
)
@click.option(
    "--json-version",
    type=click.Choice(["1", "2"]),
    default="2",
    show_default=True,
    help=(
        "Object printed on standard output: 2 is compact, 1 is full. "
        "Standard output only; saved files stay version 1."
    ),
)
def run(
    run_ids: tuple[str, ...],
    window: str,
    root: str | None,
    output: str | None,
    json_version: str,
) -> None:
    """Collect, classify and publish one read-only report; print one JSON object."""
    stage = "args"
    try:
        now = datetime.now(timezone.utc).replace(microsecond=0)
        span = _parse_window(window)
        checkout = _check_root(root)
        scope = project_scope(checkout)
        runs = _check_run_ids(tuple(run_ids))
        output_dir = _check_output(
            Path(output) if output is not None else None,
            checkout,
            _input_folders(checkout),
        )
        ctx, budget = _build_context(now, span, checkout, scope, runs)
        # The collect-to-publish block lives in ``sweep/module.py``; imported here, not at the top,
        # because that module reads this one at call time (issue 1210).
        from .module import publish_report

        payload, _latest_written = publish_report(
            ctx,
            budget,
            output_dir,
            checkout,
            now,
            lambda line: click.echo(line, err=True),
        )
        stage = "output"
        click.echo(_stdout_text(payload, json_version))
    except (click.UsageError, probes.BindingError) as exc:
        click.echo(getattr(exc, "message", None) or str(exc), err=True)
        sys.exit(2)
    except _PublishError as exc:
        for line in exc.lines:
            click.echo(line, err=True)
        sys.exit(1)
    except StageError as exc:
        click.echo(f"[sweep {exc.stage}] {sanitize(exc.cause)}", err=True)
        sys.exit(1)
    except Exception as exc:  # an allowlist ValueError or any internal error
        click.echo(f"[sweep {stage}] {sanitize(exc)}", err=True)
        sys.exit(1)
