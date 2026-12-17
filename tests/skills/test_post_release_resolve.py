"""Behaviour of scripts/resolve.py (issue 1386, findings M1, M4, M8, M9).

Every case runs the script against real git repositories: a local bare `origin`, a seed clone
that pushes to it and a `work` clone the script runs in (tests/skills/post_release_fixtures.py).
No network is used. The tests that came first in the history failed with "script not found".
"""

import importlib.util
import re
import subprocess
import sys

import pytest

from tests.skills.post_release_fixtures import (
    DEFAULT_BRANCH,
    SCRIPT,
    env,
    git,
    make_repos,
    run_resolve,
    snapshot,
)


def _tag(repos, version):
    sub, word, fields, code = run_resolve(repos.work, "tag", version)
    assert sub == "tag" and code == 0
    return word, fields


# --- the exact tag lookup (M4: the tag must be the published tag) ---------------------------------


def test_same_commit_annotated_origin_and_lightweight_local_is_ok(tmp_path):
    repos = make_repos(tmp_path)
    commit = repos.tag_seed("v1.4.1", annotated=True)
    repos.tag_work("v1.4.1", commit, annotated=False)
    word, fields = _tag(repos, "v1.4.1")
    assert word == "TAG_OK"
    assert fields["local_commit"] == fields["origin_commit"] == commit


def test_annotated_on_both_sides_compares_commits_not_tag_objects(tmp_path):
    # Two annotated tags of one commit are two different tag objects: only the commit is compared.
    repos = make_repos(tmp_path)
    commit = repos.tag_seed("v1.4.1", annotated=True)
    repos.tag_work("v1.4.1", commit, annotated=True)
    word, fields = _tag(repos, "v1.4.1")
    assert word == "TAG_OK"
    assert fields["local_commit"] == commit


@pytest.mark.parametrize("annotated", [True, False])
def test_same_name_at_different_commits_is_tag_differs(tmp_path, annotated):
    repos = make_repos(tmp_path)
    origin_commit = repos.tag_seed("v1.0", annotated=annotated)
    other = repos.commit(repos.work, "local-only.txt")
    repos.tag_work("v1.0", other, annotated=annotated)
    word, fields = _tag(repos, "v1.0")
    assert word == "TAG_DIFFERS"
    assert fields["local_commit"] == other
    assert fields["origin_commit"] == origin_commit
    assert other != origin_commit


@pytest.mark.parametrize("origin_annotated", [True, False])
def test_mixed_tag_kinds_at_different_commits_is_tag_differs(
    tmp_path, origin_annotated
):
    # An annotated tag on one side and a lightweight tag on the other: still two commits.
    repos = make_repos(tmp_path)
    origin_commit = repos.tag_seed("v1.0", annotated=origin_annotated)
    other = repos.commit(repos.work, "local-only.txt")
    repos.tag_work("v1.0", other, annotated=not origin_annotated)
    word, fields = _tag(repos, "v1.0")
    assert word == "TAG_DIFFERS"
    assert (fields["local_commit"], fields["origin_commit"]) == (other, origin_commit)


def test_local_tag_only_is_reported_as_local_only(tmp_path):
    repos = make_repos(tmp_path)
    repos.tag_work("v2.0.0", repos.commit(repos.work, "b.txt"))
    word, fields = _tag(repos, "v2.0.0")
    assert word == "TAG_LOCAL_ONLY"
    assert fields["origin_commit"] == "-"


def test_origin_only_tag_is_reported_so_the_fetch_can_bring_it(tmp_path):
    repos = make_repos(tmp_path)
    commit = repos.tag_seed("v3.0.0")
    word, fields = _tag(repos, "v3.0.0")
    assert word == "TAG_ORIGIN_ONLY"
    assert fields["local_commit"] == "-"
    assert fields["origin_commit"] == commit


def test_missing_tag_is_reported_as_missing(tmp_path):
    repos = make_repos(tmp_path)
    word, fields = _tag(repos, "v9.9.9")
    assert word == "TAG_MISSING"
    assert "similar" not in fields


# --- partial and nested names never count (the `ls-remote` query matches by tail) -----------------


