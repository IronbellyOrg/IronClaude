"""Shared fixtures for tests in :mod:`tests.cli.eval`.

PR #66 follow-up: the `allowlisted_output_dir` fixture lives here so every
end-to-end eval test that passes `--output-dir` to the CLI uses a path that
satisfies the AC12 / OPS-002 scratch-root allowlist.

Pytest's stock `tmp_path` fixture lands under `/tmp/pytest-of-<user>/...`,
which is NOT in the default allowlist `[/tmp/eval-runs, <repo>/.dev/eval-runs]`.
Before the Finding #2 fix on PR #66, `eval_run` self-extended its allowlist
with the operator-supplied `--output-dir`, so `tmp_path` slipped through (the
tautology bug). After the fix the policy is correctly strict and tests must
mint their own allowlisted subtree.
"""

from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
import uuid
from collections.abc import Callable
from pathlib import Path
from typing import Any

import pytest

REPO_ROOT = Path(__file__).resolve().parents[3]
DEFAULT_SCRATCH_ROOT = Path("/tmp/eval-runs")
# The exact folder name ``allowlisted_output_dir`` mints: ``pytest-`` + 12 hex digits.
_FIXTURE_DIR = re.compile(r"pytest-[0-9a-f]{12}")


@pytest.fixture
def allowlisted_output_dir() -> Path:
    """Yield a unique writable directory under the AC12 ``/tmp/eval-runs/`` root.

    The fixture creates ``/tmp/eval-runs/pytest-<12-hex>/`` before the test
    runs and removes the subtree after the test completes (best-effort —
    `ignore_errors=True` so a still-open file descriptor or read-only
    permission does not crash the suite).
    """

    root = DEFAULT_SCRATCH_ROOT / f"pytest-{uuid.uuid4().hex[:12]}"
    root.mkdir(parents=True, exist_ok=True)
    try:
        yield root
    finally:
        shutil.rmtree(root, ignore_errors=True)


@pytest.fixture
def clean_claude_home(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> Path:
    """Redirect ``Path.home()`` to ``tmp_path`` so the coverage gate is empty.

    The FR-G5 coverage gate inside :func:`eval_run` reads
    ``~/.claude/settings.json`` BEFORE worker dispatch. On a dev host with
    matchers like ``mcp__auggie__.*`` the gate would fail because the
    ``real`` suite's E1 has no inputs yet (T05.02 is deferred), so no
    eval covers any matcher. Pointing ``$HOME`` at an empty directory
    makes the gate treat the matcher set as empty, which always passes.
    """
    monkeypatch.setattr(Path, "home", classmethod(lambda cls: tmp_path))
    return tmp_path


@pytest.fixture
def inject_executor(
    clean_claude_home: Path, monkeypatch: pytest.MonkeyPatch
) -> Callable[[Callable[[], Any]], None]:
    """Return a function that makes ``eval run`` use a test's own executor.

    Call it with a callable that builds an executor (an object with the
    ``spawn``, ``inject`` and ``observe`` methods of ``LifecycleExecutor``).
    It replaces ``commands._resolve_executor_factory`` so that ``eval run``
    builds a new executor from that callable for every evaluation. The
    factory is untagged on purpose: it does not carry
    ``produces_null_executor``, so ``eval run`` prints no warning and runs
    the executor it builds (unless that is the stand-in class, which is
    never run). Requesting ``clean_claude_home`` shields every user of this
    fixture from the developer's own settings file.
    """

    def install(build_executor: Callable[[], Any]) -> None:
        def factory(**_kwargs: Any) -> Any:
            return build_executor()

        monkeypatch.setattr(
            "superclaude.cli.eval.commands._resolve_executor_factory",
            lambda: factory,
        )

    return install


@pytest.fixture
def run_eval_cli() -> Callable[..., subprocess.CompletedProcess[str]]:
    """Return a function that starts ``superclaude eval run ...`` as a real program.

    The program is looked up here, inside the fixture, so a host without the
    ``superclaude`` console script skips only the tests that ask for this
    fixture; a lookup at import time would fail the whole file at collection.
    """

    venv_bin = Path(sys.executable).parent / "superclaude"
    program = str(venv_bin) if venv_bin.exists() else shutil.which("superclaude")
    if not program:
        pytest.skip(
            "the superclaude program was not found in the active environment "
            "or on PATH; this test needs the real command."
        )

    def run(
        *args: str,
        timeout: float = 60.0,
        env: dict[str, str] | None = None,
    ) -> subprocess.CompletedProcess[str]:
        merged_env = dict(os.environ)
        if env:
            merged_env.update(env)
        return subprocess.run(
            [program, "eval", "run", *args],
            capture_output=True,
            text=True,
            cwd=str(REPO_ROOT),
            env=merged_env,
            timeout=timeout,
            check=False,
        )

    return run


def _scratch_snapshot(root: Path = DEFAULT_SCRATCH_ROOT) -> set[str]:
    """Snapshot ``root`` for write-leak detection, minus other tests' fixture folders.

    The rejection tests assert that a schema rejection writes nothing under the
    default scratch root. Under pytest-xdist another worker's
    ``allowlisted_output_dir`` writes into ``<root>/pytest-<12-hex>/`` at the same
    time, so those top-level folders are skipped (and never walked, so a worker
    deleting one mid-walk cannot break the snapshot). Anything else, including a
    fixture-looking name below the top level, still counts. A missing root is an
    empty snapshot.

    Known limit: the filter cannot tell another worker's fixture folder from one
    the code under test made under the same name, so a leak named exactly
    ``pytest-<12-hex>`` at the top level is invisible. That is safe only while no
    code under ``src/superclaude/cli/eval`` builds a name starting ``pytest-``;
    ``test_no_eval_source_mints_a_fixture_style_folder_name`` in
    ``test_scratch_snapshot_race.py`` enforces it.
    """

    found: set[str] = set()
    top = str(root)
    for dirpath, dirnames, filenames in os.walk(top):
        if dirpath == top:
            dirnames[:] = [d for d in dirnames if not _FIXTURE_DIR.fullmatch(d)]
        found.update(os.path.join(dirpath, n) for n in (*dirnames, *filenames))
    return found


@pytest.fixture
def scratch_snapshot() -> Callable[..., set[str]]:
    """Return the write-leak snapshot function (see :func:`_scratch_snapshot`)."""

    return _scratch_snapshot
