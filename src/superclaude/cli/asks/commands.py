"""``superclaude asks``: relay open worker asks and keep the safety net installed (issue 980)."""

from __future__ import annotations

import functools
import json
import sys
from datetime import datetime, timezone

import click

from superclaude.cli.sweep import ledger as run_ledger
from superclaude.cli.sweep.ledger import LockTimeout, orca_runner

from . import net, relay, store


def _now() -> datetime:
    return datetime.now(timezone.utc).replace(microsecond=0)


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
    help="Orca Run id to scan and send to. Default: the Run bound to this terminal.",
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
    sweep = functools.partial(relay.run_sweep, run_opt)
    if mode == "check":
        sys.exit(relay.check(now, ledger_file, run_ledger_file, sweep))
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
    result = net.install_net(orca_runner, workspace, dry_run)
    click.echo(json.dumps(result, indent=1))
    sys.exit(0 if result["status"] != "failed" else 1)


@asks_group.command("net-status")
def net_status_command() -> None:
    """Say whether the automation exists and when the last complete scan was; exit 1 on a lapse."""
    result = net.net_status(
        orca_runner, run_ledger.last_scan(run_ledger.ledger_path(None)), _now()
    )
    click.echo(json.dumps(result, indent=1))
    healthy = (
        result["installed"] is True
        and result["enabled"] is not False
        and result["lapsed"] is False
    )
    sys.exit(0 if healthy else 1)