def test_only_a_longer_name_exists_is_missing_and_lists_it(tmp_path):
    repos = make_repos(tmp_path)
    repos.tag_seed("v1.4.10")
    repos.tag_work("v1.4.11", repos.commit(repos.work, "c.txt"))
    word, fields = _tag(repos, "v1.4.1")
    assert word == "TAG_MISSING"
    assert fields["similar"].split(",") == ["v1.4.10", "v1.4.11"]


def test_nested_tail_names_are_not_the_tag(tmp_path):
    # `git ls-remote origin refs/tags/v1.4.1` also prints refs whose NAME ENDS with that text.
    repos = make_repos(tmp_path)
    repos.tag_seed("team/v1.4.1")
    git(repos.seed, "push", "-q", "origin", "HEAD:refs/heads/refs/tags/v1.4.1")
    # The query really does print the branch whose name ends with the tag name ...
    raw = git(
        repos.work, "ls-remote", "origin", "refs/tags/v1.4.1", "refs/tags/v1.4.1^{}"
    )
    assert "refs/heads/refs/tags/v1.4.1" in raw
    # ... and the resolver does not take it for the tag.
    word, fields = _tag(repos, "v1.4.1")
    assert word == "TAG_MISSING"
    assert "origin_commit" in fields and fields["origin_commit"] == "-"


@pytest.mark.parametrize("bad", ["v1.*", "v1.[0-9]", "v1?", "v1..2", "", "v1 2"])
def test_a_name_git_refuses_is_a_bad_name(tmp_path, bad):
    repos = make_repos(tmp_path)
    sub, word, _fields, code = run_resolve(repos.work, "tag", bad)
    assert (sub, word, code) == ("tag", "TAG_BAD_NAME", 0)


# --- origin not answering ---------------------------------------------------------------------


def test_unreachable_origin_and_no_local_tag_is_unreachable(tmp_path):
    repos = make_repos(tmp_path)
    repos.break_origin()
    word, fields = _tag(repos, "v1.0.0")
    assert word == "TAG_UNREACHABLE"
    assert fields["origin_commit"] == "unreachable"


def test_unreachable_origin_with_a_local_tag_is_local_unverified(tmp_path):
    repos = make_repos(tmp_path)
    commit = repos.tag_seed("v1.0.0")
    repos.tag_work("v1.0.0", commit)
    repos.break_origin()
    word, fields = _tag(repos, "v1.0.0")
    assert word == "TAG_LOCAL_UNVERIFIED"
    assert fields["local_commit"] == commit


# --- the tag subcommand writes nothing ---------------------------------------------------------


@pytest.mark.parametrize(
    "scenario", ["ok", "differs", "local-only", "origin-only", "missing", "unreachable"]
)
def test_tag_subcommand_leaves_every_ref_and_tag_alone(tmp_path, scenario):
    repos = make_repos(tmp_path)
    if scenario == "ok":
        repos.tag_work("v1.0", repos.tag_seed("v1.0"))
    elif scenario == "differs":
        repos.tag_seed("v1.0")
        repos.tag_work("v1.0", repos.commit(repos.work, "d.txt"))
    elif scenario == "local-only":
        repos.tag_work("v1.0", repos.commit(repos.work, "d.txt"))
    elif scenario == "origin-only":
        repos.tag_seed("v1.0")
    elif scenario == "unreachable":
        repos.break_origin()
    before = snapshot(repos.work)
    status_before = git(repos.work, "status", "--porcelain")
    _tag(repos, "v1.0")
    assert snapshot(repos.work) == before
    assert git(repos.work, "status", "--porcelain") == status_before


# --- lineage: default branch, fetch and ancestry (M4, M1) ---------------------------------------


def _lineage(repos, version, *extra):
    sub, word, fields, code = run_resolve(repos.work, "lineage", version, *extra)
    assert sub == "lineage" and code == 0
    return word, fields


def _side_branch_tag(repos, name="v1.0", branch="rel/x"):
    """A tag on a commit that only the side branch holds, pushed to origin."""
    git(repos.seed, "checkout", "-q", "-b", branch)
    repos.commit(repos.seed, "side.txt")
    git(repos.seed, "push", "-q", "origin", f"HEAD:refs/heads/{branch}")
    commit = repos.tag_seed(name)
    git(repos.seed, "checkout", "-q", DEFAULT_BRANCH)
    return commit


