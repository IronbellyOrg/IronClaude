"""Command line shell of ``superclaude sweep`` (DESIGN 3.2, 5, 7.1).

``sweep run`` is the one impure step: it checks the arguments (exit 2), binds a Run,
calls ``probes.collect``, ``classify.classify_all`` and ``report.render`` (the pure
steps), publishes the report with ``_publish`` (a second call writes the optional
``<report stem>.json`` pair beside the report, and a failure there is one stderr line, not
an error), and prints one JSON object. ``_publish``, ``_publish_latest`` and
``_trim_history`` are the only functions in the package that write: for the default
folder ``<root>/.dev/sweeps`` only, the same JSON is swapped by rename onto the fixed
``latest.json`` (the file the observer reads) and the sweep's own timestamped reports older
than ``HISTORY_RETENTION_SECONDS`` are removed; a failure of either is one stderr line.
Exit 0 means the report was published; 1 is an
internal error with a ``[sweep <stage>]`` stderr prefix; 2 is a usage error. Only
``run`` ends the process.
"""

from __future__ import annotations

import dataclasses
import json
import os
import re
import stat
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

import click

from . import ledger, probes
from .classify import classify_all
from .models import SweepContext
from .report import render, sanitize, to_json
from .scope import ledger_entry_in_scope, project_scope

DEFAULT_WINDOW = "6h"  # FR-003, OQ-5
MAX_WINDOW_HOURS = 720  # 30 days
MAX_SUFFIX = 99  # report names: <stem>.md, then <stem>-2.md to <stem>-99.md (FR-017)
# The fixed name the observer reads (superclaude.cli.observe.sweepfile.LATEST_NAME is the same
# text; a test pins it). It is replaced by rename after every successful run.
LATEST_NAME = "latest.json"
# The one place that sets how long the sweep keeps its own timestamped reports; raise it to
# keep more history for debugging.
HISTORY_RETENTION_SECONDS = 3600
_HISTORY_NAME = re.compile(r"^(\d{8})-(\d{6})-sweep(-\d+)?\.(md|json)$")
_STALE_LATEST_TEMP = re.compile(r"^\.latest\.json\.\d+\.\d+\.tmp$")


class _PublishError(Exception):
    """A failed publication; ``lines`` are the stderr lines, already prefixed."""

    def __init__(self, *lines: str) -> None:
        super().__init__(lines[0])
        self.lines = lines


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


def _publish_latest(text: str, output_dir: Path) -> str | None:
    """Swap ``text`` onto the fixed ``latest.json`` by rename; None on success, else a reason.

    The temp file is in the same folder, written in full and ``fsync``ed, then ``os.replace``d,
    so a reader never sees a half file. A failure leaves any existing ``latest.json``
    untouched and is returned, never raised.
    """
    try:
        data = text.encode("utf-8")
    except UnicodeError as exc:
        return str(exc)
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
        os.replace(tmp, output_dir / LATEST_NAME)
    except OSError as exc:
        left = _drop_own_temp(tmp)
        reason = str(exc)
        if left:
            reason += "; " + left[0].removeprefix("[sweep publish] ")
        return reason
    return None


def _trim_history(output_dir: Path, now: datetime, retention: int) -> tuple[str, ...]:
    """Delete the sweep's own timestamped reports older than ``retention`` seconds.

    Only regular files (never a symlink or a folder) directly in ``output_dir`` whose name is
    ``<YYYYMMDD>-<HHMMSS>-sweep[-N].md|json`` and whose name time (UTC) is more than
    ``retention`` before ``now``, and a leftover ``.latest.json.<pid>.<ns>.tmp`` of a killed run
    that old by modification time. A failed delete adds one stderr line and the others go on.
    """
    cutoff = now.timestamp() - retention
    try:
        names = sorted(os.listdir(output_dir))
    except OSError as exc:
        return (f"[sweep publish] could not remove old report: {sanitize(exc)}",)
    failed: list[str] = []
    for name in names:
        path = output_dir / name
        match = _HISTORY_NAME.match(name)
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
            os.unlink(path)
        except FileNotFoundError:
            continue
        except OSError:
            failed.append(
                f"[sweep publish] could not remove old report: {sanitize(name)}"
            )
    return tuple(failed)


