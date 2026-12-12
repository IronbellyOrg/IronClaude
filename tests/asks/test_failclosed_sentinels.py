"""Fail-closed sentinels of the ask precheck (issue 1210, Task 3 of the Stage 1 plan).

``superclaude asks relay --check`` is a safety path: exit 0 means "run the relay agent" and exit 1
only means "a complete scan found nothing". These tests pin the places where a mistake while moving
code would turn a fail-open path into an exit 1 by accident. They pass on the unmoved code and must
keep passing after the moves of Stage 1; none of them edits product code.
"""

from __future__ import annotations

import ast
import inspect
import subprocess
import sys
import textwrap
from datetime import datetime, timezone
from pathlib import Path
from types import SimpleNamespace

import pytest
from click.testing import CliRunner

from superclaude.cli.asks import commands, relay, store
from superclaude.cli.engine import state as engine_state
from superclaude.cli.sweep import ledger as run_ledger

RUN = "run_000000000001"
ROOT = "/home/w/worktrees/IronClaude/issue-1210"
EXPECTED_HANDLER = {"LockTimeout", "OSError", "ValueError", "KeyError", "TypeError"}
NOW = datetime(2026, 12, 11, 12, 0, 0, tzinfo=timezone.utc)


def complete_empty_payload(tmp_path: Path) -> dict:
    """A sweep payload for a complete scan that found no ask."""
    report = tmp_path / "report.md"
    report.write_text("## Asks\nok\n")
    return {
        "asks": [],
        "ask_coverage": {"complete": True, "unknown_rows": []},
        "scope": {"runs": [RUN], "root": ROOT},
        "sources": [],
        "report_path": str(report),
    }


@pytest.fixture
def state(tmp_path, monkeypatch):
    """Keep every ledger the command or ``check`` touches inside ``tmp_path`` (never the real state)."""
    # the paths a run without any redirect would write; read before the redirect below is set
    real = [run_ledger.ledger_path(None), store.store_path(None)]
    monkeypatch.setenv(
        "SUPERCLAUDE_RUN_LEDGER", str(tmp_path / "run-state" / "run-ledger.json")
    )
    monkeypatch.setenv(
        "SUPERCLAUDE_ASK_LEDGER", str(tmp_path / "asks-state" / "asks.json")
    )
    monkeypatch.setenv("XDG_STATE_HOME", str(tmp_path / "xdg-state"))
    return SimpleNamespace(
        ask_ledger=tmp_path / "asks-state" / "asks.json",
        run_ledger=tmp_path / "run-state" / "run-ledger.json",
        real=real,
    )


def snapshot(paths: list[Path]) -> list[tuple[bool, int, int]]:
    out = []
    for p in paths:
        if p.exists():
            st = p.stat()
            out.append((True, st.st_mtime_ns, st.st_size))
        else:
            out.append((False, 0, 0))
    return out


# --- one LockTimeout class ----------------------------------------------------------------


def test_the_lock_timeout_class_is_one_class():
    assert (
        relay.LockTimeout
        is commands.LockTimeout
        is run_ledger.LockTimeout
        is engine_state.LockTimeout
    )


# --- check() fails open on a lock timeout --------------------------------------------------


def test_check_returns_0_when_the_ask_store_lock_times_out(
    tmp_path, state, monkeypatch
):
    def timed_out(*args, **kwargs):
        raise run_ledger.LockTimeout("busy")

    monkeypatch.setattr(store, "locked", timed_out)
    sweep = lambda: (complete_empty_payload(tmp_path), "")  # noqa: E731
    assert relay.check(NOW, state.ask_ledger, state.run_ledger, sweep) == 0


def test_check_returns_0_when_recording_a_complete_empty_scan_times_out(
    tmp_path, state, monkeypatch
):
    sweep = lambda: (complete_empty_payload(tmp_path), "")  # noqa: E731
    # control: with the real recorder a complete empty scan is the only exit 1
    assert relay.check(NOW, state.ask_ledger, state.run_ledger, sweep) == 1

    def timed_out(*args, **kwargs):
        raise run_ledger.LockTimeout("busy")

    monkeypatch.setattr(relay.run_ledger, "record_scan", timed_out)
    assert relay.check(NOW, state.ask_ledger, state.run_ledger, sweep) == 0


# --- the handler of check() names exactly five classes ------------------------------------


