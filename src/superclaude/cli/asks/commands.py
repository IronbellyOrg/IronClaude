"""``superclaude asks``: relay open worker asks by hand and retire the old automation (issues 980, 1399)."""

from __future__ import annotations

import functools
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import click

from superclaude.cli.engine.orca import orca_runner
from superclaude.cli.engine.state import LockTimeout
from superclaude.cli.sweep import ask_format, probes
from superclaude.cli.sweep import ledger as run_ledger

from . import module as ask_module
from . import net, relay, relay_proof, store
from .decide_commands import decide_group
from .decision_commands import (
    answer_command,
    create_ledger_command,
    decided_command,
    outstanding_command,
    repair_command,
    retire_copy_command,
)
from .policy import ASK_CONTROL, checked_runner

# The control-plane runner: checks the argv against ``ASK_CONTROL``, then calls ``orca_runner`` as
# this module names it at that moment (so a test that patches ``commands.orca_runner`` still lands).
control_runner = checked_runner(ASK_CONTROL, lambda: orca_runner)

# ``probes.bind_run`` raises one error class for two cases; only this message start is a confirmed
# "no Run bound" (the other starts "Orca unavailable"). A test pins the real wording.
NO_BINDING_PREFIX = "no Run bound"

# The manual ``--check`` keeps the 120 s limit the automation's precheck had (``net.PRECHECK_TIMEOUT_S``).
# Resolving a fresh session's Run takes up to 10 s (``run-current``) + ``relay.ORIGIN_TIMEOUT_S`` + 30 s
# (``run-list``), so the sweep gets what is left of this budget, never less than ``MIN_SWEEP_S``. A sweep
# cut short is a failed scan, and ``check`` fails open on it (exit 0). After the sweep ``check`` can wait
# on two separate locks in turn (the ask ledger, then the run ledger), each up to
# ``LOCK_TIMEOUT_SECONDS``; the budget keeps room for both. The limit counts from process start, but
# ``relay_command`` starts its clock after the interpreter and the imports are up (issue 1324 item e),
# so the budget also keeps ``STARTUP_ALLOWANCE_S`` for that start-up.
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
    """Relay open asks from worker terminals (the engine tick does it; these commands are for a person)."""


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


@asks_group.command("retire-net")
@click.option(
    "--dry-run", is_flag=True, help="Print the job ids it would remove; remove nothing."
)
def retire_net_command(dry_run: bool) -> None:
    """Remove the old ironclaude-ask-net Orca automation, if it is still there. Safe to run again.

    The relay now runs as the `asks` module of the Sweep Engine tick (no session, no model); nothing
    creates the automation any more. A job that is still listed would start a paid session every 5
    minutes beside the module, so this removes it by its id. Exit 1 only on `failed`.
    """
    result = net.retire_net(control_runner, dry_run)
    click.echo(json.dumps(result, indent=1))
    sys.exit(1 if result["status"] == "failed" else 0)


@asks_group.command("net-status")
def net_status_command() -> None:
    """Say whether the old automation is still listed and when the last complete scan was.

    Exit 0 only when the Orca list was read, no old job that is enabled or of unknown state is listed,
    and a complete scan is recorded that is 10 minutes old or less. Exit 1 otherwise, an unreadable
    list included (a leftover paid job cannot be called absent when it cannot be seen).
    """
    result = net.net_status(
        control_runner, run_ledger.last_scan(run_ledger.ledger_path(None)), _now()
    )
    click.echo(json.dumps(result, indent=1))
    # a leftover job that is switched off does no harm; one that is on runs beside the module
    listed = result["legacy_job"]
    healthy = (
        listed == "absent" or (listed == "present" and result["enabled"] is False)
    ) and result["lapsed"] is False
    sys.exit(0 if healthy else 1)


# What `check` reads: stdin and a target file are each cut off at this size (design section 3.4).
CHECK_MAX_BYTES = 1024 * 1024
CHECK_SOURCES = ("stop", "subagent-stop", "bash", "ask-user", "write", "edit")
# `check` source name -> the `source` of `ask_format.check` (a Stop and a SubagentStop message are chat text)
_CHECK_KIND = {
    "stop": "chat",
    "subagent-stop": "chat",
    "bash": "bash",
    "ask-user": "ask-user",
    "write": "write",
    "edit": "edit",
}


def _text_to_check(source: str, raw: str) -> str | None:
    """The text ``ask_format.check`` reads for this source, or None when the input cannot be used.

    ``write`` is the file content; ``edit`` is the target file with the one edit applied, read-only,
    at most 1 MiB, never through a symlink, and only when ``old_string`` occurs exactly once. When
    the input carries a ``root`` key (the hook passes the session's working directory), the target
    must lie inside it and an empty ``root`` reads nothing: the hook runs before the permission
    prompt, so a file outside the workspace is never opened and never tells a guess apart.
    """
    if source not in ("write", "edit"):
        return raw
    data = json.loads(raw)
    if not isinstance(data, dict):
        return None
    if source == "write":
        content = data.get("content")
        return content if isinstance(content, str) else None
    path_text, old, new = (
        data.get("file_path"),
        data.get("old_string"),
        data.get("new_string"),
    )
    if (
        not (
            isinstance(path_text, str) and isinstance(old, str) and isinstance(new, str)
        )
        or not old
    ):
        return None
    path = Path(path_text)
    if "root" in data:
        root = data["root"]
        if not isinstance(root, str) or not root:
            return None
        try:
            path.resolve().relative_to(Path(root).resolve())
        except ValueError:
            return None
    if path.is_symlink() or not path.is_file() or path.stat().st_size > CHECK_MAX_BYTES:
        return None
    current = path.read_text(encoding="utf-8")
    return current.replace(old, new, 1) if current.count(old) == 1 else None


