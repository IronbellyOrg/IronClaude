"""The `decide eval` click group: seventeen subcommands, each forwarding to one function.

Eval subcommands exit 0, 1 or 2 only. A subcommand's options are defined by
the task that owns its module; this file only routes the raw arguments.
"""

from __future__ import annotations

import importlib
import os

import click

_PKG = "superclaude.cli.review.decide.eval"
_PASSTHROUGH = {"ignore_unknown_options": True, "allow_extra_args": True}


@click.group(name="eval")
def eval_group() -> None:
    """Owner30 eval: build cases, freeze, run arms, judge, score, report."""


def _forward(name: str, module: str, func: str, summary: str) -> None:
    @eval_group.command(name, help=summary, context_settings=_PASSTHROUGH)
    @click.argument("args", nargs=-1, type=click.UNPROCESSED)
    def _cmd(args: tuple[str, ...]) -> None:
        fn = getattr(importlib.import_module(f"{_PKG}.{module}"), func)
        # Every file and folder an eval command creates (case keys, the study key, call
        # records) holds private text: owner-only modes whatever the shell's umask is.
        old = os.umask(0o077)
        try:
            fn(list(args))
        finally:
            os.umask(old)


_forward(
    "harvest", "harvest", "harvest_main", "Collect the pool of eligible past decisions."
)
_forward(
    "select", "cases", "select_main", "Draw the seeded, quota-balanced case selection."
)
_forward(
    "fetch-comments",
    "harvest",
    "fetch_comments_main",
    "Save the fork's issue comments as a JSON file outside the checkout.",
)
_forward(
    "build-case",
    "cases",
    "build_case_main",
    "Build one case bundle in the private root.",
)
_forward("build-probes", "probes", "build_probes_main", "Build the probe cases.")
_forward(
    "leak-check", "leak", "leak_check_main", "Run the leak audit on a case bundle."
)
_forward("freeze", "freeze", "freeze_main", "Hash-freeze cases, arms and scorers.")
_forward("verify", "freeze", "verify_main", "Check the frozen hashes before a call.")
_forward(
    "leak-guard",
    "leak",
    "leak_guard_main",
    "Refuse a staged diff that holds private text.",
)
_forward("calibrate", "runner", "calibrate_main", "Run the judge calibration.")
_forward("run", "runner", "run_main", "Run the named arms on the frozen cases.")
_forward(
    "case-audit",
    "case_audit",
    "case_audit_main",
    "Audit the cases the arms were run on.",
)
_forward("judge", "runner", "judge_main", "Judge the differing decisions.")
_forward("audit", "leak", "audit_main", "Search arm and judge prompts for owner words.")
_forward("score", "runner", "score_main", "Score each arm.")
_forward("report", "report", "report_main", "Write the public and private reports.")
_forward(
    "canary",
    "canary",
    "canary_main",
    "Check that a decide arm session cannot reach a key file.",
)
