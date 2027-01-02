"""The ``superclaude issue-watch`` command group (design sections 4.1, 5.2, 10.2).

Part 1: the group, the shared ``--config`` option, ``build_deps`` and the verbs
``once``, ``status``, ``check-config`` and ``init-state``. Part 2: ``reset``
(design 4.1, DF-03, DF-04, DF-57). Part 3: the read-only ``slo`` verb, which
prints the four service-level numbers of every audit file (design 10.3, issue
820). This module only
sequences calls into the package and maps results to exit codes; it holds no
business logic and never imports ``subprocess`` (every command runs through
``runner.SubprocessRunner``). It never catches ``SystemExit`` or
``BaseException`` around a cycle.
"""

from __future__ import annotations

import json
import os
import re
import shlex
import shutil
import socket
import sys
from datetime import datetime
from pathlib import Path
from typing import NoReturn
from uuid import uuid4

import click

from . import audit, cycle, defaults, dispatch, generate, notice, read_token, record
from .launch import MAX_ISSUE_NUMBER, OrcaLauncher, find_orca
from .record import FileStore, LockError, LockHeld, StoreError
from .runner import LAUNCH_STDERR_CAP_BYTES, Runner, SubprocessRunner

_DEFAULT_CONFIG = "~/.config/superclaude/issue-watch.json"

# Exit codes of design 4.3 that this module returns itself.
_EXIT_UNHEALTHY = 1
_EXIT_CRASH = 1  # [PROPOSAL] C-3: an unexpected exception out of the cycle
_EXIT_CONFIG = 2
_EXIT_STORE = 6
_EXIT_LOCK_HELD = 75


def _expand_config(ctx: click.Context, param: click.Parameter, value: Path) -> Path:
    """Expand a leading ``~`` in the default and in a passed value (DF-13)."""
    try:
        return value.expanduser()
    except RuntimeError:  # no home directory can be resolved
        raise click.BadParameter("cannot expand ~: no home directory") from None


def _config_option(func):
    """The shared ``--config`` option; the file need not exist (it is exit 2)."""
    return click.option(
        "--config",
        "config_path",
        type=click.Path(path_type=Path),
        default=_DEFAULT_CONFIG,
        show_default=True,
        callback=_expand_config,
        help="Path of the JSON configuration file.",
    )(func)


def build_deps(config: cycle.Config) -> cycle.Deps:
    """Build the real ``Deps`` for one cycle (design 5.4, DF-45)."""
    env_for = read_token.env_for(_read_token())
    runner = SubprocessRunner(env_for=env_for)
    return cycle.Deps(
        runner=runner,
        store=FileStore(config.state_dir),
        launcher=OrcaLauncher(
            SubprocessRunner(LAUNCH_STDERR_CAP_BYTES, env_for=env_for)
        ),
        clock=cycle.SystemClock(),
        audit=audit.AuditLog(config.state_dir),
        config=config,
        which=shutil.which,
        host=socket.gethostname(),
    )


def _make_runner() -> Runner:
    """The one place the real runner of ``run-all`` is made (tests replace it)."""
    return SubprocessRunner(env_for=read_token.env_for(_read_token()))


def _make_login_runner() -> Runner:
    """A runner that reads as the ``gh`` login, never with the token."""
    return SubprocessRunner(env_for=read_token.env_for(None))


def _config_exit(exc: cycle.ConfigError) -> NoReturn:
    """Write the stderr audit fallback and a one-line message; exit 2.

    The exit is the reason's own code from the table: 2 for every configuration,
    worktree, platform and approvers-text refusal, 3 for ``approvers_unreadable``.
    """
    code = cycle.exit_for(exc.reason)
    audit.stderr_fallback(exc.reason, code)
    click.echo(f"issue-watch: {exc.reason}: {exc.detail}", err=True)
    sys.exit(code)


def _read_token() -> read_token.ReadToken | None:
    """The optional read-only token; one that cannot be used is exit 2 (issue 815)."""
    try:
        return read_token.load()
    except read_token.TokenError as exc:  # the message names the source only
        _config_exit(cycle.ConfigError("config_invalid", str(exc)))


