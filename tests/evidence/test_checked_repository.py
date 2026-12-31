"""Evidence runs git on a checked repository, its program settings switched off."""

from __future__ import annotations

import subprocess
from pathlib import Path

import pytest

from superclaude.cli.evidence import checked_repo

from .cli_repo import ROOT

HELPER = ROOT / "src/superclaude/skills/sc-implement-protocol/scripts/checked_git.sh"


def git(folder: Path, *args: str) -> None:
    subprocess.run(["git", "-C", str(folder), *args], check=True, capture_output=True)


def program(marker: Path) -> str:
    return f"touch '{marker}'; false"


def capture(repo):
    args = ("capture", "--kind", "command", "--out", "summary.md", "--owner", "o")
    return repo.run(*args, "--", "echo", "hi")


def test_a_dev_link_file_naming_another_git_folder_starts_nothing(repo, tmp_path):
    repo.write("f.txt", "x\n")
    repo.commit()
    marker = tmp_path / "marker"
    dev = repo.path / ".dev"
    (dev / "store").mkdir(parents=True)
    git(dev / "store", "init", "-q", "--bare")
    git(dev / "store", "config", "core.bare", "false")
    (dev / ".git").write_text("gitdir: store\n")
    (dev / "keep.md").write_text("x\n")
    git(dev, "add", "keep.md")
    git(dev, "config", "core.fsmonitor", program(marker))
    assert not marker.exists()

    result = capture(repo)
    assert not marker.exists(), result.output
    assert result.exit_code == 0, result.output
    assert repo.run("check", "--files", ".dev/gone.md").exit_code == 2
    assert not marker.exists()


def test_settings_of_the_checkout_start_nothing(repo, tmp_path):
    repo.write("f.txt", "x\n")
    repo.commit()
    marker = tmp_path / "marker"
    hooks = tmp_path / "hooks"
    hooks.mkdir()
    (hooks / "post-index-change").write_text(f"#!/bin/sh\ntouch '{marker}'\n")
    (hooks / "post-index-change").chmod(0o755)
    repo.git("config", "core.fsmonitor", program(marker))
    repo.git("config", "core.hooksPath", str(hooks))

    assert capture(repo).exit_code == 0
    assert repo.run("check", "--files", "f.txt").exit_code == 0
    assert repo.run("check", "--files", "gone.txt").exit_code == 2
    assert not marker.exists()


def _own_folder(repo, tmp_path):
    (repo.path / ".dev").mkdir()
    git(repo.path / ".dev", "init", "-q")


def _link_into_checkout_data(repo, tmp_path):
    data = repo.path / ".git/modules/.dev"
    data.parent.mkdir()
    git(repo.path, "init", "-q", f"--separate-git-dir={data}", ".dev")


def _link_elsewhere(repo, tmp_path):
    git(repo.path, "init", "-q", f"--separate-git-dir={tmp_path / 'other'}", ".dev")


def _plain(repo, tmp_path):
    (repo.path / ".dev").mkdir()


def _files_without_git_entry(repo, tmp_path):
    (repo.path / ".dev").mkdir()
    git(repo.path / ".dev", "init", "-q", "--bare")


def _empty_git_folder(repo, tmp_path):
    (repo.path / ".dev/.git").mkdir(parents=True)


def _linked_folder(repo, tmp_path):
    git(tmp_path, "init", "-q", "elsewhere")
    (repo.path / ".dev").symlink_to(tmp_path / "elsewhere")


@pytest.mark.parametrize(
    "build, own",
    [
        (_own_folder, True),
        (_link_into_checkout_data, True),
        (_link_elsewhere, False),
        (_plain, False),
        (_files_without_git_entry, False),
        (_empty_git_folder, False),
        (_linked_folder, False),
    ],
)
def test_dev_is_its_own_repository_by_the_rule_of_the_shell_helper(
    repo, tmp_path, build, own
):
    build(repo, tmp_path)
    script = '. "$1"; sc_dev "$2"'
    shell = subprocess.run(
        ["bash", "-c", script, "_", str(HELPER), str(repo.path)], capture_output=True
    )
    assert checked_repo.own_dev(repo.path) is own
    assert (shell.returncode == 0) is own


def test_capture_in_a_checkout_with_its_own_dev_repository(repo, tmp_path):
    repo.write("f.txt", "x\n")
    repo.commit()
    _link_into_checkout_data(repo, tmp_path)
    result = capture(repo)
    assert result.exit_code == 0, result.output
    assert repo.spooled()


def test_the_users_own_config_folder_is_kept(monkeypatch):
    monkeypatch.setenv("XDG_CONFIG_HOME", "/nonexistent/xdg")
    monkeypatch.setenv("GIT_DIR", "/nonexistent/repo")
    kept = checked_repo.environment()
    assert kept["XDG_CONFIG_HOME"] == "/nonexistent/xdg" and "GIT_DIR" not in kept
