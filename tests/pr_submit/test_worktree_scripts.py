"""The three conflict scripts act on a named linked worktree (issue 1366, ``--worktree``).

Setup as in ``test_worktree_binding.py``: the coordinator checkout is on branch
``coordinator`` and the pull request branch ``pr`` is checked out only in a linked
worktree. Every merge here starts inside that linked worktree, and the scripts run
from the coordinator checkout, so each case fails when a script ignores ``--worktree``.
The shared helpers of ``test_conflict_scripts.py`` hardcode ``repos.work``, so this file
has its own helpers that read the linked worktree. All repositories live in pytest
temporary folders (``make_repos``).
"""

from __future__ import annotations

import json
import subprocess
from dataclasses import dataclass
from pathlib import Path

import pytest

from tests.pr_submit.test_conflict_scripts import (
    EVIDENCE,
    FINISH,
    PROBE,
    ProbeRun,
    Repos,
    _merge_tree_works,
    make_repos,
)

pytestmark = pytest.mark.skipif(
    not _merge_tree_works(),
    reason="git merge-tree --write-tree (or jq) is not available here",
)

BAD_SHA = "0" * 40


@dataclass
class Bound:
    repos: Repos
    linked: Path
    base_sha: str
    merge_base: str


def _git_dir(repos: Repos, folder: Path) -> Path:
    out = repos.git(folder, "rev-parse", "--path-format=absolute", "--git-dir")
    return Path(out.strip())


def _merge_head(repos: Repos, folder: Path) -> Path:
    return _git_dir(repos, folder) / "MERGE_HEAD"


def _head(repos: Repos, folder: Path) -> str:
    return repos.git(folder, "rev-parse", "HEAD").strip()


def _make_bound(tmp_path: Path, *, start_merge: bool) -> Bound:
    repos = make_repos(tmp_path)
    repos.git(repos.work, "checkout", "-q", "-b", "coordinator")
    linked = tmp_path / "linked"
    repos.git(repos.work, "worktree", "add", "-q", str(linked), "pr")
    repos.commit(linked, {"pr.txt": "pr\n"}, "pr change")
    repos.git(linked, "push", "-q", "origin", "pr:pr")
    # A conflict between the base branch and the linked worktree's branch.
    repos.advance_base({"f.txt": "line1\nTHEIRS\nline3\n"})
    repos.commit(linked, {"f.txt": "line1\nOURS\nline3\n"}, "pr conflicting change")
    repos.git(linked, "fetch", "-q", "origin", "main")
    base_sha = repos.git(linked, "rev-parse", "origin/main").strip()
    merge_base = repos.git(linked, "merge-base", "HEAD", base_sha).strip()
    if start_merge:
        repos.git(
            linked, "merge", "-q", "--no-commit", "--no-ff", base_sha, check=False
        )
        assert _merge_head(repos, linked).exists(), "the setup merge did not start"
    return Bound(repos, linked, base_sha, merge_base)


@pytest.fixture
def clean(tmp_path: Path) -> Bound:
    return _make_bound(tmp_path, start_merge=False)


@pytest.fixture
def merging(tmp_path: Path) -> Bound:
    return _make_bound(tmp_path, start_merge=True)


def _run(b: Bound, script: Path, *args: str) -> ProbeRun:
    """Run ``script`` from the coordinator checkout; check the shared rules."""
    res = subprocess.run(
        [str(script), *args],
        cwd=b.repos.work,
        env=b.repos.env,
        text=True,
        capture_output=True,
        timeout=120,
    )
    # No temporary folder is left under either git directory; gh is never called.
    for folder in (b.repos.work, b.linked):
        assert not (_git_dir(b.repos, folder) / "sc-pr-submit-tmp").exists()
    assert b.repos.gh_call_lines() == []
    assert len(res.stdout.splitlines()) == 1, res.stdout
    return ProbeRun(res.returncode, res.stdout, res.stderr)


def _ops(b: Bound, *extra: str) -> ProbeRun:
    return _run(b, PROBE, "--repo", b.repos.repo_slug, "--ops-only", *extra)