def _load_config(config_path: Path, *, platform: bool = True) -> cycle.Config:
    """Check the platform (unless ``platform`` is False) and load the config."""
    try:
        if platform:
            cycle.check_platform()
        return cycle.load_config(config_path)
    except cycle.ConfigError as exc:
        _config_exit(exc)


@click.group("issue-watch")
def issue_watch_group():
    """Poll GitHub for approved issues and start one Orca claim session each.

    Run `once` from a timer. `status`, `slo` and `check-config` are read-only;
    `init-state` creates the state directory; `reset` forfeits a guarantee.

    Examples:

    \b
        superclaude issue-watch check-config
        superclaude issue-watch init-state
        superclaude issue-watch once --dry-run
        superclaude issue-watch status --json
        superclaude issue-watch slo --json
    """


@issue_watch_group.command("once")
@click.option(
    "--dry-run",
    is_flag=True,
    help="Read and decide, but write no store and never call Orca.",
)
@_config_option
def once_command(dry_run: bool, config_path: Path) -> None:
    """Run one poll cycle and exit with its code (design 4.3)."""
    config = _load_config(config_path)
    try:
        deps = build_deps(config)
        # One 240 s limit for the cycle and the notice step after it (issue 775).
        deadline = cycle.Deadline(deps.clock)
        result = cycle.run_cycle(deps, dry_run, deadline)
    except Exception as exc:  # never SystemExit, KeyboardInterrupt or BaseException
        # [PROPOSAL] (Gate C fix C-3, executor decision): reason cycle_crashed,
        # exit 1. The lock is already released by its context manager. Only the
        # exception class name is printed, never its message (it may hold text).
        audit.stderr_fallback("cycle_crashed", _EXIT_CRASH)
        click.echo(f"issue-watch: cycle_crashed: {type(exc).__name__}", err=True)
        sys.exit(_EXIT_CRASH)
    if not dry_run and result.cancelled_approvals:
        # Tell the approver (issue 775). The cycle's exit code does not gate this,
        # and a failure here changes neither the exit code nor any line on stdout.
        try:
            notice.send_due(
                cancelled=result.cancelled_approvals,
                own_login=result.own_login,
                cycle_id=result.cycle_id,
                host=deps.host,
                repo=config.repo,
                state_dir=config.state_dir,
                store=deps.store,
                log=deps.audit,
                runner=deps.runner,
                clock=deps.clock,
                timeout_for=lambda: deadline.timeout_for(cycle.GH_TIMEOUT_S),
            )
        except Exception as exc:  # only the class name, never the message
            click.echo(f"issue-watch: notice_failed: {type(exc).__name__}", err=True)
    click.echo(f"cycle: {result.reason}")
    click.echo(f"exit: {result.exit_code}")
    # One line each, only the number: the dispatcher reads these from a child's output (R26).
    if result.launched_issue is not None:
        click.echo(f"launched: {result.launched_issue}")
    if result.attempted_issue is not None:
        click.echo(f"attempted: {result.attempted_issue}")
    if dry_run:
        if result.probe is not None:
            click.echo(f"probe: {result.probe}")
        if result.would_launch is not None:
            click.echo(f"would_launch: {result.would_launch}")
    sys.exit(result.exit_code)


def _evidence_tag(evidence: str, ignored: int = 0) -> str:
    """The `` [evidence: <token>]`` suffix of a status line; empty for ``complete``.

    ``ignored`` (the skips line only) adds ``; ignored lines: <n>`` when above 0.
    """
    if evidence == "complete":
        return ""
    if ignored > 0:
        return f" [evidence: {evidence}; ignored lines: {ignored}]"
    return f" [evidence: {evidence}]"


