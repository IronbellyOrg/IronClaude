"""Behaviour tests for ``scripts/ruff.sh``, the launcher that runs ruff at the version
named in ``.ruff-version``.

The tests run offline. The script is copied to ``<tmp>/repo/scripts/ruff.sh`` next to a
``<tmp>/repo/.ruff-version`` that each test writes, a stub ``uvx`` prints its arguments
instead of running ruff, and the PATH holds only ``cat``, ``dirname`` and a ``readlink``
that rejects ``-f`` the way BSD ``readlink`` did before macOS 12.3. Nothing here reaches the
network or needs uv. The version strings are made-up test data, not a ruff version.
"""

from __future__ import annotations

import os
import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
LAUNCHER = REPO_ROOT / "scripts" / "ruff.sh"

BASH = shutil.which("bash")
REAL_TOOLS = {name: shutil.which(name) for name in ("cat", "dirname", "readlink")}

pytestmark = pytest.mark.skipif(
    BASH is None or None in REAL_TOOLS.values(),
    reason="needs bash, cat, dirname and readlink on PATH",
)

GOOD = b"1.2.3\n"

# The stub prints the folder it runs in, then each argument, and exits with $STUB_EXIT
# (0 when unset), so a test can see what the launcher passes on and keeps.
STUB_UVX = """#!/bin/sh
printf 'CWD=%s\\n' "$(pwd -P)"
for arg in "$@"; do
  printf 'ARG=%s\\n' "$arg"
done
exit "${STUB_EXIT:-0}"
"""

# Behaves like BSD readlink before macOS 12.3: no -f option.
FAKE_READLINK = """#!/bin/sh
for arg in "$@"; do
  if [ "$arg" = "-f" ]; then
    echo "readlink: illegal option -- f" >&2
    exit 1
  fi
done
exec REAL_READLINK "$@"
"""


@dataclass
class Harness:
    root: Path
    bin_dir: Path
    stub_dir: Path

    @property
    def script(self) -> Path:
        return self.root / "scripts" / "ruff.sh"

    def pin(self, content: bytes) -> None:
        (self.root / ".ruff-version").write_bytes(content)

    def run(
        self,
        *args: str,
        script: Path | None = None,
        with_uvx: bool = True,
        cwd: Path | None = None,
        stub_exit: int = 0,
    ) -> subprocess.CompletedProcess[str]:
        dirs = [self.stub_dir, self.bin_dir] if with_uvx else [self.bin_dir]
        env = {
            "PATH": os.pathsep.join(str(d) for d in dirs),
            "HOME": str(self.root),
            "STUB_EXIT": str(stub_exit),
        }
        return subprocess.run(
            [str(BASH), str(script or self.script), *args],
            env=env,
            cwd=cwd or self.root,
            capture_output=True,
            text=True,
            timeout=30,
            check=False,
        )


@pytest.fixture
def harness(tmp_path: Path) -> Harness:
    root = tmp_path / "repo"
    (root / "scripts").mkdir(parents=True)
    shutil.copy(LAUNCHER, root / "scripts" / "ruff.sh")

    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    for name in ("cat", "dirname"):
        (bin_dir / name).symlink_to(str(REAL_TOOLS[name]))
    fake = bin_dir / "readlink"
    fake.write_text(FAKE_READLINK.replace("REAL_READLINK", str(REAL_TOOLS["readlink"])))
    fake.chmod(0o755)

    stub_dir = tmp_path / "stub"
    stub_dir.mkdir()
    uvx = stub_dir / "uvx"
    uvx.write_text(STUB_UVX)
    uvx.chmod(0o755)
    return Harness(root=root, bin_dir=bin_dir, stub_dir=stub_dir)


@pytest.mark.parametrize(
    "content",
    [b"abc\n", b"v1.2.3\n", b"1.2\n", b"1.2.3rc1\n", b"", b"1.2.3\n1.2.4\n"],
    ids=["word", "v-prefix", "two-parts", "pre-release", "empty", "two-lines"],
)
def test_a_value_that_is_not_three_numeric_parts_exits_2(
    harness: Harness, content: bytes
) -> None:
    harness.pin(content)
    result = harness.run("--version")
    assert result.returncode == 2
    assert ".ruff-version" in result.stderr
    assert result.stdout == ""


