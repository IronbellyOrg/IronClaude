"""Shared fixtures for the ``superclaude reflect run`` test suite.

Provides the fixtures directory constant, a ``CliRunner`` factory, and the
Idiom-B ``ClaudeProcess`` stub factory: a callable ``**kwargs`` -> MagicMock
whose ``.start()`` is a no-op and whose ``.wait()`` writes a chosen fixture
contract into ``<output_dir>/return-contract.yaml`` then returns a given rc.
"""

from __future__ import annotations

import os
from pathlib import Path
from unittest.mock import MagicMock

import pytest
from click.testing import CliRunner

FIXTURES_DIR = Path(__file__).resolve().parent / "fixtures"


_FAKE_BASE = "1111111111111111111111111111111111111111"
_FAKE_HEAD = "2222222222222222222222222222222222222222"

_TASKLIST_TEMPLATE = """\
---
id: "TASK-TEST-0001"
title: "Test tasklist"
status: "🟠 Doing"
start_commit: "{base}"
spec_path: ""
reflect_post: ""
---

# Test tasklist

Body line one.
Body line two.
"""


@pytest.fixture(autouse=True)
def no_live_proxy_env(monkeypatch):
    """Keep every test off the live model proxy, whatever the shell exports."""
    for name in list(os.environ):
        if name.startswith(("T1", "T2")):
            monkeypatch.delenv(name)


@pytest.fixture(autouse=True)
def fake_review_input(monkeypatch):
    """Give the ensemble a small complete change without reading a repository.

    ``test_change_input.py`` imports the real collector from its own module.
    """
    from superclaude.cli.reflect import ensemble, runner
    from superclaude.cli.reflect.change_input import ReviewInput

    def _collect(config):
        return ReviewInput(
            text="+x = 1\n",
            files=["src/x.py"],
            root=Path(config.tasklist_path).resolve().parent,
        )

    monkeypatch.setattr(ensemble, "collect_review_input", _collect)
    monkeypatch.setattr(runner, "collect_review_input", _collect)


@pytest.fixture
def single_process_route(monkeypatch):
    """Take the single ``ClaudeProcess`` audit launch, which tests stub.

    Every CLI depth takes the ensemble route in production.
    """
    from superclaude.cli.reflect.runner import ReflectRunner

    monkeypatch.setattr(ReflectRunner, "_uses_ensemble_route", lambda self: False)


@pytest.fixture
def cli_runner() -> CliRunner:
    """A fresh Click ``CliRunner``."""
    return CliRunner()


@pytest.fixture
def temp_tasklist(tmp_path) -> Path:
    """Write a minimal MDTM tasklist (frontmatter + body) and return its path.

    Carries ``start_commit`` (so ``<BASE>`` resolves without git) and a
    ``reflect_post: ""`` stub block for write-back tests.
    """
    path = tmp_path / "TASK-TEST-0001.md"
    path.write_text(_TASKLIST_TEMPLATE.format(base=_FAKE_BASE), encoding="utf-8")
    return path


@pytest.fixture
def patch_git(monkeypatch):
    """Stub ``config._git`` so resolve_config works without a real repo.

    Returns ``_FAKE_HEAD`` for ``rev-parse HEAD``, the ref itself for
    ``rev-parse --verify`` and ``_FAKE_BASE`` for any ``merge-base`` call. Exposes the two SHAs as attributes for assertions.
    """
    import superclaude.cli.reflect.config as config_mod

    def _fake_git(cwd, *args, **kwargs):
        if args[:2] == ("rev-parse", "--verify"):
            return args[2].removesuffix("^{commit}")
        if args and args[0] == "rev-parse":
            return _FAKE_HEAD
        if args and args[0] == "merge-base":
            return _FAKE_BASE
        return ""

    monkeypatch.setattr(config_mod, "_git", _fake_git)

    class _Git:
        base = _FAKE_BASE
        head = _FAKE_HEAD

    return _Git


@pytest.fixture
def patch_runner_env(monkeypatch):
    """Let the launch path proceed under test isolation.

    Stubs ``runner._child_env`` to a plain dict (so the throwaway
    ``ClaudeProcess`` is NOT constructed during the alias count -- keeping the
    patched ``ClaudeProcess`` call count equal to the real launches) and
    ``runner.shutil.which`` so the ``claude``-binary preflight passes.
    """
    import superclaude.cli.reflect.runner as runner_mod

    monkeypatch.setattr(runner_mod, "_child_env", lambda: {})
    monkeypatch.setattr(runner_mod.shutil, "which", lambda name: "/usr/bin/claude")


@pytest.fixture
def make_claude_process_stub():
    """Return an Idiom-B factory builder for stubbing ``ClaudeProcess``.

    Usage::

        factory = make_claude_process_stub("pass.yaml", rc=0)
        with patch("superclaude.cli.reflect.runner.ClaudeProcess", side_effect=factory):
            ...

    ``fixture_name=None`` (or ``write_contract=False``) simulates a run that
    writes NO contract (so the verdict routes ``blocked``). The factory writes
    the fixture from inside ``.wait()`` so the contract appears only after the
    "subprocess" completes, matching the real launch ordering.
    """

    def _builder(
        fixture_name: str | None = None, rc: int = 0, write_contract: bool = True
    ):
        fixture_bytes = b""
        if fixture_name is not None:
            fixture_bytes = (FIXTURES_DIR / fixture_name).read_bytes()

        def factory(**kwargs):
            output_file = Path(kwargs["output_file"])
            output_dir = output_file.parent
            mock = MagicMock()
            mock.start.return_value = None

            def _wait() -> int:
                if write_contract and fixture_name is not None:
                    output_dir.mkdir(parents=True, exist_ok=True)
                    (output_dir / "return-contract.yaml").write_bytes(fixture_bytes)
                return rc

            mock.wait.side_effect = _wait
            return mock

        return factory

    return _builder


@pytest.fixture
def make_claude_process_sequence():
    """Return a SEQUENCE-aware Idiom-B factory builder for the bounded fix-loop.

    Usage::

        factory = make_claude_process_sequence([
            ("autofixable_drift.yaml", 0),   # audit #1
            (None, 0),                        # apply #1 (a /sc:implement launch -> writes NO contract)
            ("postfix_pass.yaml", 0),         # audit #2 (re-verify)
        ])
        with patch("superclaude.cli.reflect.runner.ClaudeProcess", side_effect=factory):
            ...

    Each successive ``ClaudeProcess(**kwargs)`` construction pops the next
    ``(fixture_name, rc)`` step. ``fixture_name=None`` writes NO
    ``return-contract.yaml`` (the apply ``/sc:implement`` launch case) -- so a FRESH
    contract is written ONLY by audit steps, per-``.wait()`` (U9: the re-audit
    reads the post-fix contract, never a stale one). When the sequence is
    exhausted, further constructions default to ``(None, 0)``.
    """

    def _builder(steps: list[tuple[str | None, int]]):
        state = {"i": 0}

        def factory(**kwargs):
            idx = state["i"]
            state["i"] += 1
            fixture_name, rc = steps[idx] if idx < len(steps) else (None, 0)
            output_file = Path(kwargs["output_file"])
            output_dir = output_file.parent
            mock = MagicMock()
            mock.start.return_value = None

            def _wait() -> int:
                if fixture_name is not None:
                    output_dir.mkdir(parents=True, exist_ok=True)
                    (output_dir / "return-contract.yaml").write_bytes(
                        (FIXTURES_DIR / fixture_name).read_bytes()
                    )
                return rc

            mock.wait.side_effect = _wait
            return mock

        return factory

    return _builder
