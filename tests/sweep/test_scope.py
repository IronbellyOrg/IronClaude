"""Unit tests of the project scope (`superclaude.cli.sweep.scope`); tmp_path only, no Orca, no git."""

from __future__ import annotations

from pathlib import Path

import pytest

from superclaude.cli.sweep import scope as scope_mod
from superclaude.cli.sweep.scope import (
    ledger_entry_in_scope,
    path_of_ident,
    project_scope,
)


def _main(tmp_path: Path, name: str = "Alpha") -> Path:
    main = tmp_path / "ws" / name
    (main / ".git" / "worktrees").mkdir(parents=True)
    return main


def _linked(tmp_path: Path, main: Path, where: Path, target: str | None = None) -> Path:
    """A linked worktree folder at `where` whose `.git` file points into `main`."""
    where.mkdir(parents=True, exist_ok=True)
    gitdir = target or str(main / ".git" / "worktrees" / where.name)
    (where / ".git").write_text(f"gitdir: {gitdir}\n")
    return where


def test_git_folder_gives_known_scope(tmp_path: Path):
    root = tmp_path / "root"
    (root / ".git").mkdir(parents=True)
    scope = project_scope(root)
    assert scope.known
    assert scope.main == root.resolve()
    assert scope.worktree_folder == root.resolve().parent / "worktrees" / root.name
    assert scope.reason is None


def test_pointer_file_with_absolute_target(tmp_path: Path):
    main = _main(tmp_path)
    wt = _linked(tmp_path, main, tmp_path / "ws" / "worktrees" / "Alpha" / "a1")
    scope = project_scope(wt)
    assert scope.known and scope.main == main.resolve()
    assert scope.worktree_folder == main.resolve().parent / "worktrees" / "Alpha"
    assert set(scope.folders) == {wt.resolve(), main.resolve(), scope.worktree_folder}


def test_pointer_file_with_relative_target(tmp_path: Path):
    main = _main(tmp_path)
    wt = tmp_path / "ws" / "worktrees" / "Alpha" / "a2"
    wt.mkdir(parents=True)
    rel = Path("..") / ".." / ".." / "Alpha" / ".git" / "worktrees" / "a2"
    (wt / ".git").write_text(f"gitdir: {rel}\n")
    scope = project_scope(wt)
    assert scope.known and scope.main == main.resolve()


def test_root_outside_main_and_worktree_folder_stays_in_scope(tmp_path: Path):
    main = _main(tmp_path)
    sibling = _linked(tmp_path, main, tmp_path / "x")  # like `git worktree add ../x`
    scope = project_scope(sibling)
    assert scope.known
    assert sibling.resolve() in scope.folders
    assert scope.contains(sibling)
    assert scope.contains(sibling / "sub" / "file.txt")
    assert scope.contains(main)
    assert not scope.contains(tmp_path / "other")


def test_no_git_at_all_is_unreadable(tmp_path: Path):
    root = tmp_path / "root"
    root.mkdir()
    scope = project_scope(root)
    assert not scope.known and scope.reason == ".git not readable"
    assert scope.folders == (root.resolve(),)


def test_unreadable_pointer_is_simulated_without_permission_bits(tmp_path, monkeypatch):
    root = tmp_path / "root"
    root.mkdir()
    (root / ".git").write_text("gitdir: /whatever\n")
    real_open = Path.open

    def boom(self, *args, **kwargs):
        if self.name == ".git":
            raise PermissionError("denied")
        return real_open(self, *args, **kwargs)

    monkeypatch.setattr(Path, "open", boom)
    scope = project_scope(root)
    assert not scope.known and scope.reason == ".git not readable"
    assert scope.folders == (root.resolve(),)


def test_pointer_over_the_limit_is_too_large(tmp_path: Path):
    root = tmp_path / "root"
    root.mkdir()
    (root / ".git").write_text("gitdir: /x/" + "a" * scope_mod.GIT_POINTER_LIMIT + "\n")
    scope = project_scope(root)
    assert not scope.known and scope.reason == ".git pointer too large"
    assert scope.folders == (root.resolve(),)


