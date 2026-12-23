"""A run without ``-v`` still names every failed test in its short summary (issue 1591)."""

import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]

SAMPLE = """\
import pytest


def test_passes():
    pass


def test_fails():
    assert False


@pytest.mark.parametrize("value", [0, 1])
def test_fails_for_each(value):
    assert value == 2
"""


@pytest.mark.parametrize("flags", [[], ["-q"]], ids=["default", "q"])
def test_a_quiet_run_lists_every_failed_id(tmp_path, flags):
    # The temporary config is a copy of ours, so the run uses the project's own ``addopts``.
    shutil.copy(REPO_ROOT / "pyproject.toml", tmp_path)
    (tmp_path / "test_sample.py").write_text(SAMPLE, encoding="utf-8")
    env = {k: v for k, v in os.environ.items() if not k.startswith(("PYTEST_", "COV_"))}
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "-p", "no:cacheprovider", *flags]
        + ["test_sample.py"],
        cwd=tmp_path,
        env=env,
        capture_output=True,
        text=True,
        timeout=120,
    )
    output = result.stdout + result.stderr
    assert result.returncode == 1, output
    failed = {
        line.split()[1]
        for line in result.stdout.splitlines()
        if line.startswith("FAILED ")
    }
    assert failed == {
        "test_sample.py::test_fails",
        "test_sample.py::test_fails_for_each[0]",
        "test_sample.py::test_fails_for_each[1]",
    }, output
    assert "PASSED" not in output, "per-test result lines are back: is -v in addopts?"
