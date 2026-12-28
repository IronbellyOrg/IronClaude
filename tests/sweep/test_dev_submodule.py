"""Unsaved work inside a ``.dev`` submodule, read without running its settings (issue 1442).

Real git on throwaway repositories only.
"""

from __future__ import annotations

import os
from pathlib import Path

import pytest

from superclaude.cli.sweep import probes

from .test_git_config_hole import git, make_repo

ALLOW_FILE = ("-c", "protocol.file.allow=always")


def mount(main: Path, source: Path, at: str = ".dev") -> None:
    git(main, *ALLOW_FILE, "submodule", "add", "-q", str(source), at)
    git(main, "commit", "-q", "-m", f"mount {at}")


def plain_repo(path: Path, files: dict[str, str]) -> Path:
    path.mkdir()
    git(path, "init", "-q", "-b", "main")
    for name, text in files.items():
        (path / name).write_text(text)
    git(path, "add", "-A")
    git(path, "commit", "-q", "-m", "seed")
    return path


@pytest.fixture(autouse=True)
def isolated_config(monkeypatch):
    """No host config, no inherited GIT_CONFIG_* keys, a fixed identity. Importing the
    fixture of ``test_git_config_hole`` instead breaks ``pytest --fixtures``."""
    for key in [k for k in os.environ if k.startswith("GIT_CONFIG")]:
        monkeypatch.delenv(key)
    for key, value in {
        "GIT_CONFIG_GLOBAL": "/dev/null",
        "GIT_CONFIG_NOSYSTEM": "1",
        "GIT_AUTHOR_NAME": "Sweep Test",
        "GIT_AUTHOR_EMAIL": "sweep-test@example.com",
        "GIT_COMMITTER_NAME": "Sweep Test",
        "GIT_COMMITTER_EMAIL": "sweep-test@example.com",
        "GIT_TERMINAL_PROMPT": "0",
    }.items():
        monkeypatch.setenv(key, value)


@pytest.fixture
def world(tmp_path):
    """(linked worktree with .dev fetched, marker, run) over a repository with a .dev."""
    main, _, marker = make_repo(tmp_path)
    mount(main, plain_repo(tmp_path / "devsrc", {"a.md": "aaaa\n"}))

    def worktree(fetch: bool = True) -> Path:
        path = tmp_path / "sub-wt"
        git(main, "worktree", "add", "-q", str(path), "-b", "sub")
        if fetch:
            git(path, *ALLOW_FILE, "submodule", "update", "-q", "--init", ".dev")
        return path

    program = tmp_path / "program.sh"
    program.write_text(f"#!/bin/sh\ntouch {marker}\ncat\n")
    program.chmod(0o755)
    return tmp_path, worktree, program, marker


def read(path: Path):
    return probes.read_worktree(path, probes.Budget())


@pytest.mark.integration
def test_a_clean_dev_submodule_is_clean(world):
    _, worktree, _, _ = world
    state, row = read(worktree())
    assert (row.coverage, state.uncommitted) == ("read", False)


@pytest.mark.parametrize("fetched", [True, False], ids=["fetched", "unfetched"])
@pytest.mark.integration
def test_an_unsaved_file_in_dev_is_reported(world, fetched):
    _, worktree, _, _ = world
    path = worktree(fetched)
    (path / ".dev/tasks").mkdir(parents=True)
    (path / ".dev/tasks/new.md").write_text("x\n")
    state, _ = read(path)
    assert state.uncommitted is True
    assert state.dev_tasks_unsaved is True
    assert ".dev/tasks/new.md" in state.changed_paths


def assert_unknown_and_not_run(path: Path, marker: Path) -> None:
    state, row = read(path)
    assert state.status_read is False and state.uncommitted is None
    assert row.unscanned == probes.DEV_CONFIG_REASON
    assert not marker.exists()


def make_stale(path: Path) -> None:
    (path / ".dev/a.md").write_text("aaaa\n")  # git must re-read it: a filter would run


@pytest.mark.parametrize("key", ["filter.x.clean", "core.fsmonitor"])
@pytest.mark.integration
def test_a_program_named_by_dev_config_is_not_run(world, key):
    _, worktree, program, marker = world
    path = worktree()
    git(path / ".dev", "config", key, str(program))
    make_stale(path)
    assert_unknown_and_not_run(path, marker)


@pytest.mark.integration
def test_a_filter_named_only_in_an_included_file_is_not_run(world):
    tmp_path, worktree, program, marker = world
    path = worktree()
    included = tmp_path / "extra.cfg"
    included.write_text(f'[filter "x"]\n\tclean = {program}\n')
    git(path / ".dev", "config", "include.path", str(included))
    modules = git(path / ".dev", "rev-parse", "--git-dir").strip()
    (Path(modules) / "info/attributes").write_text("*.md filter=x\n")
    make_stale(path)
    assert_unknown_and_not_run(path, marker)


@pytest.mark.integration
def test_a_submodule_nested_in_dev_is_not_entered(world):
    tmp_path, worktree, program, marker = world
    path = worktree()
    inner = plain_repo(tmp_path / "inner", {"i.md": "iiii\n"})
    mount(path / ".dev", inner, "inner")
    git(path / ".dev/inner", "config", "filter.x.clean", str(program))
    git_dir = git(path / ".dev/inner", "rev-parse", "--git-dir").strip()
    (path / ".dev/inner" / git_dir / "info").mkdir(exist_ok=True)
    (path / ".dev/inner" / git_dir / "info/attributes").write_text("*.md filter=x\n")
    (path / ".dev/inner/i.md").write_text("iiii\n")
    marker.unlink(missing_ok=True)
    state, row = read(path)
    assert row.coverage == "read", row
    assert not marker.exists()


@pytest.mark.integration
def test_an_unreadable_dev_is_never_clean(world):
    _, worktree, _, _ = world
    path = worktree()
    (path / ".dev/.git").write_text("gitdir: /nonexistent\n")
    state, row = read(path)
    assert state.status_read is False and row.coverage == "unscanned"


@pytest.mark.integration
def test_only_the_two_dev_config_reads_were_added(world):
    assert probes.DEV_CONFIG_GIT == (
        ("config", "--file", "config", "--list", "-z"),
        ("config", "--file", "config.worktree", "--list", "-z"),
    )
    for argv in (
        ("config", "--file", "/etc/passwd", "--list", "-z"),
        ("config", "--file", "config", "--add", "a.b"),
    ):
        with pytest.raises(ValueError):
            probes.check_git_args(argv)
