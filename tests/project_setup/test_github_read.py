import pytest

from superclaude.cli.engine.allowlist import ArgvRejected
from superclaude.cli.issue_watch.dispatch import LOOP_CAP_S
from superclaude.cli.issue_watch.runner import CommandResult
from superclaude.cli.project_setup import github

from .conftest import REPO, World


class Scripted:
    def __init__(self, code=0, stdout="", stderr="", timed_out=False):
        self.calls = []
        self.result = (code, stdout, stderr, timed_out)

    def run(self, argv, timeout, *, cwd=None):
        self.calls.append((argv, timeout))
        code, out, err, late = self.result
        return CommandResult(
            tuple(argv), None if late else code, out, err, late, None, 0.0
        )


@pytest.mark.parametrize(
    "argv",
    [
        ["gh", "label", "create", "x", "--repo", REPO],
        ["gh", "api", "--method", "POST", "orgs/IronbellyOrg/issue-types"],
        ["gh", "api", "graphql", "--input", "/tmp/x.json"],
        ["gh", "label", "delete", "bug", "--repo", REPO],
    ],
)
def test_a_changing_command_starts_no_process(argv):
    runner = Scripted()
    with pytest.raises(ArgvRejected):
        github.read(runner, argv)
    assert runner.calls == []


@pytest.mark.parametrize(
    "runner",
    [
        Scripted(code=1, stderr="boom"),
        Scripted(timed_out=True),
        Scripted(stdout="not json"),
        Scripted(stdout="[" + ",".join(['{"name": "a"}'] * 500) + "]"),
    ],
)
def test_a_failed_or_full_reply_is_unreadable_not_empty(runner):
    with pytest.raises(github.Unreadable):
        github.label_names(runner, REPO)


def test_reads_are_retried_and_the_dry_run_is_not():
    runner = Scripted(code=1, stderr="boom")
    github.read(runner, ["gh", "auth", "status"])
    assert [t for _, t in runner.calls] == [30.0, 30.0]
    runner.calls.clear()
    github.read(runner, ["superclaude", "issue-watch", "run-all", "--dry-run"])
    assert len(runner.calls) == 1 and runner.calls[0][1] >= LOOP_CAP_S


def test_every_github_call_names_the_repository_or_owner(inspect_world):
    world = World()
    inspect_world(world)
    for argv in world.calls:
        if argv[0] == "gh" and argv[1] != "auth":
            assert "IronbellyOrg" in " ".join(argv), argv
