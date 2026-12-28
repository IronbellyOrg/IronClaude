"""Rule 9: a worktree is kept until its side-by-side results are on the development branch
(issue 917). Real git, on throwaway repositories only."""

from __future__ import annotations

import pytest

from .conftest import git_in

FILE = ".dev/decide/shadow/dev/917-issue-917.jsonl"


@pytest.fixture
def topic(local_origin_repo):
    path = local_origin_repo.add_worktree("issue-917")
    (path / FILE).parent.mkdir(parents=True)
    (path / FILE).write_text('{"v": 1}\n', encoding="utf-8")
    return path


def commit_and_push(path) -> None:
    git_in(path, "add", "-f", FILE)
    git_in(path, "commit", "-q", "-m", "results")
    git_in(path, "push", "-q", "origin", "HEAD:refs/heads/results")
    git_in(path, "fetch", "-q", "origin")


def state(wc, runner_cls, path) -> str:
    return wc.read_shadow_state(runner_cls(), str(path))


def test_results_on_no_remote_branch_keep_the_worktree(wc, runner_cls, topic):
    assert state(wc, runner_cls, topic) == wc.SHADOW_UNPUSHED
    git_in(topic, "add", "-f", FILE)
    git_in(topic, "commit", "-q", "-m", "results")  # committed, never pushed
    assert state(wc, runner_cls, topic) == wc.SHADOW_UNPUSHED


def test_results_on_a_remote_branch_do_not(wc, runner_cls, topic):
    commit_and_push(topic)
    assert state(wc, runner_cls, topic) == ""
    with (topic / FILE).open("a", encoding="utf-8") as handle:
        handle.write('{"v": 1, "more": 2}\n')  # a line added since the push
    assert state(wc, runner_cls, topic) == wc.SHADOW_UNPUSHED


def set_development(path, text="[roles]\n\tdevelopment = main\n") -> None:
    (path / ".github").mkdir()
    (path / ".github/branch-roles.conf").write_text(text, encoding="utf-8")


def test_with_a_development_branch_only_that_branch_counts(wc, runner_cls, topic):
    set_development(topic)
    commit_and_push(topic)  # on a branch of its own, not merged
    assert state(wc, runner_cls, topic) == wc.SHADOW_UNPUSHED
    git_in(topic, "push", "-q", "origin", "HEAD:refs/heads/main")
    git_in(topic, "fetch", "-q", "origin")
    assert state(wc, runner_cls, topic) == ""


def test_the_same_content_under_another_name_does_not_count(wc, runner_cls, topic):
    commit_and_push(topic)
    other = topic / ".dev/decide/shadow/dev/917-second.jsonl"
    other.write_text((topic / FILE).read_text(encoding="utf-8"), encoding="utf-8")
    assert state(wc, runner_cls, topic) == wc.SHADOW_UNPUSHED
    git_in(topic, "add", "-f", str(other))
    git_in(topic, "commit", "-q", "-m", "second")
    git_in(topic, "push", "-q", "origin", "HEAD:refs/heads/results")
    git_in(topic, "fetch", "-q", "origin")
    assert state(wc, runner_cls, topic) == ""  # two names, one content, both there


def test_an_earlier_content_and_one_made_by_a_merge_both_count(wc, runner_cls, topic):
    commit_and_push(topic)
    first = (topic / FILE).read_text(encoding="utf-8")
    git_in(topic, "checkout", "-q", "-b", "side")
    (topic / FILE).write_text(first + "side\n", encoding="utf-8")
    git_in(topic, "commit", "-q", "-a", "-m", "side")
    git_in(topic, "checkout", "-q", "-")
    (topic / FILE).write_text(first + "main\n", encoding="utf-8")
    git_in(topic, "commit", "-q", "-a", "-m", "main")
    git_in(topic, "merge", "-q", "-s", "ours", "--no-commit", "side")
    (topic / FILE).write_text(first + "main\nside\n", encoding="utf-8")
    git_in(topic, "commit", "-q", "-a", "-m", "resolved")
    git_in(topic, "push", "-q", "origin", "HEAD:refs/heads/results")
    git_in(topic, "fetch", "-q", "origin")
    for text in (first, first + "main\nside\n"):
        (topic / FILE).write_text(text, encoding="utf-8")
        assert state(wc, runner_cls, topic) == "", text


def test_a_roles_file_that_cannot_be_read_keeps_the_worktree(wc, runner_cls, topic):
    set_development(topic, "not a section\n")
    commit_and_push(topic)
    assert state(wc, runner_cls, topic) == wc.SHADOW_UNREAD


