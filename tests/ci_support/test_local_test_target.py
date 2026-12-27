"""``make test`` runs the suite in parallel, then the not-parallel-safe files alone (issue 1969).

A stand-in ``uv`` on ``PATH`` records the arguments of each call, so no real suite runs.
"""

from __future__ import annotations

import os
import subprocess
from pathlib import Path

import pytest
import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]

FAKE_UV = """#!/bin/bash
echo "$*" >> "$CALLS"
read -r -a codes <<< "$CODES"
exit "${codes[$(($(wc -l < "$CALLS") - 1))]}"
"""


def run_make_test(
    tmp_path: Path, first: int, second: int
) -> tuple[int, list[list[str]]]:
    uv = tmp_path / "uv"
    uv.write_text(FAKE_UV)
    uv.chmod(0o755)
    calls = tmp_path / "calls"
    env = {
        k: v
        for k, v in os.environ.items()
        if k not in ("MAKEFLAGS", "MFLAGS", "MAKELEVEL")
    }
    env.update(PATH=f"{tmp_path}{os.pathsep}{env['PATH']}", CALLS=str(calls))
    env["CODES"] = f"{first} {second}"
    done = subprocess.run(
        ["make", "test"],
        cwd=REPO_ROOT,
        env=env,
        capture_output=True,
        text=True,
        timeout=60,
    )
    return done.returncode, [line.split() for line in calls.read_text().splitlines()]


def test_a_parallel_run_then_a_serial_run_of_what_it_left_out(tmp_path):
    code, calls = run_make_test(tmp_path, 0, 0)

    assert code == 0
    assert len(calls) == 2
    parallel, serial = calls
    prefix = ["run", "--extra", "dev", "pytest"]
    assert parallel[:4] == prefix and serial[:4] == prefix
    ignored = [
        a.removeprefix("--ignore=") for a in parallel if a.startswith("--ignore=")
    ]
    assert parallel[4:] == ["-n", "auto", "--dist", "worksteal"] + [
        f"--ignore={p}" for p in ignored
    ]
    # The serial run is exactly the ignored paths, so no test is in both runs or in neither.
    assert serial[4:] == ignored

    lanes = yaml.safe_load((REPO_ROOT / "tests/ci_support/lanes.yaml").read_text())
    serial_only = {e["path"] for e in lanes["exclusions"] if e["kind"] == "serial-only"}
    assert serial_only <= set(ignored)


@pytest.mark.parametrize(("first", "second"), [(1, 0), (0, 1), (1, 1)])
def test_a_failure_in_either_run_fails_the_target_and_both_still_run(
    tmp_path, first, second
):
    code, calls = run_make_test(tmp_path, first, second)

    assert code != 0
    assert len(calls) == 2
