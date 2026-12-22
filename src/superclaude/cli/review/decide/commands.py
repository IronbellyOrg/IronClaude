"""The `decide` click group: `intake`, `finalize` and the `eval` subgroup.

Each subcommand forwards its raw arguments to one function in the module that
owns it, so the owning task defines that module's options without editing this
file.
"""

from __future__ import annotations

import importlib

import click

from superclaude.cli.review.decide.eval.cli import eval_group

_PASSTHROUGH = {"ignore_unknown_options": True, "allow_extra_args": True}


@click.group(name="decide")
def decide_group() -> None:
    """Decision command: strict intake and finalize, and the owner30 eval."""


def _forward(name: str, module: str, func: str, summary: str) -> click.Command:
    @decide_group.command(name, help=summary, context_settings=_PASSTHROUGH)
    @click.argument("args", nargs=-1, type=click.UNPROCESSED)
    def _cmd(args: tuple[str, ...]) -> None:
        fn = getattr(importlib.import_module(module), func)
        fn(list(args))

    return _cmd


_forward(
    "intake",
    "superclaude.cli.review.decide.contract",
    "intake_main",
    "Validate a decide request file (exit 0, 2 or 22).",
)
_forward(
    "finalize",
    "superclaude.cli.review.decide.contract",
    "finalize_main",
    "Validate the model reply and write result.json (exit 0, 20, 21, 22, 1 or 2).",
)
decide_group.add_command(eval_group)