def _evidence(b: Bound, out: Path, *extra: str) -> ProbeRun:
    return _run(
        b,
        EVIDENCE,
        "--path",
        "f.txt",
        "--out",
        str(out),
        "--base-sha",
        b.base_sha,
        "--merge-base",
        b.merge_base,
        *extra,
    )


def _precheck(b: Bound, *extra: str) -> ProbeRun:
    return _run(b, FINISH, "--base-sha", b.base_sha, "--precheck", *extra)


def test_full_probe_reports_the_linked_worktree_head(clean: Bound):
    b = clean
    args = ("--repo", b.repos.repo_slug, "--base", "main")
    linked_head = _head(b.repos, b.linked)
    coordinator_head = _head(b.repos, b.repos.work)
    assert linked_head != coordinator_head
    assert _run(b, PROBE, *args).payload["head_sha"] == coordinator_head
    named = _run(b, PROBE, *args, "--worktree", str(b.linked)).payload
    assert named["head_sha"] == linked_head
    assert named["clean"] is False  # the linked branch conflicts with main


def test_ops_only_reads_the_linked_worktree_merge(merging: Bound):
    b = merging
    named = _ops(b, "--worktree", str(b.linked)).payload
    assert named["foreign_op"] == "MERGE_HEAD"
    assert named["merge_head"] == b.base_sha
    plain = _ops(b).payload
    assert plain["foreign_op"] is None
    assert plain["merge_head"] is None


def test_evidence_needs_the_linked_worktree_for_its_merge(merging: Bound, tmp_path):
    b = merging
    without = _evidence(b, tmp_path / "ev-plain")
    assert without.returncode == 2
    assert without.stdout.strip() == "EVIDENCE_FAIL foreign_merge"
    with_wt = _evidence(b, tmp_path / "ev-named", "--worktree", str(b.linked))
    payload = with_wt.payload
    assert payload["missing"] == []
    assert {"stage1", "stage2", "stage3", "worktree"} <= set(payload["files"])
    ours = (tmp_path / "ev-named" / "stage2").read_text(encoding="utf-8")
    assert "OURS" in ours
    assert "<<<<<<<" in (tmp_path / "ev-named" / "worktree").read_text("utf-8")
    assert not (tmp_path / "ev-plain").exists()


def test_finish_precheck_needs_the_linked_worktree_for_its_merge(merging: Bound):
    b = merging
    without = _precheck(b)
    assert without.returncode == 2
    assert without.stdout.strip() == "FINISH_FAIL no_merge_head"
    named = _precheck(b, "--worktree", str(b.linked))
    assert named.returncode == 0, named.stderr
    assert json.loads(named.stdout) == {"precheck": "ok"}
    # Precheck changes nothing: the merge is still in progress in the linked worktree.
    assert _merge_head(b.repos, b.linked).exists()


def _usage_cases(b: Bound, tmp_path: Path):
    not_a_dir = tmp_path / "a-file"
    not_a_dir.write_text("x\n", encoding="utf-8")
    missing = str(tmp_path / "does-not-exist")
    # (label, runner taking the --worktree arguments, expected failure token)
    return [
        ("probe", lambda *w: _ops(b, *w), "PROBE_FAIL usage"),
        ("finish", lambda *w: _precheck(b, *w), "FINISH_FAIL usage"),
        (
            "evidence",
            lambda *w: _evidence(b, tmp_path / "ev-usage", *w),
            "EVIDENCE_FAIL usage",
        ),
    ], [("--worktree", ""), ("--worktree", missing), ("--worktree", str(not_a_dir))]


def test_bad_worktree_value_is_a_usage_failure(clean: Bound, tmp_path):
    runners, bad_options = _usage_cases(clean, tmp_path)
    for label, runner, token in runners:
        for option in bad_options:
            res = runner(*option)
            assert res.returncode == 2, (label, option, res.stderr)
            assert res.stdout.strip() == token, (label, option)
            assert "unknown argument" not in res.stderr, (label, option)
            assert "--worktree" in res.stderr, (label, option)
        # An option with no value at all.
        res = runner("--worktree")
        assert res.stdout.strip() == token, label
        assert "missing value for --worktree" in res.stderr, label