def _print_status(report: dict) -> None:
    """The text form of ``status`` (design 10.2)."""
    age = report["last_completed_cycle_age_seconds"]
    click.echo(f"healthy: {'yes' if report['healthy'] else 'no'}")
    click.echo(f"last completed cycle age: {'never' if age is None else f'{age}s'}")
    click.echo(f"disabled since: {report['disabled_since'] or 'no'}")
    click.echo(f"next permitted at: {report['next_permitted_at'] or 'now'}")
    click.echo(f"day cap used: {report['day_cap_used']}")
    streak = report["cycle_streak"]
    streak_line = f"bad cycles in a row: {streak['count']}"
    if streak["alert"]:
        streak_line += " (alert)"
    if streak["evidence"] != "complete":
        streak_line += f" [evidence: {streak['evidence']}]"
    click.echo(streak_line)
    roles = report.get("approver_roles_warning")
    if roles is not None:
        line = f"approver roles unreadable: {roles['role_read_kind']}"
        if roles["wait_s"] is not None:
            line += f" (wait {roles['wait_s']}s)"
        click.echo(line)
    discovery = report["last_discovery"]
    count = discovery["count"]
    line = f"last discovery: {'unknown' if count is None else count}"
    if discovery["sample"] == "previous":
        line += ", previous sample"
    if discovery["warning"]:
        line += f" (warning: {cycle.DISCOVERY_WARN} or more)"
    click.echo(line + _evidence_tag(discovery["evidence"]))
    skips = report["skip_counts"]
    by_reason = skips["by_reason"]
    if by_reason is None:
        shown = "unknown"
    else:
        shown = ", ".join(f"{k}={by_reason[k]}" for k in sorted(by_reason)) or "none"
    click.echo(
        f"skips in audit tail: {shown}"
        + _evidence_tag(skips["evidence"], skips["ignored_lines"])
    )
    counts = report["counts"]
    click.echo(
        "counts: " + (", ".join(f"{k}={counts[k]}" for k in sorted(counts)) or "none")
    )
    click.echo(f"stale: {len(report['stale'])}")
    for item in report["stale"]:
        click.echo(
            f"  issue {item['issue']} {item['state']} {item['last_reason']}"
            f" updated {item['updated_at']}"
        )
    click.echo(f"blocked: {len(report['blocked'])}")
    for item in report["blocked"]:
        click.echo(
            f"  issue {item['issue']}: marked blocked {item['updated_at']}; the cause"
            " is not proven. Confirm that no claim session runs, then"
            f" reset {item['issue']} --forfeit-guarantee"
        )
    click.echo(f"retry: {len(report['retry'])}")
    for item in report["retry"]:
        click.echo(f"  issue {item['issue']}: run from {item['cwd']}")
        line = f"    retry {item['retry_state']}"
        if item["retry_at"] is not None:
            line += f" at {item['retry_at']}"
        if item["retry_reason"] is not None:
            line += f" ({item['retry_reason']})"
        click.echo(line)
        if item["retry_state"] == "closed":
            click.echo(
                "    the one retry is closed: inspect the session in Orca first;"
                f" run `reset {item['issue']} --forfeit-guarantee` only after"
                " confirming that no session runs"
            )
        elif item["argv"] is None:
            click.echo("    (no claim prompt was recorded for this launch)")
        else:
            click.echo(f"    {shlex.join(item['argv'])}")
            click.echo("    run it on the host that launched, as the same user")
            click.echo("    wait until the first session has settled")
            click.echo(
                "    check the session list first: an id the host never saw"
                " starts a new session"
            )
            click.echo(
                "    the automatic path's approval and stage re-checks are not"
                " applied to a hand replay"
            )


@issue_watch_group.command("status")
@click.option("--json", "as_json", is_flag=True, help="Print the report as JSON.")
@_config_option
def status_command(as_json: bool, config_path: Path) -> None:
    """Report health, counts, stale entries and retry commands (read-only)."""
    config = _load_config(config_path, platform=False)
    clock = cycle.SystemClock()
    try:
        report = cycle.status_report(
            FileStore(config.state_dir), audit.AuditLog(config.state_dir), clock.now()
        )
    except StoreError as exc:
        click.echo(f"issue-watch: {exc.reason}", err=True)
        sys.exit(_EXIT_STORE)
    if as_json:
        click.echo(json.dumps(report, indent=2, sort_keys=True))
    else:
        _print_status(report)
    sys.exit(
        _EXIT_UNHEALTHY
        if not report["healthy"] or report["cycle_streak"]["alert"]
        else 0
    )