@pytest.mark.parametrize("target", ["{main}/.git/modules/x", "/nonexistent", ""])
def test_unexpected_pointer_shapes(tmp_path: Path, target: str):
    main = _main(tmp_path)
    root = tmp_path / "root"
    root.mkdir()
    (root / ".git").write_text("gitdir: " + target.format(main=main) + "\n")
    scope = project_scope(root)
    assert not scope.known and scope.reason == ".git pointer has an unexpected shape"
    assert scope.folders == (root.resolve(),)


def test_pointer_without_gitdir_prefix_is_unexpected_shape(tmp_path: Path):
    root = tmp_path / "root"
    root.mkdir()
    (root / ".git").write_text("not a pointer\n")
    scope = project_scope(root)
    assert scope.reason == ".git pointer has an unexpected shape"


def test_valid_shape_but_main_git_is_not_a_folder(tmp_path: Path):
    main = tmp_path / "ws" / "Gone"
    main.mkdir(parents=True)  # no `.git` folder under it
    root = tmp_path / "root"
    root.mkdir()
    (root / ".git").write_text(f"gitdir: {main}/.git/worktrees/root\n")
    scope = project_scope(root)
    assert not scope.known and scope.reason == "main checkout .git not found"
    assert scope.folders == (root.resolve(),)


def test_contains(tmp_path: Path):
    main = _main(tmp_path)
    wt_folder = tmp_path / "ws" / "worktrees" / "Alpha"
    wt = _linked(tmp_path, main, wt_folder / "a1")
    scope = project_scope(wt)
    outside = tmp_path / "elsewhere"
    outside.mkdir()
    (wt_folder / "link").symlink_to(outside)
    assert scope.contains(main / "src")
    assert scope.contains(wt_folder / "a1" / "x.py")
    assert not scope.contains(
        tmp_path / "ws" / "worktrees" / "Alpha-x"
    )  # prefix sibling
    assert not scope.contains(wt_folder / "link")  # symlink that resolves outside
    assert not scope.contains(
        wt_folder / ".." / ".." / "elsewhere"
    )  # `..` that escapes
    assert scope.contains(
        wt_folder / "never-created"
    )  # a removed worktree still counts


def test_symlinked_worktree_folder_still_contains_its_worktrees(tmp_path: Path):
    # Orca may keep its worktrees on another disk, behind a `worktrees` symlink.
    main = _main(tmp_path)
    disk = tmp_path / "disk"
    (disk / main.name / "a1").mkdir(parents=True)
    (tmp_path / "ws" / "worktrees").symlink_to(disk)
    scope = project_scope(main)
    assert scope.worktree_folder == (disk / main.name).resolve()
    assert scope.contains(tmp_path / "ws" / "worktrees" / main.name / "a1")  # as listed
    assert scope.contains(disk / main.name / "a1")  # as resolved
    assert not scope.contains(disk / "other" / "a1")


def test_path_of_ident():
    assert path_of_ident("repo::/abs/path") == "/abs/path"
    assert path_of_ident("no-separator") is None
    assert path_of_ident("repo::relative/path") is None
    assert path_of_ident("repo::/abs/\x00path") is None
    assert path_of_ident(None) is None


def test_ledger_entry_in_scope(tmp_path: Path):
    root = tmp_path / "root"
    (root / ".git").mkdir(parents=True)
    scope = project_scope(root)
    inside = f"r::{root.resolve()}"
    outside = f"r::{tmp_path / 'other'}"
    assert ledger_entry_in_scope({}, scope)  # missing
    assert ledger_entry_in_scope({"live_worktree_ids": []}, scope)  # empty
    assert ledger_entry_in_scope({"live_worktree_ids": "junk"}, scope)  # not a list
    assert ledger_entry_in_scope(
        {"live_worktree_ids": ["no-path", 3]}, scope
    )  # unparseable
    assert ledger_entry_in_scope({"live_worktree_ids": [inside]}, scope)
    assert not ledger_entry_in_scope({"live_worktree_ids": [outside]}, scope)
    assert ledger_entry_in_scope(
        {"live_worktree_ids": [outside, inside]}, scope
    )  # a mix
