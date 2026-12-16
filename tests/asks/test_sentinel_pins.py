"""Pins for values that other files depend on (issue 1210, Task 3 of the Stage 1 plan).

Each pin passes on the unmoved code and must keep passing after the moves of Stage 1. Nothing
here edits product code or an existing test.
"""

from __future__ import annotations

import ast
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

from superclaude.cli.asks import net
from superclaude.cli.engine.allowlist import ArgvRejected
from superclaude.cli.sweep import ledger as run_ledger
from superclaude.cli.sweep import probes

HARNESS = Path(__file__).resolve().parents[1] / "paid" / "harness.py"


def test_the_net_constants_that_stay_are_unchanged():
    assert (
        net.NET_NAME == "ironclaude-ask-net"
    )  # the job a person may still have to retire
    assert net.PRECHECK_TIMEOUT_S == 120  # the time budget of the manual --check
    assert net.STALE_AFTER_S == 600


def test_the_net_module_no_longer_holds_the_job_definition():
    # issue 1399: the relay runs as the ``asks`` engine module; nothing builds the automation
    for name in ("TRIGGER", "PRECHECK", "PROMPT", "create_args", "install_net"):
        assert not hasattr(net, name), name


def test_the_relay_runs_every_five_minutes_as_the_engine_module_the_old_job_did():
    from superclaude.cli.asks import module as ask_module

    spec = ask_module.SPEC
    assert spec.trigger == "engine-tick" and spec.needs == ("sweep",)
    assert spec.cadence_s == 300.0  # the old job's `*/5 * * * *`
    assert spec.timeout_s < spec.cadence_s


def test_run_current_stays_allowed_for_the_ask_command():
    # ``_resolve_run`` in ``src/superclaude/cli/asks/commands.py`` reaches ``probes.bind_run``,
    # which asks Orca for ``orchestration run-current``; the allowlist of ``probes`` must keep
    # that call, or ``asks relay`` without ``--run`` breaks.
    assert ("orchestration", "run-current") in probes.ALLOWED_ORCA


def create_argv_shape() -> tuple[str, ...]:
    """The argv ``Suite.install_real_net`` sends: the harness's ``LEGACY_NET_CREATE`` with the words
    it replaces (workspace, name, precheck, prompt) as ``<arg>``; ``Orca.call`` puts ``--json`` last."""
    from tests.paid import harness

    argv = list(harness.LEGACY_NET_CREATE)
    for flag in ("--workspace", "--name", "--precheck", "--prompt"):
        argv[argv.index(flag) + 1] = "<arg>"
    argv.remove("--json")
    return (*argv, "--json")


def harness_orca_argvs(path: Path = HARNESS) -> set[tuple[str, ...]]:
    """Every ``<x>.orca.call(...)`` of ``tests/paid/harness.py`` with its literal words.

    A word that is not a string literal (a variable or f-string) becomes ``<arg>``. The one call
    that spreads a list, ``call(*argv)`` inside ``install_real_net``, is the automation create
    argv (``create_argv_shape``); any other spread call raises ``AssertionError``, so a new one
    cannot hide from the enumeration. ``Orca.call`` adds ``--json`` last.
    """
    tree = ast.parse(path.read_text(encoding="utf-8"))
    owner: dict[int, str] = {}  # walk is breadth first, so the innermost function wins
    for fn in ast.walk(tree):
        if isinstance(fn, (ast.FunctionDef, ast.AsyncFunctionDef)):
            for inner in ast.walk(fn):
                owner[id(inner)] = fn.name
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
            only = node.args[0] if len(node.args) == 1 else None
            if not (
                owner.get(id(node)) == "install_real_net"
                and isinstance(only, ast.Starred)
                and isinstance(only.value, ast.Name)
                and only.value.id == "argv"
            ):
                raise AssertionError(
                    f"{path.name}:{node.lineno}: an orca.call that spreads a list is only "
                    "known as `*argv` in install_real_net; spell the words out or extend "
                    "harness_orca_argvs"
                )
            found.add(create_argv_shape())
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
        ("automations", "create"),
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


def test_the_enumeration_includes_the_automation_create_argv():
    argvs = harness_orca_argvs()
    create = create_argv_shape()
    assert create in argvs
    assert create[:2] == ("automations", "create") and create[-1] == "--json"
    assert create.count("<arg>") == 4  # workspace, name, precheck, prompt
    assert "--enabled" in create and "*/5 * * * *" in create
    assert "--reuse-session" in create and "--fresh-session" not in create


@pytest.mark.parametrize(
    "source",
    [
        # a spread call in another function
        "class S:\n    def other(self):\n        self.orca.call(*argv)\n",
        # a spread call in install_real_net that is not `*argv`
        "class S:\n    def install_real_net(self):\n        self.orca.call(*self.args)\n",
        # `*argv` plus more words
        "class S:\n    def install_real_net(self):\n        self.orca.call('a', *argv)\n",
    ],
)
def test_any_other_spread_orca_call_makes_the_enumeration_fail(tmp_path, source):
    fake = tmp_path / "harness.py"
    fake.write_text(source, encoding="utf-8")
    with pytest.raises(AssertionError, match=r"harness\.py:3"):
        harness_orca_argvs(fake)


def test_the_starred_argv_of_install_real_net_is_the_only_spread_accepted(tmp_path):
    fake = tmp_path / "harness.py"
    fake.write_text(
        "class S:\n    def install_real_net(self):\n        self.orca.call(*argv)\n",
        encoding="utf-8",
    )
    found = harness_orca_argvs(fake)
    assert create_argv_shape() in found