def _print_slo(report: dict) -> None:
    """The text form of ``slo``: one ``key: value`` line per report key (design 10.3)."""

    def number(value: float | None, spec: str) -> str:
        return "none" if value is None else format(value, spec)

    click.echo(
        f"approval_to_launch_p95_s: {number(report['approval_to_launch_p95_s'], 'g')}"
    )
    click.echo(f"cycle_exit0_share: {number(report['cycle_exit0_share'], '.4f')}")
    click.echo(
        "claimed_within_lease_share: "
        f"{number(report['claimed_within_lease_share'], '.4f')}"
    )
    click.echo(f"stale_count: {report['stale_count']}")
    click.echo(f"window_days: {report['window_days']}")
    click.echo(f"evidence: {report['evidence']}")
    click.echo(f"lines_read: {report['lines_read']}")
    click.echo(f"skipped_lines: {report['skipped_lines']}")
    click.echo(f"files_read: {', '.join(report['files_read']) or 'none'}")
    click.echo(f"oldest_line_ts: {report['oldest_line_ts'] or 'none'}")
    click.echo(f"read_error: {report['read_error'] or 'none'}")


@issue_watch_group.command("slo")
@click.option("--json", "as_json", is_flag=True, help="Print the report as JSON.")
@_config_option
def slo_command(as_json: bool, config_path: Path) -> None:
    """Report the four service-level numbers over every audit file (read-only).

    Exit 0 whenever the report could be computed (it is a report, not an alert);
    2 for an invalid configuration; 6 for an unreadable or missing store.
    """
    config = _load_config(config_path, platform=False)
    clock = cycle.SystemClock()
    try:
        report = cycle.slo_report(
            FileStore(config.state_dir), audit.AuditLog(config.state_dir), clock.now()
        )
    except StoreError as exc:
        click.echo(f"issue-watch: {exc.reason}", err=True)
        sys.exit(_EXIT_STORE)
    if as_json:
        click.echo(json.dumps(report, indent=2, sort_keys=True))
    else:
        _print_slo(report)


@issue_watch_group.command("check-config")
@click.option(
    "--roles",
    "roles",
    is_flag=True,
    help="Read the repository roster and report who gains or loses authority.",
)
@_config_option
def check_config_command(roles: bool, config_path: Path) -> None:
    """Validate the configuration, worktree and approvers list; write nothing.

    Reads the roster from GitHub only with --roles or when approver_roles is on. A
    config with approvers_source and approver_roles off reads the list from GitHub
    once (one call), and says which commit it read and whether the saved copy stood
    in for it. With roles on the retired source is ignored, and a note says so.
    """
    config = _load_config(config_path)
    token = _read_token()
    source = config.approvers_source
    try:
        static_ids = cycle.validate_setup(config)
        if token is not None:
            # the cancelled-approval comment is posted by the login and matched by it
            account = generate.account_id(_make_runner())
            if account is None or account != generate.account_id(_make_login_runner()):
                raise cycle.ConfigError(
                    "config_invalid",
                    "the read token and the gh login are not shown to be one account",
                )
        if config.approvers_file is not None:
            mtime, _ = cycle.approvers_summary(
                config.approvers_file, allow_empty=config.approver_roles
            )
        elif source is not None:
            got = cycle.load_approvers(
                config,
                _make_runner(),
                lambda: cycle.GH_TIMEOUT_S,
                cycle.SystemClock().now(),
                write_cache=False,
            )
            static_ids = got.ids
    except cycle.ConfigError as exc:
        _config_exit(exc)
    click.echo("configuration is valid")
    click.echo(f"state_dir: {config.state_dir}")
    if token is not None:
        click.echo(f"poll_read_token: {token.source}")
    if config.retired_source_ignored:
        click.echo("note: approvers_source ignored (retired IronClaude list)")
    if config.approvers_file is not None:
        click.echo(f"approvers_file mtime: {mtime}")
    elif source is not None:
        click.echo(f"approvers_source: {source.repo}@{source.branch}:{source.path}")
        click.echo(f"approvers_commit: {got.commit}")
        origin = "fresh" if got.origin == "fresh" else f"stale ({got.age_s}s)"
        click.echo(f"approvers_origin: {origin}")
    for line in cycle.roster_report(
        config,
        static_ids,
        _make_runner(),
        lambda: cycle.GH_TIMEOUT_S,
        read=roles or config.approver_roles,
    ):
        click.echo(line)


