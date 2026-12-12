"""Pins for values that other files depend on (issue 1210, Task 3 of the Stage 1 plan).

Each pin passes on the unmoved code and must keep passing after the moves of Stage 1. Nothing
here edits product code or an existing test.
"""

from __future__ import annotations

import ast
import hashlib
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

from superclaude.cli.asks import net
from superclaude.cli.engine.allowlist import ArgvRejected
from superclaude.cli.sweep import ledger as run_ledger
from superclaude.cli.sweep import probes

HARNESS = Path(__file__).resolve().parents[1] / "paid" / "harness.py"

# sha256 of net.PROMPT.encode() at the base commit cfb2db6333b4ae05d137c466311ef6362b8e99cf
PROMPT_SHA256 = "87b2fe8bbdd630516f405e88956423c8c06d9b75f876ffdd3d187d6382aab049"


def test_the_net_constants_are_unchanged():
    assert net.TRIGGER == "*/5 * * * *"
    assert net.PRECHECK == "superclaude asks relay --check"
    assert net.STALE_AFTER_S == 600


def test_the_net_prompt_is_byte_identical_to_the_base():
    assert hashlib.sha256(net.PROMPT.encode()).hexdigest() == PROMPT_SHA256


def test_run_current_stays_allowed_for_the_ask_command():
    # ``_resolve_run`` in ``src/superclaude/cli/asks/commands.py`` reaches ``probes.bind_run``,
    # which asks Orca for ``orchestration run-current``; the allowlist of ``probes`` must keep
    # that call, or ``asks relay`` without ``--run`` breaks.
    assert ("orchestration", "run-current") in probes.ALLOWED_ORCA


def harness_orca_argvs() -> set[tuple[str, ...]]:
    """Every ``<x>.orca.call(...)`` of ``tests/paid/harness.py`` with its literal words.

    A word that is not a string literal (a variable or f-string) becomes ``<arg>``. A call that
    spreads a list (``call(*argv)``) is skipped. ``Orca.call`` adds ``--json`` last.
    """
    tree = ast.parse(HARNESS.read_text(encoding="utf-8"))
    found: set[tuple[str, ...]] = set()
    for node in ast.walk(tree):
        if not (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Attribute)
            and node.func.attr == "call"
            and isinstance(node.func.value, ast.Attribute)
            and node.func.value.attr == "orca"
        ):
            continue
        if any(isinstance(a, ast.Starred) for a in node.args):
            continue
        words = [
            a.value
            if isinstance(a, ast.Constant) and isinstance(a.value, str)
            else "<arg>"
            for a in node.args
        ]
        found.add((*words, "--json"))
    found.add(
        ("automations", "list", "--json")
    )  # ``net.list_automations(orca_runner)``
    return found


def test_every_orca_call_of_the_paid_harness_goes_through_orca_runner(monkeypatch):
    seen: list[list[str]] = []

    def fake_run(argv, **kwargs):
        seen.append(argv)
        return SimpleNamespace(returncode=0, stdout="{}")

    # patch the module that defines ``orca_runner`` (``ledger`` before Task 6, ``engine.orca`` after)
    holder = sys.modules[run_ledger.orca_runner.__module__]
    monkeypatch.setattr(holder, "orca_binary_path", lambda: "/fake/orca")
    monkeypatch.setattr(holder, "subprocess", SimpleNamespace(run=fake_run))

    argvs = harness_orca_argvs()
    # the harness really uses these (a floor, so a changed parser cannot pass with zero calls)
    prefixes = {a[:2] for a in argvs}
    for expected in (
        ("worktree", "create"),
        ("terminal", "create"),
        ("terminal", "send"),
        ("terminal", "read"),
        ("orchestration", "worker-list"),
        ("orchestration", "worker-show"),
        ("automations", "remove"),
        ("automations", "runs"),
        ("automations", "list"),
        ("worktree", "rm"),
    ):
        assert expected in prefixes, expected

    for argv in sorted(argvs):
        try:
            assert run_ledger.orca_runner(list(argv)) == (0, "{}"), argv
        except (
            ArgvRejected
        ):  # no check may sit in the shared runner: the harness uses it as is
            pytest.fail(f"the shared runner rejected a harness argv: {argv}")
    assert len(seen) == len(argvs)
    # none is rejected, and each reaches the process starter whole, behind the binary name only
    assert seen == [["/fake/orca", *argv] for argv in sorted(argvs)]
