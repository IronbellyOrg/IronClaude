"""``discover``: the ready checkouts of a workspace (issue 1561, tasks 2 and 3).

Everything runs on temporary folders. Discovery writes nothing, so the engine state folder stays empty.
"""

from __future__ import annotations

import json
import os
import subprocess

import pytest

from superclaude.cli.engine import discover as disc
from superclaude.cli.engine.discover import (
    ExcludeUnreadable,
    NoWorkspace,
    discover,
    is_ready,
    load_excludes,
)

SHA = "0123456789abcdef0123456789abcdef01234567"


@pytest.fixture
def ws(tmp_path, monkeypatch):
    """A workspace folder, an empty state home and a home with no exclude file."""
    xdg = tmp_path / "xdg"
    xdg.mkdir()
    monkeypatch.setenv("XDG_STATE_HOME", str(xdg))
    monkeypatch.setenv("HOME", str(tmp_path / "home"))
    # no real Orca: a missing file makes the Orca source report ``missing`` (tests of the source pass a fake runner)
    monkeypatch.setenv("ORCA_CLI_COMMAND", str(tmp_path / "no-orca"))
    root = tmp_path / "workspaces"
    root.mkdir()
    return root


def make_checkout(parent, name, head=f"{SHA}\n", loose=None, packed=None):
    """A folder with a real ``.git`` whose HEAD is ``head``; ``loose`` is a ref file, ``packed`` a line."""
    folder = parent / name
    git = folder / ".git"
    git.mkdir(parents=True)
    if head is not None:
        (git / "HEAD").write_text(head, encoding="utf-8")
    if loose is not None:
        ref = git / loose
        ref.parent.mkdir(parents=True, exist_ok=True)
        ref.write_text(SHA + "\n", encoding="utf-8")
    if packed is not None:
        (git / "packed-refs").write_text(
            f"# pack-refs with: peeled\n{SHA} {packed}\n", encoding="utf-8"
        )
    return folder


def state_tree(tmp_path):
    return sorted(p.name for p in (tmp_path / "xdg").rglob("*"))


# --- readiness -------------------------------------------------------------------------------


def test_a_sha_head_is_ready(ws):
    folder = make_checkout(ws, "alpha")
    assert discover(ws) == [folder.resolve()]


def test_a_loose_ref_head_is_ready(ws):
    make_checkout(ws, "alpha", head="ref: refs/heads/main\n", loose="refs/heads/main")
    assert [p.name for p in discover(ws)] == ["alpha"]


def test_a_packed_ref_head_is_ready(ws):
    make_checkout(ws, "alpha", head="ref: refs/heads/main\n", packed="refs/heads/main")
    assert [p.name for p in discover(ws)] == ["alpha"]


@pytest.mark.parametrize(
    "kwargs",
    [
        {"head": None},  # a clone that has not written HEAD yet
        {"head": ""},
        {
            "head": "ref: refs/heads/main\n"
        },  # unborn branch: no loose ref, no packed-refs
        {"head": "ref: refs/heads/main\n", "packed": "refs/heads/other"},
        {"head": "ref: heads/main\n", "loose": "heads/main"},  # not under refs/
        {"head": "ref: refs/../HEAD\n"},
        {"head": "not a head\n"},
        {"head": SHA[:-1] + "\n"},  # 39 hex digits
        {"head": SHA.upper() + "\n"},  # git writes lower case
    ],
)
def test_an_incomplete_clone_is_not_ready(ws, kwargs):
    folder = make_checkout(ws, "alpha", **kwargs)
    assert not is_ready(folder)
    assert discover(ws) == []


def test_a_huge_head_is_not_ready(ws):
    folder = make_checkout(ws, "alpha", head="x" * (disc.HEAD_LIMIT + 10))
    assert not is_ready(folder)


def test_hidden_children_are_skipped(ws):
    make_checkout(ws, ".hidden")
    assert discover(ws) == []


def test_a_git_symlink_is_not_a_checkout(ws, tmp_path):
    real = make_checkout(tmp_path, "elsewhere")
    folder = ws / "alpha"
    folder.mkdir()
    (folder / ".git").symlink_to(real / ".git", target_is_directory=True)
    assert discover(ws) == []