def _unavailable() -> dict:
    return {
        "result": "unavailable",
        "findings": [],
        "first_line": "",
        "blocks": 0,
        "refusal": "",
    }


def _check_result(source: str, raw: str) -> dict:
    try:
        text = _text_to_check(source, raw)
        if text is None:
            return _unavailable()
        found = ask_format.check(text, source=_CHECK_KIND[source])
    except (
        Exception
    ):  # bad input, an unreadable file or an internal fault: the check could not run
        return _unavailable()
    return {
        "result": found.result,
        "findings": [
            {"id": f.id, "hard": f.hard, "text": f.text} for f in found.findings
        ],
        "first_line": found.first_line,
        "blocks": found.blocks,
        "refusal": ask_format.refusal_text(found.findings)
        if found.result == "invalid"
        else "",
    }


@asks_group.command("check")
@click.option(
    "--stdin",
    "use_stdin",
    is_flag=True,
    required=True,
    help="Read the text to check from stdin.",
)
@click.option(
    "--source",
    type=click.Choice(CHECK_SOURCES),
    required=True,
    help="What stdin holds: raw text (stop, subagent-stop, bash) or the tool input JSON (ask-user, write, edit).",
)
def check_command(use_stdin: bool, source: str) -> None:
    """Check the ask block(s) in a message, a Bash command, a question call or a file write.

    Prints one JSON line {result, findings, first_line, blocks, refusal}. Exit 0 whenever the check
    completed or could not run (result "unavailable"); exit 2 on a usage error.
    """
    try:
        data = sys.stdin.buffer.read(CHECK_MAX_BYTES + 1)
        raw = data.decode("utf-8") if len(data) <= CHECK_MAX_BYTES else None
    except Exception:  # unreadable stdin: the check could not run
        raw = None
    unusable = raw is None
    click.echo(json.dumps(_unavailable() if unusable else _check_result(source, raw)))


# The decision ledger's commands (issue 989) live in ``decision_commands.py``.
asks_group.add_command(outstanding_command)
asks_group.add_command(answer_command)
asks_group.add_command(create_ledger_command)
asks_group.add_command(decided_command)
asks_group.add_command(repair_command)
asks_group.add_command(retire_copy_command)


def _report(run) -> None:
    """Print the one JSON line of a relay check and exit with its code (0, 2 refused, 3 could not tell)."""
    try:
        payload, code = {"status": "ok", "reason": None, **run()}, 0
    except relay_proof.Refused as exc:
        status = "refused" if exc.code == 2 else "failed"
        payload = {"status": status, "reason": exc.reason, "detail": exc.detail}
        code = exc.code
    except Exception as exc:  # never a traceback, and never a pass
        payload = {
            "status": "failed",
            "reason": "exception",
            "detail": type(exc).__name__,
        }
        code = 3
    click.echo(json.dumps(payload))
    sys.exit(code)


_LEDGER_OPTION = click.option(
    "--ledger",
    required=True,
    type=click.Path(
        path_type=Path, readable=False
    ),  # an unreadable ledger is exit 3, not 2
    help="The halted run's progress.md.",
)
_TASK_OPTION = click.option(
    "--task",
    "tasks",
    required=True,
    multiple=True,
    help="Halted task id, such as T2 (repeatable).",
)


@asks_group.command("halt-code")
@_LEDGER_OPTION
@_TASK_OPTION
def halt_code_command(ledger: Path, tasks: tuple[str, ...]) -> None:
    """Print the code of each halted task's current stop, for the question that asks for a Ruling."""
    _report(lambda: {"codes": relay_proof.halt_codes(ledger, tasks)})


@asks_group.command("verify-relay")
@click.option("--session", required=True, help="The coordinator's session id.")
@click.option(
    "--record", "record_id", required=True, help="The id of the owner's message."
)
@_LEDGER_OPTION
@_TASK_OPTION
@click.option(
    "--quote-file",
    required=True,
    type=click.Path(path_type=Path, readable=False),
    help="File holding the relayed quote.",
)
def verify_relay_command(
    session: str, record_id: str, ledger: Path, tasks: tuple[str, ...], quote_file: Path
) -> None:
    """Check that the owner's own message accepts these stops. Exit 0 proven, 2 refused, 3 unknown.

    It does not authenticate a person, and does not stop a program of the same system user.
    """
    _report(
        lambda: {
            "what": relay_proof.verify(
                session, record_id, ledger, tasks, quote_file, Path.cwd()
            )
        }
    )


# Decide on a relayed Dispatch question and the written escalation rule (issue 1623).
asks_group.add_command(decide_group)
