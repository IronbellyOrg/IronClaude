"""Tests for tests/hooks/git_mode.py (issue 1639).

A checkout made under umask 077 shows an executable file as mode 700. The helper must pass
then, and must still fail when git stores the file as 100644 or the owner cannot execute it.
Every case builds its own throwaway repository in `tmp_path`; no tracked file is touched.
"""

from __future__ import annotations

import os
import subprocess
from pathlib import Path

import pytest

from tests.hooks.git_mode import _GIT_ENV_VARS, assert_git_executable


def _git(root: Path, *args: str) -> None:
    env = {k: v for k, v in os.environ.items() if k not in _GIT_ENV_VARS}
    subprocess.run(
        ["git", "-C", str(root), *args],
        check=True,
        capture_output=True,
        text=True,
        env=env,
    )


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    root = tmp_path / "repo"
    root.mkdir()
    _git(root, "init", "-q")
    return root


def _tracked_script(root: Path, disk_mode: int) -> Path:
    """A script added to the index while it has `disk_mode` on disk."""
    script = root / "run.sh"
    script.write_text("#!/bin/bash\nexit 0\n")
    script.chmod(disk_mode)
    _git(root, "add", "run.sh")
    return script


def test_stored_executable_passes_when_the_disk_mode_is_700(repo: Path) -> None:
    script = _tracked_script(repo, 0o755)
    script.chmod(0o700)
    assert_git_executable(script)


def test_file_created_under_umask_077_and_stored_100755_passes(repo: Path) -> None:
    script = repo / "run.sh"
    old = os.umask(0o077)
    try:
        # open() applies the umask the way a checkout does; chmod() would not
        fd = os.open(script, os.O_CREAT | os.O_WRONLY, 0o755)
    finally:
        os.umask(old)
    with os.fdopen(fd, "w") as handle:
        handle.write("#!/bin/bash\nexit 0\n")
    assert script.stat().st_mode & 0o777 == 0o700
    _git(repo, "add", "run.sh")
    assert_git_executable(script)


def test_file_stored_100644_fails_even_with_755_on_disk(repo: Path) -> None:
    script = _tracked_script(repo, 0o755)
    _git(repo, "update-index", "--chmod=-x", "run.sh")
    assert script.stat().st_mode & 0o777 == 0o755
    with pytest.raises(AssertionError) as caught:
        assert_git_executable(script)
    assert str(script.resolve()) in str(caught.value)
    assert "100644" in str(caught.value)


def test_file_stored_100755_fails_when_the_owner_cannot_execute(repo: Path) -> None:
    script = _tracked_script(repo, 0o755)
    script.chmod(0o600)
    with pytest.raises(AssertionError) as caught:
        assert_git_executable(script)
    assert str(script.resolve()) in str(caught.value)
    assert "owner execute" in str(caught.value)


def test_file_that_was_never_added_fails(repo: Path) -> None:
    script = repo / "loose.sh"
    script.write_text("#!/bin/bash\nexit 0\n")
    script.chmod(0o755)
    with pytest.raises(AssertionError, match="not tracked"):
        assert_git_executable(script)


def test_git_missing_from_path_fails(repo: Path, monkeypatch) -> None:
    script = _tracked_script(repo, 0o755)
    monkeypatch.setenv("PATH", str(repo.parent / "no-bin"))
    with pytest.raises(AssertionError, match="git is not on PATH"):
        assert_git_executable(script)


def test_git_ls_files_exiting_non_zero_fails(tmp_path: Path, monkeypatch) -> None:
    broken = tmp_path / "bad"
    (broken / ".git").mkdir(parents=True)  # a folder that is not a repository
    script = broken / "run.sh"
    script.write_text("#!/bin/bash\nexit 0\n")
    script.chmod(0o755)
    # stop git from finding a parent repository above tmp_path
    monkeypatch.setenv("GIT_CEILING_DIRECTORIES", str(tmp_path))
    with pytest.raises(AssertionError, match="git ls-files failed"):
        assert_git_executable(script)


def test_file_outside_a_git_work_tree_is_skipped(tmp_path: Path) -> None:
    if any((parent / ".git").exists() for parent in tmp_path.parents):
        pytest.skip("tmp_path sits inside a git work tree")
    script = tmp_path / "loose.sh"
    script.write_text("#!/bin/bash\nexit 0\n")
    script.chmod(0o755)
    with pytest.raises(pytest.skip.Exception, match="outside a git work tree"):
        assert_git_executable(script)