@issue_watch_group.command("init-state")
@_config_option
def init_state_command(config_path: Path) -> None:
    """Create the state directory, store and lock; refuse if a store exists."""
    config = _load_config(config_path)
    try:
        record.init_state(config.state_dir, cycle.SystemClock().now())
    except record.StateExists:
        click.echo("issue-watch: a store already exists; nothing changed", err=True)
        sys.exit(_EXIT_STORE)
    except StoreError as exc:
        click.echo(f"issue-watch: {exc.reason}", err=True)
        sys.exit(_EXIT_STORE)
    click.echo(f"state created: {config.state_dir}")


def _refuse_reset(message: str) -> NoReturn:
    """A usage error found before ``state_dir`` is known: fallback line, exit 2."""
    audit.stderr_fallback("reset_refused", _EXIT_CONFIG)
    click.echo(f"issue-watch: {message}", err=True)
    sys.exit(_EXIT_CONFIG)


def _save(store: FileStore, doc: record.StoreDoc) -> None:
    """Save ``doc``; a failed write is ``state_dir_unwritable`` (design 7.6)."""
    try:
        store.save(doc)
    except OSError:
        raise StoreError("state_dir_unwritable") from None


def _reset_locked(
    store: FileStore, issue: int | None, now: datetime, wait_file: Path
) -> tuple[str, int]:
    """Load, check, change and save under the lock (DF-57 order).

    Returns the audit reason and the exit code. A refusal writes no store. The
    store is saved before the wait file is removed, so a failed removal ends as
    an error with the store already cleared.
    """
    try:
        doc = store.load()
        if issue is None:
            _save(store, record.reset_rate_limit(doc))
            try:
                wait_file.unlink(missing_ok=True)
                # or a later read wait with the same second would count as a guess
                (store.state_dir / record.GUESSED_WAIT_FILE).unlink(missing_ok=True)
            except OSError:
                raise StoreError("state_dir_unwritable") from None
            return "operator_reset", 0
        try:
            changed = record.reset_entry(doc, issue, now)
        except record.TransitionError:
            return "reset_refused", _EXIT_CONFIG
        _save(store, changed)
        return "operator_reset", 0
    except StoreError as exc:
        return exc.reason, _EXIT_STORE


def _write_reset(
    log: audit.AuditLog,
    stamp: dict,
    issue: int | None,
    reason: str,
    code: int,
    *,
    rotate: bool,
) -> None:
    """Write the ONE audit line of this exit; never a ``cycle`` line (DF-03)."""
    if reason == "state_dir_unwritable":
        audit.stderr_fallback(reason, code, ts=stamp["ts"], host=stamp["host"])
        return
    if reason == "operator_reset" and issue is not None:
        line = audit.decision_line(**stamp, reason=reason, issue=issue)
    else:
        line = audit.warning_line(
            **stamp, reason=reason, issue=issue if reason == "reset_refused" else None
        )
    try:
        if rotate:
            log.rotate_if_needed()
        log.append(line)
    except OSError:
        audit.stderr_fallback(reason, code, ts=stamp["ts"], host=stamp["host"])


