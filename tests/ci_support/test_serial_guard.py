"""The serial hook-rewrite test refuses to be collected inside an xdist worker (issue 1420, Task 3).

Both runs below use ``--collect-only``, which never executes the mutating tests of the guarded file.
The environment of the child process is built here: the test itself may run inside a worker that
has ``PYTEST_XDIST_WORKER`` set, so the "without" run removes the variable from the copy it passes
down.
"""

from __future__ import annotations

import ast
import os
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
SERIAL_FILE = "tests/cli/test_verify_sync_hooks.py"


def _collect(worker: str | None) -> subprocess.CompletedProcess:
    env = {k: v for k, v in os.environ.items() if k != "PYTEST_XDIST_WORKER"}
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    if worker is not None:
        env["PYTEST_XDIST_WORKER"] = worker
    return subprocess.run(
        [
            sys.executable,
            "-m",
            "pytest",
            "--collect-only",
            "-qq",
            "-p",
            "no:cacheprovider",
            SERIAL_FILE,
        ],
        cwd=REPO_ROOT,
        env=env,
        capture_output=True,
        text=True,
        timeout=300,
    )


def test_collection_fails_with_a_named_message_inside_a_worker():
    result = _collect("gw0")
    output = result.stdout + result.stderr
    assert result.returncode != 0
    assert "SerialOnlyError" in output
    assert "must run serially" in output
    assert SERIAL_FILE in output


def test_collection_succeeds_without_the_worker_variable_and_lists_every_test():
    result = _collect(None)
    assert result.returncode == 0, result.stdout + result.stderr
    ids = {line.strip() for line in result.stdout.splitlines() if "::" in line}
    tree = ast.parse((REPO_ROOT / SERIAL_FILE).read_text(encoding="utf-8"))
    expected = {
        f"{SERIAL_FILE}::{node.name}"
        for node in tree.body
        if isinstance(node, ast.FunctionDef) and node.name.startswith("test_")
    }
    assert expected and ids == expected
