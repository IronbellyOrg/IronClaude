"""The GitHub issue reader: one plain read, three tries, and nothing else."""

import json
from types import SimpleNamespace

import pytest

from .loader import load_lib

gh = load_lib("gh_read")


def runner(answers):
    calls = []

    def run(argv, **kwargs):
        calls.append(list(argv))
        return answers[min(len(calls) - 1, len(answers) - 1)]

    run.calls = calls
    return run


def ok(**fields):
    body = {
        "state": "open",
        "repository_url": "https://api.github.com/repos/o/r",
        "number": 7,
        **fields,
    }
    return SimpleNamespace(returncode=0, stdout=json.dumps(body))


def test_an_issue_is_read_with_one_fixed_command():
    run = runner([ok(state_reason=None, assignees=[{"login": "someone"}])])
    found = gh.issue("o/r", 7, run, sleep=lambda s: None)
    assert (
        found["state"] == "open"
        and found["repository"] == "o/r"
        and found["assignees"] == ["someone"]
    )
    assert run.calls == [["gh", "api", "repos/o/r/issues/7"]]


def test_a_read_is_tried_three_times_with_a_wait_between_and_then_gives_up():
    run, waits = runner([SimpleNamespace(returncode=1, stdout="")]), []
    assert gh.issue("o/r", 7, run, sleep=waits.append) is None
    assert len(run.calls) == 3 and waits == [1, 2]


@pytest.mark.parametrize(
    "argv",
    [
        ["gh", "api", "-X", "PATCH", "repos/o/r/issues/7"],
        ["gh", "api", "repos/{owner}/{repo}/issues/7"],
        ["gh", "issue", "close", "7"],
        ["gh", "api", "repos/o/r/issues/7/comments"],
    ],
)
def test_a_call_that_is_not_one_plain_issue_read_is_refused_before_it_runs(argv):
    run = runner([ok()])
    with pytest.raises(gh.GhRefused):
        gh.read(argv, run)
    assert run.calls == []