@issue_watch_group.command("reset")
@click.argument("issue", type=click.IntRange(1, MAX_ISSUE_NUMBER), required=False)
@click.option(
    "--forfeit-guarantee",
    is_flag=True,
    help="Required with ISSUE: allow that issue to be launched a second time.",
)
@click.option(
    "--rate-limit",
    is_flag=True,
    help="Clear next_permitted_at and the sweep's account wait instead of resetting an issue.",
)
@click.option(
    "--state-dir",
    type=click.Path(path_type=Path),
    default=generate.DEFAULT_STATE_DIR,
    show_default=True,
    callback=_expand_config,
    help="With --rate-limit: the run-all state folder that holds the account rate wait.",
)
@_config_option
def reset_command(
    issue: int | None,
    forfeit_guarantee: bool,
    rate_limit: bool,
    state_dir: Path,
    config_path: Path,
) -> None:
    """Forfeit the launch guarantee of one issue, or clear the rate limit.

    Use `reset ISSUE --forfeit-guarantee` (only for an abandoned or unknown
    issue) or `reset --rate-limit`, never both and never neither.

    `--rate-limit` also removes the account wait of `run-all`. Another
    repository that still holds its own wait can write it again.

    For an issue that `status` lists as blocked, the cause is not proven: confirm
    that no claim session runs before `reset ISSUE --forfeit-guarantee`.
    Resetting a blocked entry gives its start back.

    Examples:

    \b
        superclaude issue-watch reset 42 --forfeit-guarantee
        superclaude issue-watch reset --rate-limit
    """
    by_issue = issue is not None
    if by_issue == rate_limit:
        _refuse_reset("reset needs ISSUE --forfeit-guarantee or --rate-limit, not both")
    if by_issue and not forfeit_guarantee:
        _refuse_reset(f"reset {issue} needs --forfeit-guarantee")
    config = _load_config(config_path)
    store = FileStore(config.state_dir)
    log = audit.AuditLog(config.state_dir)
    now = cycle.SystemClock().now()
    stamp = {
        "ts": cycle.format_utc(now),
        "host": socket.gethostname(),
        "login": None,
        "cycle_id": uuid4().hex,
        "dry_run": False,
    }
    try:
        with store.lock():
            reason, code = _reset_locked(
                store, issue, now, dispatch.rate_wait_path(state_dir)
            )
            _write_reset(log, stamp, issue, reason, code, rotate=True)
    except LockHeld:
        reason, code = "lock_held", _EXIT_LOCK_HELD
        _write_reset(log, stamp, issue, reason, code, rotate=False)
    except LockError as exc:
        reason, code = exc.reason, _EXIT_STORE
        _write_reset(log, stamp, issue, reason, code, rotate=False)
    if code == 0:
        if by_issue:
            click.echo(f"issue {issue} may now be launched a second time")
        else:
            click.echo("rate limit cleared")
    elif reason == "reset_refused":
        click.echo(
            f"issue-watch: reset refused: issue {issue} has no abandoned or "
            "unknown entry; nothing changed",
            err=True,
        )
    else:
        click.echo(f"issue-watch: {reason}", err=True)
    sys.exit(code)


# --- run-all: the dispatcher over every Orca repository (plan Task 25) -----------------------

_SAFE_NAME = re.compile(r"[^A-Za-z0-9._-]")
_CHILD_OK_EXITS = (0, 5, 75)  # clean, rate limited (a wait, not a fault), lock held


def _name(value: str) -> str:
    """A repo name for a report line: only letters, digits, dot, dash and underscore."""
    return _SAFE_NAME.sub("?", value)[:100] or "?"


def _child_line(child: dispatch.ChildResult) -> str:
    if child.killed:
        return f"{_name(child.name)}: killed {child.reason}"
    text = (
        f"{_name(child.name)}: ran {child.reason or 'no_reason'} exit={child.exit_code}"
    )
    if child.launched is not None:
        text += f" launched={child.launched}"
    if child.attempted is not None:
        text += f" attempted={child.attempted}"
    return text


def _report(result: dispatch.SweepResult, dry_run: bool) -> tuple[list[str], int]:
    """The lines of one sweep (repo, result, reason) and an overall line; plus the exit code."""
    lines: list[str] = []
    for child in result.children:
        lines.append(_child_line(child))
    for name in result.would_generate:
        lines.append(f"{_name(name)}: would_generate")
    for name in result.would_run:
        lines.append(f"{_name(name)}: would_run")
    for item in result.skipped:
        line = f"{_name(item.name)}: skipped {item.reason}"
        if item.reason == "foreign_owner":
            line += f": {dispatch.SKIP_REASONS['foreign_owner']}"
        lines.append(line)
    for name in result.generated:
        lines.append(f"{_name(name)}: generated")
    unhealthy = any(
        c.killed or c.exit_code not in _CHILD_OK_EXITS for c in result.children
    )
    # a config that is refused stays refused until a person fixes it
    refused = any(
        s.reason in ("config_invalid", "config_unreadable", "repo_mismatch")
        for s in result.skipped
    )
    if not result.ok:
        overall, code = f"sweep: error {result.error}", _EXIT_UNHEALTHY
    elif refused:
        overall = "sweep: unhealthy (a config was refused)"
        code = _EXIT_UNHEALTHY
    elif result.waiting_until is not None:
        overall = f"sweep: waiting until {cycle.format_utc(result.waiting_until)}"
        code = 0
    elif unhealthy:
        overall, code = "sweep: unhealthy (a child failed)", _EXIT_UNHEALTHY
    else:
        overall, code = "sweep: clean", 0
    if dry_run:
        overall += " (dry run)"
    lines.append(overall)
    return lines, code