def test_a_two_line_value_is_shown_on_one_line(harness: Harness) -> None:
    harness.pin(b"1.2.3\n1.2.4\n")
    result = harness.run("--version")
    assert result.stderr.rstrip().endswith("got: 1.2.3 1.2.4")


def test_only_the_first_40_characters_of_a_bad_value_are_shown(
    harness: Harness,
) -> None:
    harness.pin(b"a" * 40 + b"Z" * 20 + b"\n")
    result = harness.run("--version")
    assert result.returncode == 2
    assert result.stderr.rstrip().endswith("got: " + "a" * 40)


def test_a_missing_version_file_exits_2(harness: Harness) -> None:
    result = harness.run("--version")
    assert result.returncode == 2
    assert "cannot read" in result.stderr
    assert ".ruff-version" in result.stderr
    assert result.stdout == ""


@pytest.mark.parametrize(
    "content",
    [b"1.2.3\n", b"1.2.3\r\n", b"1.2.3 \n", b"1.2.3"],
    ids=["lf", "crlf", "trailing-space", "no-newline"],
)
def test_a_good_value_reaches_uvx_with_every_argument_unchanged(
    harness: Harness, content: bytes
) -> None:
    harness.pin(content)
    result = harness.run("check", "--force-exclude", "a b", "")
    assert result.returncode == 0, result.stderr
    assert result.stdout.splitlines() == [
        f"CWD={os.path.realpath(harness.root)}",
        "ARG=ruff@1.2.3",
        "ARG=check",
        "ARG=--force-exclude",
        "ARG=a b",
        "ARG=",
    ]


@pytest.mark.parametrize("status", [1, 2, 42])
def test_the_exit_status_of_ruff_is_kept(harness: Harness, status: int) -> None:
    harness.pin(GOOD)
    result = harness.run("check", stub_exit=status)
    # The stub ran (so the status is ruff's, not the launcher's own exit 2) and the
    # launcher handed its status on unchanged.
    assert "ARG=ruff@1.2.3" in result.stdout.splitlines()
    assert result.returncode == status


def test_the_callers_working_folder_is_kept(harness: Harness, tmp_path: Path) -> None:
    harness.pin(GOOD)
    elsewhere = tmp_path / "elsewhere"
    elsewhere.mkdir()
    result = harness.run("check", cwd=elsewhere)
    assert result.returncode == 0, result.stderr
    # ruff finds its config from the caller's folder, so the launcher must not leave it.
    assert result.stdout.splitlines()[0] == f"CWD={os.path.realpath(elsewhere)}"
    assert result.stdout.splitlines()[0] != f"CWD={os.path.realpath(harness.root)}"


def test_a_missing_uvx_exits_127_and_names_uv(harness: Harness) -> None:
    harness.pin(GOOD)
    result = harness.run("--version", with_uvx=False)
    assert result.returncode == 127
    assert "uv" in result.stderr
    assert result.stdout == ""


@pytest.mark.parametrize("kind", ["absolute", "relative", "chained"])
def test_the_root_is_found_through_a_symlink_to_the_script(
    harness: Harness, tmp_path: Path, kind: str
) -> None:
    harness.pin(GOOD)
    # A decoy pin next to the link: reading the root from the link's own folder would
    # find it and run the wrong version.
    other = tmp_path / "other"
    (other / "bin").mkdir(parents=True)
    (other / ".ruff-version").write_bytes(b"9.9.9\n")
    link = other / "bin" / "ruffl"
    if kind == "absolute":
        link.symlink_to(harness.script)
    elif kind == "relative":
        link.symlink_to(os.path.relpath(harness.script, link.parent))
    else:
        first = other / "bin" / "first"
        first.symlink_to(harness.script)
        link.symlink_to("first")
    elsewhere = tmp_path / "elsewhere"
    elsewhere.mkdir()
    result = harness.run("--version", script=link, cwd=elsewhere)
    assert result.returncode == 0, result.stderr
    assert result.stdout.splitlines() == [
        f"CWD={os.path.realpath(elsewhere)}",
        "ARG=ruff@1.2.3",
        "ARG=--version",
    ]
