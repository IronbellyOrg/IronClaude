"""``superclaude preflight``: ask for a command's flag before the command starts."""

from __future__ import annotations

import json
import os
import sys

import click

from superclaude.cli.preflight import hook, runner, transport

TYPES = ("bug", "build", "performance", "deployment", "security", "test")
USAGE = (
    "wrong usage; run: superclaude preflight troubleshoot <PROMPT> "
    "[--type bug|build|performance|deployment|security|test] | --hook"
)


def _usage_error() -> click.UsageError:
    """One fixed message: click's own messages quote what was typed."""
    return click.UsageError(USAGE)


class _Command(click.Command):
    def parse_args(self, ctx: click.Context, args: list[str]) -> list[str]:
        try:
            return super().parse_args(ctx, args)
        except click.UsageError:
            raise _usage_error() from None


class _Group(click.Group):
    def parse_args(self, ctx: click.Context, args: list[str]) -> list[str]:
        try:
            return super().parse_args(ctx, args)
        except click.UsageError:
            raise _usage_error() from None

    def resolve_command(self, ctx: click.Context, args: list[str]):
        try:
            return super().resolve_command(ctx, args)
        except click.UsageError:
            raise _usage_error() from None


@click.group("preflight", cls=_Group)
def preflight_group() -> None:
    """Checks that run before a command starts."""


@preflight_group.command("troubleshoot", cls=_Command)
@click.argument("prompt", required=False)
@click.option("--type", "type_", type=click.Choice(TYPES), help="Your own type.")
@click.option(
    "--hook",
    "hook_mode",
    is_flag=True,
    help="Read the app's hook input on standard input and print the hook reply.",
)
@click.pass_context
def troubleshoot(
    ctx: click.Context, prompt: str | None, type_: str | None, hook_mode: bool
) -> None:
    """Print the problem type of PROMPT for /sc:troubleshoot as one line of JSON.

    PROMPT is sent to Jev (TypeSafe) through the gateway named by JEV_API_URL and
    JEV_API_KEY, unless --type is given or a check holds it.
    """
    if hook_mode:
        if prompt is not None or type_ is not None:
            raise _usage_error()
        _hook_reply()
        return
    if prompt is None:
        raise _usage_error()
    result = runner.run(prompt, override=type_, env=os.environ, send=transport.post)
    click.echo(json.dumps(result, separators=(",", ":")))
    status = result["status"]
    if status in ("fallback", "error"):
        click.echo(
            f"preflight {status}: {result['reason']}; use the keyword list", err=True
        )
    if status == "error":
        ctx.exit(1)


def _hook_reply() -> None:
    """Never fails and never writes to standard error: the typed command goes on."""
    try:
        line = hook.reply(sys.stdin.buffer, env=os.environ, send=transport.post)
        if line is not None:
            click.echo(line)
    except Exception:  # with no reply troubleshoot uses its keyword list
        return