def test_a_linked_worktree_with_a_git_file_is_left_out(ws):
    folder = ws / "alpha"
    folder.mkdir()
    (folder / ".git").write_text("gitdir: /nowhere\n", encoding="utf-8")
    assert discover(ws) == []


def test_a_plain_file_and_a_folder_without_git_are_left_out(ws):
    (ws / "notes.txt").write_text("x", encoding="utf-8")
    (ws / "plain").mkdir()
    assert discover(ws) == []


def test_a_symlinked_child_resolving_to_a_listed_child_is_returned_once(ws):
    real = make_checkout(ws, "alpha")
    (ws / "beta").symlink_to(real, target_is_directory=True)
    assert discover(ws) == [real.resolve()]


def test_the_result_is_sorted_and_resolved(ws):
    make_checkout(ws, "b")
    make_checkout(ws, "a")
    assert discover(ws) == [(ws / "a").resolve(), (ws / "b").resolve()]


# --- the exclude file (source test A7) -------------------------------------------------------


def test_an_excluded_checkout_is_not_returned(ws, tmp_path):
    make_checkout(ws, "alpha")
    beta = make_checkout(ws, "beta")
    listing = tmp_path / "exclude"
    listing.write_text(f"\nrelative/path\n{beta}\n", encoding="utf-8")

    assert [p.name for p in discover(ws, exclude_file=listing)] == ["alpha"]


def test_an_absent_exclude_file_excludes_nothing(ws, tmp_path):
    make_checkout(ws, "alpha")
    make_checkout(ws, "beta")
    assert len(discover(ws, exclude_file=tmp_path / "missing")) == 2
    assert len(discover(ws)) == 2  # the default file is under the temporary HOME


def test_the_exclude_file_matches_by_resolved_path(ws, tmp_path):
    real = make_checkout(ws, "alpha")
    (ws / "beta").symlink_to(real, target_is_directory=True)
    link = tmp_path / "exclude"
    link.write_text(str(ws / "beta") + "\n", encoding="utf-8")
    assert discover(ws, exclude_file=link) == []


def test_an_unreadable_exclude_file_raises(ws, tmp_path):
    make_checkout(ws, "alpha")
    folder_as_file = tmp_path / "exclude"
    folder_as_file.mkdir()
    with pytest.raises(ExcludeUnreadable):
        discover(ws, exclude_file=folder_as_file)
    bad = tmp_path / "bytes"
    bad.write_bytes(b"\xff\xfe\x00")
    with pytest.raises(ExcludeUnreadable):
        load_excludes(bad)


def test_the_default_exclude_file_is_read_from_the_home_folder(ws, tmp_path):
    alpha = make_checkout(ws, "alpha")
    listing = tmp_path / "home" / ".aidev" / "engine-exclude"
    listing.parent.mkdir(parents=True)
    listing.write_text(str(alpha) + "\n", encoding="utf-8")
    assert discover(ws) == []


# --- the workspace itself --------------------------------------------------------------------


def test_a_missing_workspace_raises(tmp_path):
    with pytest.raises(NoWorkspace):
        discover(tmp_path / "nowhere")


def test_a_symlinked_workspace_raises(ws, tmp_path):
    make_checkout(ws, "alpha")
    link = tmp_path / "link"
    link.symlink_to(ws, target_is_directory=True)
    with pytest.raises(NoWorkspace):
        discover(link)


def test_a_file_as_workspace_raises(tmp_path):
    path = tmp_path / "file"
    path.write_text("x", encoding="utf-8")
    with pytest.raises(NoWorkspace):
        discover(path)


def test_discovery_writes_nothing(ws, tmp_path):
    make_checkout(ws, "alpha")
    before = sorted(os.listdir(ws))
    discover(ws)
    assert state_tree(tmp_path) == []
    assert sorted(os.listdir(ws)) == before


# --- the Orca source (source test A8) --------------------------------------------------------