def test_default_branch_left_out_of_the_fetch_settings_still_passes(tmp_path):
    repos = make_repos(tmp_path)
    # A single-branch style clone: the default branch is not in remote.origin.fetch and its
    # tracking ref is gone.
    git(
        repos.work,
        "config",
        "remote.origin.fetch",
        "+refs/heads/other:refs/remotes/origin/other",
    )
    git(repos.work, "update-ref", "-d", f"refs/remotes/origin/{DEFAULT_BRANCH}")
    commit = repos.tag_seed("v1.0")
    word, fields = _lineage(repos, "v1.0")
    assert word == "PASSED"
    assert fields["default_branch"] == DEFAULT_BRANCH  # read live, never guessed
    assert fields["source"] == "live" and fields["fetch"] == "ok"
    assert fields["tag_commit"] == commit
    # The origin-only tag was brought in, and the tracking ref now exists.
    assert git(repos.work, "rev-parse", "refs/tags/v1.0^{commit}") == commit
    git(repos.work, "rev-parse", "--verify", f"refs/remotes/origin/{DEFAULT_BRANCH}")


def test_a_failed_fetch_is_shown_and_is_never_a_pass(tmp_path):
    repos = make_repos(tmp_path)
    repos.tag_work("v1.0", repos.tag_seed("v1.0"))
    repos.break_origin()
    word, fields = _lineage(repos, "v1.0")
    assert word == "UNVERIFIED"
    assert fields["fetch"] == "failed"
    assert fields["reason"] == "fetch-failed"
    assert (
        fields["fetch_error"] != "-"
    )  # the cause is shown, not folded into "unverified"


def test_a_tag_off_the_default_branch_fails_and_names_the_branches_that_hold_it(
    tmp_path,
):
    repos = make_repos(tmp_path)
    commit = _side_branch_tag(repos)
    word, fields = _lineage(repos, "v1.0")
    assert word == "FAILED"
    assert fields["tag_commit"] == commit
    assert fields["contains"].split(",") == ["origin/rel/x"]
    assert fields["refresh"] == "ok" and fields["truncated"] == "no"


def test_lineage_compares_with_the_remote_branch_when_the_local_branch_is_stale(
    tmp_path,
):
    repos = make_repos(tmp_path)
    repos.commit(repos.seed, "new.txt")
    repos.push_seed()
    commit = repos.tag_seed("v1.5.0")
    # The work clone is never synced: its local branch stays behind and the tag is not local yet.
    local_tip = git(repos.work, "rev-parse", DEFAULT_BRANCH)
    assert git(repos.work, "tag", "--list", "v1.5.0") == ""
    word, fields = _lineage(repos, "v1.5.0")
    assert word == "PASSED"
    assert fields["default_branch"] == DEFAULT_BRANCH
    assert fields["tag_commit"] == commit
    # The setup was really stale: the resolver never moved the local branch, and that branch
    # does not hold the tag commit, so only the remote branch can give the pass.
    assert git(repos.work, "rev-parse", DEFAULT_BRANCH) == local_tip
    stale = subprocess.run(
        ["git", "merge-base", "--is-ancestor", commit, DEFAULT_BRANCH],
        cwd=repos.work,
        env=env(),
    )
    assert stale.returncode == 1


def test_a_tag_no_remote_branch_holds_says_so(tmp_path):
    repos = make_repos(tmp_path)
    git(repos.seed, "checkout", "-q", "--detach")
    repos.commit(repos.seed, "loose.txt")
    repos.tag_seed("v1.0")
    word, fields = _lineage(repos, "v1.0")
    assert word == "FAILED"
    assert fields["contains"] == "none"


def test_a_dangling_origin_head_falls_back_and_is_never_a_pass(tmp_path):
    repos = make_repos(tmp_path)
    repos.tag_work("v1.0", repos.tag_seed("v1.0"))
    git(repos.origin, "symbolic-ref", "HEAD", "refs/heads/gone")
    word, fields = _lineage(repos, "v1.0")
    assert word == "UNVERIFIED"
    assert fields["source"] == "fallback"
    assert fields["reason"] == "fallback-default-branch"
    assert fields["default_branch"] == DEFAULT_BRANCH


