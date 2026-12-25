"""Tests for how the `ic` launcher hands its arguments to `claude` (issue 1775, part 07).

Bash older than 4.4 stops with "unbound variable" when an empty array is expanded as
`"${arr[@]}"` under `set -u`. That fault cannot be shown on current bash, so a text test pins
the safe form and the run tests pin the arguments a stand-in `claude` receives.
"""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

import pytest

IC_SCRIPT = Path(__file__).resolve().parents[2] / "src/superclaude/scripts/ic"
BARE = '"${claude_args[@]}"'
SAFE = "${claude_args[@]+" + BARE + "}"

# The stand-in prints one line per argument it received.
_STUB_CLAUDE = '#!/bin/sh\nfor a in "$@"; do echo "ARG=$a"; done\n'


def test_both_start_lines_expand_the_argument_array_in_the_safe_form():
    lines = IC_SCRIPT.read_text(encoding="utf-8").splitlines()
    starts = [line for line in lines if "exec claude" in line]
    assert len(starts) == 2
    assert all(SAFE in line for line in starts)
    assert not [line for line in lines if BARE in line.replace(SAFE, "")]


@pytest.mark.skipif(shutil.which("bash") is None, reason="the ic launcher needs bash")
@pytest.mark.parametrize(
    ("args", "received"),
    [
        ([], ["--dangerously-skip-permissions"]),
        (["--no-yolo"], []),
        (
            ["--", "one", "two words"],
            ["--dangerously-skip-permissions", "one", "two words"],
        ),
        (["--no-yolo", "--", "one", "two words"], ["one", "two words"]),
    ],
)
def test_the_stand_in_claude_receives_exactly_these_arguments(tmp_path, args, received):
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    stub = bin_dir / "claude"
    stub.write_text(_STUB_CLAUDE)
    stub.chmod(0o755)
    home = tmp_path / "home"
    home.mkdir()
    aienv = tmp_path / "aienv"
    aienv.write_text("")
    proc = subprocess.run(
        ["bash", str(IC_SCRIPT), *args],
        env={
            "PATH": f"{bin_dir}:/usr/bin:/bin",
            "HOME": str(home),
            "AIENV": str(aienv),
        },
        capture_output=True,
        text=True,
        timeout=30,
        check=False,
    )
    assert proc.returncode == 0, proc.stderr
    assert proc.stdout.splitlines() == [f"ARG={value}" for value in received]