class Runner:
    """A fake Orca runner: records its argv and answers with ``(exit code, stdout)`` or raises."""

    def __init__(self, reply=None, raises=None):
        self.reply, self.raises, self.calls = reply, raises, []

    def __call__(self, args):
        self.calls.append(list(args))
        if self.raises is not None:
            raise self.raises
        return self.reply


def repos(*rows):
    return (0, json.dumps({"ok": True, "result": {"repos": list(rows)}}))


def row(path, kind="git"):
    return {"path": str(path), "kind": kind, "displayName": "x"}


def states(ws, runner, **kwargs):
    seen = []
    found = discover(ws, runner=runner, on_orca=seen.append, **kwargs)
    return found, seen


def test_an_orca_repo_outside_the_workspace_is_added(ws, tmp_path):
    outside = make_checkout(tmp_path / "elsewhere", "gamma")
    alpha = make_checkout(ws, "alpha")
    runner = Runner(repos(row(outside)))

    found, seen = states(ws, runner)

    assert sorted(found) == sorted([outside.resolve(), alpha.resolve()])
    assert seen == ["ok"]
    assert runner.calls == [["repo", "list", "--json"]]  # one call, exactly this argv


def test_a_nested_clone_listed_by_orca_is_added(ws):
    nested = make_checkout(ws / "org", "repo")
    assert states(ws, Runner(repos(row(nested))))[0] == [nested.resolve()]


def test_a_path_found_by_both_sources_appears_once(ws):
    alpha = make_checkout(ws, "alpha")
    found, _ = states(ws, Runner(repos(row(alpha))))
    assert found == [alpha.resolve()]


def test_rows_of_another_kind_or_shape_are_dropped(ws, tmp_path):
    folder = make_checkout(tmp_path / "elsewhere", "folder")
    runner = Runner(
        repos(
            row(folder, kind="folder"),
            {"kind": "git"},  # no path
            {"kind": "git", "path": "relative/path"},
            "not a row",
        )
    )
    assert states(ws, runner)[0] == []


def test_an_orca_listed_path_that_is_not_ready_is_dropped(ws, tmp_path):
    half = make_checkout(tmp_path / "elsewhere", "half", head=None)
    assert states(ws, Runner(repos(row(half))))[0] == []


def test_an_orca_only_path_named_in_the_exclude_file_is_dropped(ws, tmp_path):
    outside = make_checkout(tmp_path / "elsewhere", "gamma")
    listing = tmp_path / "exclude"
    listing.write_text(str(outside) + "\n", encoding="utf-8")
    assert states(ws, Runner(repos(row(outside))), exclude_file=listing)[0] == []


@pytest.mark.parametrize(
    ("runner", "state"),
    [
        (Runner(raises=FileNotFoundError("no binary")), "missing"),
        (Runner(raises=subprocess.TimeoutExpired("cmd", 30)), "failed"),
        (Runner(raises=PermissionError("denied")), "failed"),
        (Runner(reply=(1, "")), "failed"),
        (Runner(reply=(0, "this is not json")), "failed"),
        (
            Runner(reply=(0, json.dumps({"ok": False, "result": {"repos": []}}))),
            "failed",
        ),
        (Runner(reply=(0, json.dumps({"ok": True, "result": {"runs": []}}))), "failed"),
        (Runner(reply=(0, json.dumps([1, 2]))), "failed"),
    ],
)
def test_an_orca_failure_leaves_the_folder_scan(ws, runner, state):
    alpha = make_checkout(ws, "alpha")
    found, seen = states(ws, runner)
    assert found == [alpha.resolve()]
    assert seen == [state]


def test_the_default_runner_is_the_engine_runner():
    from superclaude.cli.engine.orca import orca_runner

    assert disc.orca_repos.__defaults__[0] is orca_runner
    assert disc.ORCA_REPO_LIST == ["repo", "list", "--json"]
    assert disc.SOURCES == (disc.orca_repos, disc.folder_checkouts)


def test_a_missing_binary_is_the_missing_state_with_the_default_runner(ws):
    seen = []
    discover(
        ws, on_orca=seen.append
    )  # the fixture points the command at a file that is not there
    assert seen == ["missing"]
