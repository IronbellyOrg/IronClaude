"""Tests for the coordinator guide loader (sc-coordinator-protocol/scripts/load-guide.sh).

The real script runs with a fake ``orca`` command in a pytest temporary directory.
Nothing here touches the network, a real Orca or the operator's ``~/.claude``.
"""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
LOADER = (
    REPO_ROOT
    / "src"
    / "superclaude"
    / "skills"
    / "sc-coordinator-protocol"
    / "scripts"
    / "load-guide.sh"
)

BASH = shutil.which("bash")
TIMEOUT = shutil.which("timeout")
CAT = shutil.which("cat")

LIMIT_REACHED = "time limit reached"

# Behaves like uutils timeout on the CI runner: it kills the command, not the command's
# children, and reports 124. Called as: timeout -s KILL <seconds> <command> [args].
DIRECT_CHILD_TIMEOUT = """\
import subprocess
import sys

assert sys.argv[1:3] == ["-s", "KILL"]
child = subprocess.Popen(sys.argv[4:])
try:
    sys.exit(child.wait(timeout=float(sys.argv[3])))
except subprocess.TimeoutExpired:
    child.kill()
    child.wait()
    sys.exit(124)
"""

pytestmark = pytest.mark.skipif(
    BASH is None or TIMEOUT is None or CAT is None,
    reason="bash, timeout and cat are needed to run the loader",
)


def _fake_orca(directory: Path, body: str) -> None:
    directory.mkdir(parents=True, exist_ok=True)
    script = directory / "orca"
    script.write_text("#!/bin/sh\n" + body)
    script.chmod(0o755)


def _run(
    tmp_path: Path, path_dirs: list[Path], extra_env: dict[str, str] | None = None
):
    """Run the loader in an empty working directory; return (result, work dir)."""
    work = tmp_path / "work"
    work.mkdir(exist_ok=True)
    env = {
        "PATH": os.pathsep.join(str(d) for d in path_dirs),
        "HOME": str(tmp_path / "home"),
    }
    env.update(extra_env or {})
    result = subprocess.run(
        [BASH, str(LOADER)],
        cwd=work,
        env=env,
        capture_output=True,
        text=True,
        timeout=30,
    )
    return result, work


def _system_path() -> list[Path]:
    return [
        Path(p) for p in os.environ.get("PATH", "/usr/bin:/bin").split(os.pathsep) if p
    ]


def _assert_refusal(result, code: int, message: str, work: Path) -> None:
    assert result.returncode == code
    assert result.stdout == ""
    assert result.stderr.startswith("E-COORD-NO-GUIDE: " + message)
    assert list(work.iterdir()) == []


def test_loader_is_executable_and_names_the_one_command():
    text = LOADER.read_text()
    assert os.access(LOADER, os.X_OK)
    assert text.count("orca skills get orchestration") == 1
    assert "LOAD_GUIDE_TIMEOUT:-60" in text


def test_nonempty_guide_passes_through(tmp_path):
    bin_dir = tmp_path / "bin"
    _fake_orca(bin_dir, "printf 'first line\\nsecond line\\n'\n")
    result, work = _run(tmp_path, [bin_dir, *_system_path()])
    assert result.returncode == 0
    assert result.stdout == "first line\nsecond line\n"
    assert result.stderr == ""
    assert list(work.iterdir()) == []


def test_nonzero_exit_is_refused(tmp_path):
    bin_dir = tmp_path / "bin"
    _fake_orca(bin_dir, "echo 'half a guide'\nexit 1\n")
    result, work = _run(tmp_path, [bin_dir, *_system_path()])
    _assert_refusal(result, 3, "command failed (exit 1)", work)


def test_absent_command_is_refused(tmp_path):
    only = tmp_path / "only"
    only.mkdir()
    (only / "bash").symlink_to(BASH)
    (only / "timeout").symlink_to(TIMEOUT)
    (only / "cat").symlink_to(CAT)
    result, work = _run(tmp_path, [only])
    _assert_refusal(result, 3, "command failed (exit 127)", work)


def test_timeout_is_refused(tmp_path):
    bin_dir = tmp_path / "bin"
    _fake_orca(bin_dir, "sleep 5\necho late\n")
    result, work = _run(
        tmp_path, [bin_dir, *_system_path()], {"LOAD_GUIDE_TIMEOUT": "1"}
    )
    _assert_refusal(result, 3, LIMIT_REACHED, work)


def _assert_ends_at_limit(
    tmp_path: Path, fake_body: str, first_dirs: tuple[Path, ...] = ()
) -> None:
    """The stand-in outlives the limit; the loader must not wait for its 20 s sleep."""
    bin_dir = tmp_path / "bin"
    _fake_orca(bin_dir, fake_body)
    started = time.monotonic()
    result, work = _run(
        tmp_path,
        [*first_dirs, bin_dir, *_system_path()],
        {"LOAD_GUIDE_TIMEOUT": "2"},
    )
    elapsed = time.monotonic() - started
    _assert_refusal(result, 3, LIMIT_REACHED, work)
    assert elapsed < 15


def test_command_ignoring_term_is_killed_at_the_limit(tmp_path):
    _assert_ends_at_limit(tmp_path, "trap '' TERM\nsleep 20\necho late\n")


def test_child_ignoring_term_does_not_delay_the_limit(tmp_path):
    # The stand-in itself obeys TERM; its child does not and holds the output open.
    _assert_ends_at_limit(tmp_path, "(trap '' TERM; exec sleep 20) &\nwait\n")


def test_limit_holds_when_timeout_kills_only_the_command(tmp_path):
    standin = tmp_path / "standin"
    standin.mkdir()
    script = standin / "timeout"
    script.write_text(f"#!{sys.executable}\n{DIRECT_CHILD_TIMEOUT}")
    script.chmod(0o755)
    _assert_ends_at_limit(tmp_path, "sleep 20 &\nwait\n", (standin,))


def test_limit_holds_when_the_command_exits_and_leaves_a_child(tmp_path):
    # No timeout program stops this child: the command is already gone at the limit.
    _assert_ends_at_limit(tmp_path, "echo 'half a guide'\nsleep 20 &\n")


@pytest.mark.parametrize("limit", ["0", "00", "-1", "1.5", "abc"])
def test_invalid_timeout_override_is_refused(tmp_path, limit):
    # GNU timeout reads 0 as "no limit"; a hung command must never block startup.
    bin_dir = tmp_path / "bin"
    _fake_orca(bin_dir, "sleep 5\necho late\n")
    result, work = _run(
        tmp_path, [bin_dir, *_system_path()], {"LOAD_GUIDE_TIMEOUT": limit}
    )
    _assert_refusal(result, 3, f"invalid LOAD_GUIDE_TIMEOUT ({limit})", work)


def test_empty_output_is_refused(tmp_path):
    bin_dir = tmp_path / "bin"
    _fake_orca(bin_dir, "exit 0\n")
    result, work = _run(tmp_path, [bin_dir, *_system_path()])
    _assert_refusal(result, 4, "empty guide text", work)


def test_whitespace_only_output_is_refused(tmp_path):
    bin_dir = tmp_path / "bin"
    _fake_orca(bin_dir, "printf '  \\n\\t\\n \\n'\n")
    result, work = _run(tmp_path, [bin_dir, *_system_path()])
    _assert_refusal(result, 4, "empty guide text", work)
