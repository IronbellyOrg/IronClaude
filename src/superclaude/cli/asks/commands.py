"""``superclaude asks``: relay open worker asks and keep the safety net installed (issue 980)."""

from __future__ import annotations

import functools
import json
import sys
import time
from datetime import datetime, timezone

import click

from superclaude.cli.engine.orca import orca_runner
from superclaude.cli.engine.state import LockTimeout
from superclaude.cli.sweep import ledger as run_ledger
from superclaude.cli.sweep import probes

from . import module as ask_module
from . import net, relay, store
from .policy import ASK_CONTROL, checked_runner

# The control-plane runner: checks the argv against ``ASK_CONTROL``, then calls ``orca_runner`` as
# this module names it at that moment (so a test that patches ``commands.orca_runner`` still lands).
control_runner = checked_runner(ASK_CONTROL, lambda: orca_runner)

# ``probes.bind_run`` raises one error class for two cases; only this message start is a confirmed
# "no Run bound" (the other starts "Orca unavailable"). A test pins the real wording.
NO_BINDING_PREFIX = "no Run bound"

# The automation kills ``--check`` at ``net.PRECHECK_TIMEOUT_S``. Resolving a fresh session's Run
# takes up to 10 s (``run-current``) + ``relay.ORIGIN_TIMEOUT_S`` + 30 s (``run-list``), so the sweep
# gets what is left of this budget, never less than ``MIN_SWEEP_S``. A sweep cut short is a failed
# scan, and ``check`` fails open on it (exit 0, run the agent). After the sweep ``check`` can wait
# on two separate locks in turn (the ask ledger, then the run ledger), each up to
# ``LOCK_TIMEOUT_SECONDS``; the budget keeps room for both. The automation counts its limit from
# process start, but ``relay_command`` starts its clock after the interpreter and the imports are up
# (issue 1324 item e), so the budget also keeps ``STARTUP_ALLOWANCE_S`` for that start-up.
# shortcut: fixed allowance, upgrade to a measured process age if start-up is seen to exceed it
STARTUP_ALLOWANCE_S = 10
CHECK_BUDGET_S = (
    net.PRECHECK_TIMEOUT_S - STARTUP_ALLOWANCE_S - 2 * run_ledger.LOCK_TIMEOUT_SECONDS
)
MIN_SWEEP_S = 30
_monotonic = time.monotonic


def _now() -> datetime:
    return datetime.now(timezone.utc).replace(microsecond=0)


def _resolve_run(run_opt: str | None) -> tuple[str | None, str]:
    """The Run id to hand the sweep, and a diagnostic when no scan or send may happen.

    Explicit ``--run`` wins and makes no Orca call. Next comes the Run bound to this terminal:
    the sweep binds it itself, so no id is passed. Only a confirmed "no Run bound" goes on to the
    read-only project lookup of ``COORD-<repo>``; an unreadable binding stops here, so a failed
    read can never send to the project Run instead of the bound one.
    """
    if run_opt:
        return run_opt, ""
    try:
        probes.bind_run(probes.Budget())
    except probes.BindingError as exc:
        if not str(exc).startswith(NO_BINDING_PREFIX):
            return None, str(exc)
        found = relay.discover_project_run()
        return found.run_id, found.message
    return None, ""


@click.group("asks")
def asks_group() -> None:
    """Relay open asks from worker terminals and keep the ask safety net installed."""


@asks_group.command("relay")
@click.option(
    "--check",
    "mode",
    flag_value="check",
    help="Precheck: exit 0 to run the relay agent.",
)
@click.option(
    "--send", "mode", flag_value="send", help="Relay every unrelayed ask once."
)
@click.option("--ledger", "ledger_opt", default=None, help="Ask ledger file.")
@click.option(
    "--run",
    "run_opt",
    default=None,
    help="Orca Run id to scan and send to. Default: the Run bound to this terminal, else the one "
    "Run whose objective starts with COORD-<repo> (the repo name from the origin remote); with "
    "none or several, nothing is sent.",
)
def relay_command(
    mode: str | None, ledger_opt: str | None, run_opt: str | None
) -> None:
    """Scan the sweep for open asks. --check is the precheck; --send relays them."""
    if mode is None:
        raise click.UsageError("pass --check or --send")
    ledger_file = store.store_path(ledger_opt)
    run_ledger_file = run_ledger.ledger_path(None)
    now = _now()
    started = _monotonic()
    run_id, problem = _resolve_run(run_opt)
    if problem:
        if mode == "check":  # fail open: an unresolved Run is never "nothing to relay"
            click.echo(problem, err=True)
            sys.exit(0)
        summary = {"scan": "failed", "relayed": [], "failed": [], "skipped": []}
        click.echo(json.dumps({**summary, "reason": problem}, indent=1))
        sys.exit(1)
    sweep = functools.partial(relay.run_sweep, run_id)
    if mode == "check":
        left = CHECK_BUDGET_S - (_monotonic() - started)
        sys.exit(
            ask_module.run_check(
                now,
                started + CHECK_BUDGET_S,
                ledger_file,
                run_ledger_file,
                run_id,
                min(relay.SWEEP_TIMEOUT_S, max(left, MIN_SWEEP_S)),
            )
        )
    try:
        summary = relay.send(now, ledger_file, run_ledger_file, sweep)
    except LockTimeout as exc:
        click.echo(f"lock-timeout: {exc}", err=True)
        sys.exit(3)
    click.echo(json.dumps(summary, indent=1))
    sys.exit(0 if summary["scan"] != "failed" and not summary["failed"] else 1)


@asks_group.command("install-net")
@click.option(
    "--workspace",
    required=True,
    help="The coordinator's worktree selector, e.g. path:/x.",
)
@click.option("--dry-run", is_flag=True, help="Print the Orca command; create nothing.")
def install_net_command(workspace: str, dry_run: bool) -> None:
    """Create the recurring Orca automation when it is absent. Needs the owner's go in chat first."""
    result = net.install_net(control_runner, workspace, dry_run)
    click.echo(json.dumps(result, indent=1))
    sys.exit(0 if result["status"] != "failed" else 1)


@asks_group.command("net-status")
def net_status_command() -> None:
    """Say whether the automation exists and when the last complete scan was; exit 1 on a lapse."""
    result = net.net_status(
        control_runner, run_ledger.last_scan(run_ledger.ledger_path(None)), _now()
    )
    click.echo(json.dumps(result, indent=1))
    healthy = (
        result["installed"] is True
        and result["enabled"] is not False
        and result["lapsed"] is False
    )
    sys.exit(0 if healthy else 1)