@issue_watch_group.command("run-all")
@click.option(
    "--dry-run",
    is_flag=True,
    help="List the repos and the decision for each; take no lock and write or start nothing.",
)
@click.option(
    "--config-dir",
    type=click.Path(path_type=Path),
    default=generate.DEFAULT_CONFIG_DIR,
    show_default=True,
    callback=_expand_config,
    help="Holds issue-watch-defaults.json and issue-watch.d/.",
)
@click.option(
    "--state-dir",
    type=click.Path(path_type=Path),
    default=generate.DEFAULT_STATE_DIR,
    show_default=True,
    callback=_expand_config,
    help="Holds the loop lock, the rotation file and the account rate wait.",
)
@click.option(
    "--worktrees-dir",
    type=click.Path(path_type=Path),
    default=generate.WORKTREES_DIR,
    show_default=True,
    callback=_expand_config,
    help="Holds <repo>/Coordinator for each repo.",
)
@click.option(
    "--orca", default=None, help="Absolute path of the Orca CLI (cron has no PATH)."
)
@click.option(
    "--superclaude",
    "superclaude_path",
    default=None,
    help="Absolute path of this program (default: the one that is running).",
)
def run_all_command(
    dry_run: bool,
    config_dir: Path,
    state_dir: Path,
    worktrees_dir: Path,
    orca: str | None,
    superclaude_path: str | None,
) -> None:
    """Run one sweep over every Orca repository: one `once` child per enabled repo."""
    try:
        cycle.check_platform()
        loaded = defaults.load_defaults(config_dir)
    except cycle.ConfigError as exc:
        _config_exit(exc)
    runner = _make_runner()
    orca_path = orca or find_orca(runner, which=shutil.which, timeout=10.0)
    own = (
        superclaude_path or shutil.which("superclaude") or os.path.abspath(sys.argv[0])
    )
    for label, value in (("orca", orca_path), ("superclaude", own)):
        if not value or not os.path.isabs(value):
            _config_exit(
                cycle.ConfigError(
                    "config_invalid",
                    f"{label} was not found; pass --{label} <absolute path>",
                )
            )
    base = generate.Base(config_dir, state_dir, worktrees_dir)
    # An expired token would only make every repository be skipped in a sweep that
    # still ends clean, so one read checks for a refusal first (issue 815). During a
    # stored account rate wait nothing calls GitHub.
    if (
        _read_token() is not None
        and dispatch.pending_rate_wait(base, cycle.SystemClock().now()) is None
        and generate.account_refused(runner)
    ):
        _config_exit(
            cycle.ConfigError(
                "gh_auth_failed",
                "GitHub refused the read token; is it expired or revoked?",
            )
        )
    args = dict(
        orca=orca_path,
        superclaude=own,
        defaults=loaded,
        base=base,
        deps_factory=build_deps,
        dry_run=dry_run,
    )
    try:
        if dry_run:
            result = dispatch.run_sweep(runner, **args)  # type: ignore[arg-type]
        else:
            with dispatch.loop_lock(base):
                result = dispatch.run_sweep(runner, **args)  # type: ignore[arg-type]
    except dispatch.LoopLockHeld:
        click.echo("issue-watch: run-all: another sweep holds the loop lock", err=True)
        sys.exit(_EXIT_LOCK_HELD)
    lines, code = _report(result, dry_run)
    for line in lines:
        click.echo(line)
    sys.exit(code)
