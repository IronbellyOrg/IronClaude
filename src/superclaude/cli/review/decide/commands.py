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
    "run-clock.json",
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
    link = _symlink_on_path(out)
    if link is None:
        link = next(
            (
                p
                for p in (os.path.join(out, name) for name in _RUN_FILES)
                if os.path.islink(p)
            ),
            None,
        )
    if link is not None:
        click.echo(f"refusing to write through a symlink: {link}", err=True)
        sys.exit(2)


def _symlink_on_path(path: str) -> str | None:
    """The first symlink among the components of an absolute `path`, or None.

    Every component is checked, not only the last (a link in a parent folder sends the write
    just the same), and a trailing `/` or `.` is ignored (`os.path.islink("link/")` is false).
    A `..` component is reported as a link, because its meaning depends on what is linked
    before it. Links directly under `/` (`/tmp` -> `/private/tmp`, `/home` -> `/mnt/home`) are
    system aliases that only an administrator can plant, so they are not refused."""
    parts = [p for p in path.split("/") if p not in ("", ".")]
    current = "/"
    for i, part in enumerate(parts):
        if part == "..":
            return os.path.join(current, part)
        current = os.path.join(current, part)
        if i > 0 and os.path.islink(current):
            return current
    return None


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
_PIPELINE = "superclaude.cli.review.decide.pipeline"
# The fourteen subcommands of plan 2 (Task 2), then the commands added after it (issue 1720).
# Each forwards its raw arguments to one named
# function in the module of the task that builds it; until that task replaces the function it
# exits 1 with "not built". A replacing task edits its own module, never this table or the
# registry test (M03). (name, module, function, one-line summary)
_NEW_COMMANDS = (
    (
        "contract",
        f"{_PIPELINE}.run",
        "contract_main",
        "Print the schema strings, module and minimum CLI versions.",
    ),
    (
        "legend",
        f"{_PIPELINE}.legend",
        "legend_main",
        "Parse the per-record legends of the sources.",
    ),
    (
        "evidence",
        f"{_PIPELINE}.evidence",
        "evidence_main",
        "Check owner-origin evidence and quotations.",
    ),
    (
        "deps",
        f"{_PIPELINE}.deps",
        "deps_main",
        "Validate the dependency edges of the decisions.",
    ),
    (
        "claims",
        f"{_PIPELINE}.claims",
        "claims_main",
        "Extract claims and check every one has a disposition.",
    ),
    (
        "pack",
        f"{_PIPELINE}.cards",
        "pack_main",
        "Check the cards and assemble the pack.",
    ),
    (
        "render",
        f"{_PIPELINE}.render",
        "render_main",
        "Render the pack and the one-decision chat view.",
    ),
    (
        "blind-score",
        f"{_PIPELINE}.blindread",
        "blind_score_main",
        "Grade the blind read of a card.",
    ),
    (
        "answer",
        f"{_PIPELINE}.record",
        "answer_main",
        "Re-enter the cards that an owner answer names.",
    ),
    (
        "record-plan",
        f"{_PIPELINE}.record",
        "record_plan_main",
        "Write the recording plan of an answered card.",
    ),
    (
        "preflight",
        f"{_PIPELINE}.preflight",
        "preflight_main",
        "Resolve the panel and run the preflight asserts.",
    ),
    (
        "shadow-tally",
        "superclaude.cli.review.decide.invoke.shadow",
        "shadow_tally_main",
        "Tally the shadow-phase results files on a branch.",
    ),
    (
        "models-ledger",
        f"{_PIPELINE}.models",
        "models_ledger_main",
        "Reserve and finish calls in the call ledger.",
    ),
    (
        "quick-run",
        f"{_PIPELINE}.quick",
        "quick_run_main",
        "Prepare and finish a quick run.",
    ),
    (
        "debate",
        f"{_PIPELINE}.debate",
        "debate_main",
        "Write the briefs of a debate round and check its replies.",
    ),
    (
        "sensitivity",
        f"{_PIPELINE}.sensitivity",
        "sensitivity_main",
        "Write the sensitivity brief of the draft picks and check its reply.",
    ),
)


def _forward_new(name: str, module: str, func: str, summary: str) -> None:
    run = _guarded(module, func)

    @decide_group.command(name, help=summary, context_settings=_PASSTHROUGH)
    @click.argument("args", nargs=-1, type=click.UNPROCESSED)
    def _cmd(args: tuple[str, ...]) -> None:
        run(list(args))


for _entry in _NEW_COMMANDS:
    _forward_new(*_entry)
decide_group.add_command(eval_group)