def test_a_worktree_with_no_results_folder_is_not_kept(
    wc, runner_cls, local_origin_repo
):
    path = local_origin_repo.add_worktree("plain")
    assert state(wc, runner_cls, path) == ""


def test_a_state_git_cannot_read_keeps_the_worktree(wc, runner_cls, topic):
    def broken(argv, cwd):
        return wc.Result(128, "", "fatal: bad object") if "log" in argv else None

    runner = runner_cls(replies={"git": broken})
    assert wc.read_shadow_state(runner, str(topic)) == wc.SHADOW_UNREAD


def test_the_rule_is_the_ninth_and_an_unread_state_is_marked_unread(wc):
    wt = wc.GitWorktree(
        "/w/wts/topic", "/w/main", "a" * 40, "topic", False, False, False, False, False
    )
    inp = wc.RuleInputs(facts=wc.WorktreeFacts(worktree=wt), now=0.0)
    assert wc._rule9(inp) is None
    for reason in (wc.SHADOW_UNPUSHED, wc.SHADOW_UNREAD):
        kept = wc.RuleInputs(facts=inp.facts, now=0.0, shadow=reason)
        assert wc._rule9(kept) == reason
    assert wc.SHADOW_UNREAD.startswith(wc.UNREAD_PREFIXES)


@pytest.mark.parametrize(
    "argv",
    [
        ["git", "hash-object", "-w", "--", FILE],
        ["git", "hash-object", "--", "README.md"],
        ["git", "hash-object", "--", ".dev/decide/shadow/../../../x"],
        ["git", "rev-list", "--objects", "--remotes", "--", ".dev/decide/shadow"],
        ["git", "log", "--raw", "--remotes", "--", ".dev/decide/shadow"],
    ],
)
def test_only_the_two_exact_reads_are_allowed(wc, never_run_runner, argv):
    with pytest.raises(wc.RefusedCommand):
        never_run_runner.check_allowed(argv, cwd="/w/wts/topic")


def test_a_quoted_development_branch_is_read_as_git_reads_it(wc, runner_cls, topic):
    set_development(topic, '[roles]\n\tdevelopment = "main"  # where work lands\n')
    commit_and_push(topic)
    git_in(topic, "push", "-q", "origin", "HEAD:refs/heads/main")
    git_in(topic, "fetch", "-q", "origin")
    assert state(wc, runner_cls, topic) == ""


def test_a_results_folder_that_is_a_link_keeps_the_worktree(
    wc, runner_cls, local_origin_repo, tmp_path
):
    path = local_origin_repo.add_worktree("linked")
    (tmp_path / "elsewhere").mkdir()
    (path / ".dev/decide").mkdir(parents=True)
    (path / ".dev/decide/shadow").symlink_to(tmp_path / "elsewhere")
    assert state(wc, runner_cls, path) == wc.SHADOW_UNREAD


# -- .dev as a submodule (issue 1442) ------------------------------------------------------

IN_DEV = "decide/shadow/917.jsonl"


def dev_shadow(wc, runner_cls, path) -> str:
    runner = runner_cls()
    git_dir = git_in(path, "rev-parse", "--absolute-git-dir").strip()
    dev = wc.read_dev_state(runner, str(path), git_dir)
    return wc.read_shadow_state(runner, str(path), dev)


def test_results_inside_a_dev_submodule_count_on_its_default_branch(
    wc, runner_cls, dev_repo
):
    path = dev_repo.add_worktree("topic")
    inner = path / ".dev"
    (inner / "decide/shadow").mkdir(parents=True)
    (inner / IN_DEV).write_text('{"v": 1}\n', encoding="utf-8")
    assert dev_shadow(wc, runner_cls, path) == f".dev: {wc.SHADOW_UNPUSHED}"
    git_in(inner, "add", IN_DEV)
    git_in(inner, "commit", "-q", "-m", "results")
    git_in(inner, "push", "-q", "origin", "HEAD:refs/heads/side")
    assert dev_shadow(wc, runner_cls, path) == f".dev: {wc.SHADOW_UNPUSHED}"
    git_in(inner, "push", "-q", "origin", "HEAD:refs/heads/main")
    assert dev_shadow(wc, runner_cls, path) == ""


def test_plain_results_in_an_unfetched_dev_keep_the_worktree(wc, runner_cls, dev_repo):
    path = dev_repo.add_unfetched("topic")
    (path / ".dev/decide/shadow").mkdir(parents=True)
    (path / ".dev" / IN_DEV).write_text('{"v": 1}\n', encoding="utf-8")
    assert dev_shadow(wc, runner_cls, path) == f".dev: {wc.SHADOW_UNPUSHED}"
