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
import uuid
from collections.abc import Callable
from pathlib import Path

import pytest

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