def test_a_diverged_local_tag_stops_before_any_fetch(tmp_path):
    repos = make_repos(tmp_path)
    repos.tag_seed("v1.0")
    repos.tag_work("v1.0", repos.commit(repos.work, "local.txt"))
    repos.commit(repos.seed, "newer.txt")
    repos.push_seed()  # origin has moved; a fetch would change the tracking ref
    before = snapshot(repos.work)
    word, fields = _lineage(repos, "v1.0")
    assert word == "TAG_DIFFERS"  # the tag word, not a fetch error
    assert fields["local_commit"] != fields["origin_commit"]
    assert snapshot(repos.work) == before


def test_the_pruning_refresh_never_deletes_a_local_tag_the_remote_lacks(tmp_path):
    repos = make_repos(tmp_path)
    git(repos.seed, "push", "-q", "origin", "HEAD:refs/heads/old")
    git(repos.work, "fetch", "-q", "origin")
    git(repos.work, "rev-parse", "--verify", "refs/remotes/origin/old")
    git(repos.seed, "push", "-q", "origin", ":refs/heads/old")
    repos.tag_work("v0.9", git(repos.work, "rev-parse", "HEAD"))
    _side_branch_tag(repos)
    word, fields = _lineage(repos, "v1.0")
    assert word == "FAILED" and fields["refresh"] == "ok"
    assert "v0.9" in git(repos.work, "tag", "--list").split()  # local tag kept
    # The refresh did prune the tracking ref of the branch deleted on origin.
    assert (
        git(
            repos.work,
            "rev-parse",
            "--verify",
            "--quiet",
            "refs/remotes/origin/old",
            check=False,
        )
        == ""
    )


def test_refresh_flag_lists_the_branches_even_when_the_check_passes(tmp_path):
    repos = make_repos(tmp_path)
    repos.tag_seed("v1.0")
    word, fields = _lineage(repos, "v1.0", "--refresh")
    assert word == "PASSED"
    assert f"origin/{DEFAULT_BRANCH}" in fields["contains"].split(",")


@pytest.mark.parametrize("word_in", ["TAG_MISSING", "TAG_LOCAL_ONLY", "TAG_BAD_NAME"])
def test_lineage_passes_the_stop_words_of_the_tag_check_through(tmp_path, word_in):
    repos = make_repos(tmp_path)
    version = {
        "TAG_MISSING": "v7.7.7",
        "TAG_LOCAL_ONLY": "v8.8.8",
        "TAG_BAD_NAME": "v*",
    }[word_in]
    if word_in == "TAG_LOCAL_ONLY":
        repos.tag_work(version, repos.commit(repos.work, "z.txt"))
    word, _fields = _lineage(repos, version)
    assert word == word_in


def test_a_tag_that_is_not_local_after_the_fetch_stops_the_run(
    tmp_path, monkeypatch, capsys
):
    # The fetch of the one missing tag fails; the run must not go on with no tag to anchor to.
    # The tagged commit is on no branch, so the fetch of the default branch cannot bring the
    # tag in by git's tag auto-following.
    repos = make_repos(tmp_path)
    git(repos.seed, "checkout", "-q", "--detach")
    repos.commit(repos.seed, "loose.txt")
    repos.tag_seed("v3.0.0")
    # No bytecode into the skill folder: a .pyc there is a binary file in the tree that the
    # text sweeps of the skill tests read.
    monkeypatch.setattr(sys, "dont_write_bytecode", True)
    spec = importlib.util.spec_from_file_location("resolve_under_test", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    real = module.git

    def fake(*args, cwd=None):
        if (
            args
            and args[0] == "fetch"
            and any(a.startswith("refs/tags/") for a in args)
        ):
            return 1, "", "fatal: boom"
        return real(*args, cwd=cwd)

    monkeypatch.setattr(module, "git", fake)
    monkeypatch.chdir(repos.work)
    module.entry(["resolve.py", "lineage", "v3.0.0"])
    line = capsys.readouterr().out.strip()
    # The result words stay PASSED, FAILED and UNVERIFIED; the reason is what the run stops on.
    assert line.startswith("RESOLVE lineage UNVERIFIED ")
    assert "reason=tag-not-local" in line.split()
    assert "fetch_error=fatal:_boom" in line.split()


# --- shape of the script itself ----------------------------------------------------------------


def test_script_builds_no_shell_string_and_names_no_branch():
    text = SCRIPT.read_text(encoding="utf-8")
    assert "shell=True" not in text
    assert "os.system" not in text
    assert re.search(r"\b(main|master|integration)\b", text) is None