def handler_class_names(source: str) -> set[str]:
    """The class names of the single ``except (...)`` clause of the first ``try`` in ``check``."""
    tree = ast.parse(textwrap.dedent(source))
    fn = next(
        n
        for n in ast.walk(tree)
        if isinstance(n, ast.FunctionDef) and n.name == "check"
    )
    tries = [n for n in ast.walk(fn) if isinstance(n, ast.Try)]
    assert len(tries) == 1 and len(tries[0].handlers) == 1
    kind = tries[0].handlers[0].type
    nodes = kind.elts if isinstance(kind, ast.Tuple) else [kind]
    return {n.id for n in nodes if isinstance(n, ast.Name)}


def test_the_handler_of_check_names_exactly_five_classes():
    assert handler_class_names(inspect.getsource(relay.check)) == EXPECTED_HANDLER


@pytest.mark.parametrize(
    "mutated",
    [
        # a class added
        "def check():\n    try:\n        pass\n    except (LockTimeout, OSError, ValueError, KeyError, TypeError, RuntimeError):\n        return 0\n",
        # a class removed
        "def check():\n    try:\n        pass\n    except (LockTimeout, OSError, ValueError, KeyError):\n        return 0\n",
        # widened to everything
        "def check():\n    try:\n        pass\n    except Exception:\n        return 0\n",
    ],
)
def test_the_handler_pin_fails_when_a_class_is_added_or_removed(mutated):
    assert handler_class_names(mutated) != EXPECTED_HANDLER


# --- import orders in fresh interpreters ----------------------------------------------------


def run_fresh(code: str, *, path: Path | None = None) -> subprocess.CompletedProcess:
    """Run ``code`` in a new interpreter (no shared import state); ``path`` is put first on sys.path."""
    env_code = (
        code
        if path is None
        else f"import sys; sys.path.insert(0, {str(path)!r}); {code}"
    )
    return subprocess.run(
        [sys.executable, "-c", env_code],
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )


@pytest.mark.parametrize(
    "code",
    [
        "import superclaude.cli.main",
        "import superclaude.cli.asks.commands; import superclaude.cli.sweep.commands",
        "import superclaude.cli.sweep.commands; import superclaude.cli.asks.commands",
    ],
)
def test_import_orders_succeed_in_fresh_interpreters(code):
    done = run_fresh(code)
    assert done.returncode == 0, done.stderr[-500:]


def test_the_fresh_interpreter_helper_fails_on_an_import_cycle(tmp_path):
    """Shows the helper catches a cycle: two modules that import names from each other at load time."""
    pkg = tmp_path / "cyclepkg"
    pkg.mkdir()
    (pkg / "__init__.py").write_text("")
    (pkg / "a.py").write_text("from cyclepkg.b import B\nA = 1\n")
    (pkg / "b.py").write_text("from cyclepkg.a import A\nB = 2\n")
    done = run_fresh("import cyclepkg.a", path=tmp_path)
    assert done.returncode != 0
    assert "ImportError" in done.stderr


# --- the command's exit codes -----------------------------------------------------------------


def run_check(tmp_path, state, monkeypatch, sweep_result):
    """Run ``asks relay --check --run <id>`` with ``relay.run_sweep`` replaced; return the result."""
    from superclaude.cli.main import main

    calls: list[tuple] = []

    def fake_sweep(run_id=None, timeout_s=relay.SWEEP_TIMEOUT_S):
        calls.append((run_id, timeout_s))
        return sweep_result

    monkeypatch.setattr(relay, "run_sweep", fake_sweep)
    real_before = snapshot(state.real)
    result = CliRunner().invoke(
        main,
        ["asks", "relay", "--check", "--run", RUN, "--ledger", str(state.ask_ledger)],
    )
    assert calls and calls[0][0] == RUN
    assert snapshot(state.real) == real_before, (
        "a test run touched the real state folder"
    )
    return result


def test_a_complete_empty_payload_gives_exit_1(tmp_path, state, monkeypatch):
    result = run_check(
        tmp_path, state, monkeypatch, (complete_empty_payload(tmp_path), "")
    )
    assert result.exit_code == 1


def test_a_failed_sweep_gives_exit_0(tmp_path, state, monkeypatch):
    result = run_check(tmp_path, state, monkeypatch, (None, "x"))
    assert result.exit_code == 0