# --- The command -------------------------------------------------------------------------


@click.group("sweep")
def sweep_group() -> None:
    """Read-only sweep of Orca Runs, worktrees and sessions."""


sweep_group.add_command(ledger.ledger_command)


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
def run(
    run_ids: tuple[str, ...], window: str, root: str | None, output: str | None
) -> None:
    """Collect, classify and publish one read-only report; print one JSON object."""
    stage = "args"
    try:
        now = datetime.now(timezone.utc).replace(microsecond=0)
        span = _parse_window(window)
        checkout = _check_root(root)
        scope = project_scope(checkout)
        runs = _check_run_ids(tuple(run_ids))
        home = Path.home()
        state = Path(os.environ.get("XDG_STATE_HOME") or (home / ".local" / "state"))
        output_dir = _check_output(
            Path(output) if output is not None else None,
            checkout,
            (
                checkout / ".dev" / "tasks",
                home / ".claude" / "projects",
                state / "ccsession" / "orca-tabs",
            ),
        )
        budget = probes.Budget()
        run_source = None
        bound: tuple[
            str, ...
        ] = ()  # explicit --run ids and ledger Runs are never bound
        if not runs:
            stage = "bind"
            try:
                runs = (probes.bind_run(budget),)
                bound = (runs[0],)
            except probes.BindingError as exc:
                # No --run and no bound Run: take the Run ids from the Run ledger (no Orca call).
                data = ledger.read_ledger(ledger.ledger_path(None))
                if data is None:
                    raise probes.BindingError(
                        f'{exc} run "superclaude sweep ledger" first'
                    ) from None
                # Keep a ledger Run unless every worktree id it names lies outside the project.
                runs = tuple(
                    entry["id"]
                    for entry in data["runs"]
                    if ledger_entry_in_scope(entry, scope)
                )
                run_source = ledger.source_line(data, now)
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
        )
        stage = "collect"
        collected = probes.collect(ctx, runs, checkout, budget)
        if run_source is not None and collected.trusted_runs is not None:
            # Only the Runs collect trusted are printed (header line and JSON scope.runs).
            ctx = dataclasses.replace(ctx, runs=collected.trusted_runs)
        stage = "classify"
        result = classify_all(collected, ctx)
        stage = "render"
        text = render(result, ctx)
        stage = "publish"
        report = _publish(text, output_dir, now)
        stage = "output"
        payload = json.dumps(to_json(result, ctx, str(report)))
        try:  # the JSON pair is optional: a failure here never fails a good report
            _publish(payload + "\n", output_dir, now, pair_with=report)
        except _PublishError as exc:
            reason = "; ".join(
                line.removeprefix("[sweep publish] ") for line in exc.lines
            )
            click.echo(f"[sweep publish] json file not written: {reason}", err=True)
        if output_dir == (checkout / ".dev" / "sweeps").resolve():
            # Only the default folder gets latest.json and the trim: a folder given by --output
            # below it is a place a person may keep reports, and the observer does not read it.
            problem = _publish_latest(payload + "\n", output_dir)
            if problem is not None:
                click.echo(
                    f"[sweep publish] latest file not written: {problem}", err=True
                )
            else:  # the history never shrinks while the current file is stale
                for line in _trim_history(output_dir, now, HISTORY_RETENTION_SECONDS):
                    click.echo(line, err=True)
        click.echo(payload)
    except (click.UsageError, probes.BindingError) as exc:
        click.echo(getattr(exc, "message", None) or str(exc), err=True)
        sys.exit(2)
    except _PublishError as exc:
        for line in exc.lines:
            click.echo(line, err=True)
        sys.exit(1)
    except Exception as exc:  # an allowlist ValueError or any internal error
        click.echo(f"[sweep {stage}] {sanitize(exc)}", err=True)
        sys.exit(1)
