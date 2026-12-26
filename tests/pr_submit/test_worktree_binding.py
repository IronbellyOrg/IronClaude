"""The head binding against a named folder (issue 1366, ``--worktree``).

``worktree_same_repo`` is a pure string check on the repository's shared data folder.
The real-version-control cases show why the binding must read the named folder: the
coordinator checkout sits on another branch than the pull request head, so reads of the
current folder halt with ``pr_head_mismatch`` while reads of the named folder bind.
All repositories live in pytest temporary folders (``make_repos``).
"""

from __future__ import annotations

from pathlib import Path

import pytest

from superclaude.pr_submit.fsm import parse_args, pr_head_ok, worktree_same_repo
from tests.pr_submit.test_conflict_scripts import GIT, Repos, make_repos

needs_git = pytest.mark.skipif(GIT is None, reason="git is not available here")


@pytest.mark.parametrize(
    ("target", "current", "expected"),
    [
        ("/r/.git", "/r/.git", True),
        ("/r/.git/", "/r/.git", True),
        ("/r/./.git", "/r/.git", True),
        ("/r/.git", "/other/.git", False),
        (".git", ".git", False),
        ("/r/.git", "rel/.git", False),
        ("", "/r/.git", False),
        ("/r/.git", "", False),
        (None, "/r/.git", False),
        ("/r/.git", None, False),
        ("null", "/r/.git", False),
        ("/r/.git", "null", False),
    ],
)
def test_worktree_same_repo_truth_table(target, current, expected):
    assert worktree_same_repo(target, current) is expected


def test_worktree_option_parses():
    assert parse_args([]).worktree is None
    assert parse_args(["--worktree", "/x"]).worktree == "/x"


def test_head_binding_bullet_keeps_its_halt_and_holds_no_naming_note():
    """Issue 1418: the naming warning is its own bullet; the binding is unchanged."""
    skill = (
        Path(__file__).resolve().parents[2]
        / "src/superclaude/skills/sc-pr-submit-protocol/SKILL.md"
    ).read_text(encoding="utf-8")
    bullet = next(
        ln for ln in skill.splitlines() if ln.startswith("- **Wave 0 head binding")
    )
    assert "pr_head_mismatch" in bullet and "pr_head_ok" in bullet
    assert "Worktrees and branches" not in bullet
    assert "branch-name note" not in bullet


def _common_dir(repos: Repos, folder: Path) -> str:
    return repos.git(
        folder, "rev-parse", "--path-format=absolute", "--git-common-dir"
    ).strip()


def _read(repos: Repos, cwd: Path, *, named: Path | None = None) -> tuple[str, str]:
    """Branch and commit as the SKILL reads them: of ``cwd``, or ``-C <named>``."""
    prefix = ["-C", str(named)] if named else []
    branch = repos.git(cwd, *prefix, "branch", "--show-current").strip()
    sha = repos.git(cwd, *prefix, "rev-parse", "HEAD").strip()
    return branch, sha


@pytest.fixture
def bound(tmp_path: Path):
    """Coordinator checkout on ``coordinator``; ``pr`` published and checked out in a
    linked worktree. Returns ``(repos, linked, published_sha)``."""
    repos = make_repos(tmp_path)
    repos.git(repos.work, "checkout", "-q", "-b", "coordinator")
    linked = tmp_path / "linked"
    repos.git(repos.work, "worktree", "add", "-q", str(linked), "pr")
    published = repos.commit(linked, {"pr.txt": "pr\n"}, "pr change")
    repos.git(linked, "push", "-q", "origin", "pr:pr")
    return repos, linked, published


@needs_git
def test_head_binding_reads_the_named_folder(bound):
    repos, linked, published = bound
    # Reads of the current folder: other branch, other commit -> pr_head_mismatch.
    branch, sha = _read(repos, repos.work)
    assert branch == "coordinator"
    assert not pr_head_ok(branch, sha, "pr", published, False)
    # Reads of the named folder bind to the published head.
    branch, sha = _read(repos, repos.work, named=linked)
    assert (branch, sha) == ("pr", published)
    assert pr_head_ok(branch, sha, "pr", published, False)


@needs_git
def test_unpublished_commit_in_the_named_folder_breaks_the_binding(bound):
    repos, linked, published = bound
    repos.commit(linked, {"local.txt": "local\n"}, "not published")
    branch, sha = _read(repos, repos.work, named=linked)
    assert branch == "pr"
    assert sha != published
    assert not pr_head_ok(branch, sha, "pr", published, False)


@needs_git
def test_same_repo_check_on_real_common_dirs(bound, tmp_path: Path):
    repos, linked, _ = bound
    current = _common_dir(repos, repos.work)
    assert worktree_same_repo(_common_dir(repos, linked), current)
    other = tmp_path / "other"
    repos.git(tmp_path, "init", "-q", "-b", "main", str(other))
    assert not worktree_same_repo(_common_dir(repos, other), current)
