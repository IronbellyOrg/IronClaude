"""The `decide` click group: `intake`, `finalize` and the `eval` subgroup.

Each subcommand forwards its raw arguments to one function in the module that
owns it, so the owning task defines that module's options without editing this
file.
"""

from __future__ import annotations

import argparse
import importlib
import json
import os
import sys
from pathlib import Path

import click

from superclaude.cli.review.decide.eval.cli import eval_group

_PASSTHROUGH = {"ignore_unknown_options": True, "allow_extra_args": True}


@click.group(name="decide")
def decide_group() -> None:
    """Decision command: strict intake and finalize, and the owner30 eval."""


_RUN_FILES = (
    "request.json",
    "models.jsonl",
    "result.json",
)  # what a run writes in output_dir


def refuse_symlinked_output(args: list[str]) -> None:
    """Exit 2 when the request's `output_dir`, or a file a run writes in it, is a symlink.

    The run folder name comes from the request (a collaborator can supply it), and the skill
    writes `request.json` and `models.jsonl` there with a file-write tool that follows links:
    a link planted at one of them would send the write to its target. Runs before the frozen
    contract code sees the request; an unreadable request is left to that code to report."""
    parser = argparse.ArgumentParser(add_help=False, allow_abbrev=False)
    parser.add_argument("--request")
    ns, _ = parser.parse_known_args(args)
    if not ns.request:
        return
    try:
        out = json.loads(Path(ns.request).read_text(encoding="utf-8")).get("output_dir")
    except (OSError, ValueError, AttributeError):
        return
    if not (isinstance(out, str) and os.path.isabs(out)):
        return
    for path in (out, *(os.path.join(out, name) for name in _RUN_FILES)):
        if os.path.islink(path):
            click.echo(f"refusing to write through a symlink: {path}", err=True)
            sys.exit(2)


def _guarded(module: str, func: str):
    def run(args: list[str]) -> None:
        refuse_symlinked_output(args)
        getattr(importlib.import_module(module), func)(args)

    return run


def _forward_guarded(name: str, func: str, summary: str) -> None:
    run = _guarded("superclaude.cli.review.decide.contract", func)

    @decide_group.command(name, help=summary, context_settings=_PASSTHROUGH)
    @click.argument("args", nargs=-1, type=click.UNPROCESSED)
    def _cmd(args: tuple[str, ...]) -> None:
        run(list(args))


_forward_guarded(
    "intake", "intake_main", "Validate a decide request file (exit 0, 2 or 22)."
)
_forward_guarded(
    "finalize",
    "finalize_main",
    "Validate the model reply and write result.json (exit 0, 20, 21, 22, 1 or 2).",
)
decide_group.add_command(eval_group)
