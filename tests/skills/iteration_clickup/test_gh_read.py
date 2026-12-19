"""The read-only GitHub reader ``lib/gh_read.py`` (design section 14).

No test starts the real program: every case passes a fake runner (and a fake sleep) that records
its calls, so nothing here can reach GitHub. The parity cases load the planning skill's reader by
file path under a unique module name and run it on the same recorded answers.
"""

import ast
import importlib.util
import inspect
import json
import re
import subprocess
import sys

import pytest

from .loader import REPO, SKILL, load_lib

gh_read = load_lib("gh_read")

PLAN_GH = REPO / "src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py"
TEXT = (SKILL / "scripts/lib/gh_read.py").read_text(encoding="utf-8")
SENTINEL = "stderr-sentinel-text"
GOOD_PATH = "repos/acme-test/app/issues/7"
GOOD_ARGV = ["gh", "api", GOOD_PATH]


def issue_json(
    state="open", reason=None, repo="acme-test/app", logins=("person-a",), number=7
):
    return json.dumps(
        {
            "state": state,
            "state_reason": reason,
            "number": number,
            "html_url": f"https://github.com/{repo}/issues/{number}",
            "repository_url": f"https://api.github.com/repos/{repo}",
            "assignees": [{"login": name, "id": 3} for name in logins],
            "title": "made-up title",
        }
    )


class FakeRunner:
    """Stands in for ``subprocess.run``: one recorded answer per call, every call recorded."""

    def __init__(self, *answers):
        self.answers = list(answers)
        self.calls = []

    def __call__(self, argv, **kwargs):
        self.calls.append((argv, kwargs))
        assert self.answers, (
            "the runner was called more often than answers were recorded"
        )
        answer = self.answers.pop(0)
        if isinstance(answer, BaseException):
            raise answer
        code, out, err = answer
        return subprocess.CompletedProcess(argv, code, stdout=out, stderr=err)


class Clock:
    def __init__(self):
        self.waits = []

    def __call__(self, seconds):
        self.waits.append(seconds)


OK = (0, issue_json(), "")
FAIL = (1, "", f"fatal: {SENTINEL}")
BAD_JSON = (0, "{not json", SENTINEL)


# ---------------------------------------------------------------- the one allowed call
def test_a_read_runs_exactly_three_words_with_the_fixed_options():
    runner, clock = FakeRunner(OK), Clock()
    result = gh_read.issue("acme-test/app", 7, runner, clock)
    assert result == {
        "state": "open",
        "state_reason": None,
        "repository": "acme-test/app",
        "number": 7,
        "url": "https://github.com/acme-test/app/issues/7",
        "assignees": ["person-a"],
    }
    [(argv, kwargs)] = runner.calls
    assert argv == GOOD_ARGV and len(argv) == 3
    assert kwargs["shell"] is False
    assert kwargs["timeout"] == 30
    assert kwargs["capture_output"] is True
    assert clock.waits == []


def test_the_default_runner_and_sleep_are_the_real_ones_but_every_test_injects_fakes():
    params = inspect.signature(gh_read.issue).parameters
    assert params["runner"].default is subprocess.run
    assert params["sleep"].default.__name__ == "sleep"


def test_the_path_pattern_is_the_one_of_the_design():
    assert gh_read.PATH.pattern == (
        "^repos/[A-Za-z0-9._-]+/[A-Za-z0-9._-]+/issues/[0-9]+$"
    )
    assert gh_read.check_argv(GOOD_ARGV) is None


# ---------------------------------------------------------------- refusals, before the runner is called
REFUSED = {
    "-X": ["gh", "api", "-X", "POST", GOOD_PATH],
    "--method": ["gh", "api", "--method", "POST", GOOD_PATH],
    "--input": ["gh", "api", "--input", "body.json", GOOD_PATH],
    "-f": ["gh", "api", "-f", "a=b", GOOD_PATH],
    "-F": ["gh", "api", "-F", "a=1", GOOD_PATH],
    "--field": ["gh", "api", "--field", "a=b", GOOD_PATH],
    "--raw-field": ["gh", "api", "--raw-field", "a=b", GOOD_PATH],
    "-X as the third word": ["gh", "api", "-X"],
    "a flag in place of the path": ["gh", "api", "--method=POST"],
    "placeholder": ["gh", "api", "repos/{owner}/{repo}/issues/7"],
    "colon placeholder": ["gh", "api", "repos/:owner/:repo/issues/7"],
    "another host (url)": ["gh", "api", "https://example.test/" + GOOD_PATH],
    "another host (option)": ["gh", "api", "--hostname", "example.test", GOOD_PATH],
    "issue subcommand": ["gh", "issue", "view", "7"],
    "issue subcommand, three words": ["gh", "issue", "view"],
    "pull request subcommand": ["gh", "pr", "merge", "7"],
    "pull request subcommand, three words": ["gh", "pr", "list"],
    "repo set-default": ["gh", "repo", "set-default", "acme-test/app"],
    "repo set-default, three words": ["gh", "repo", "set-default"],
    "no path": ["gh", "api"],
    "extra word after the path": ["gh", "api", GOOD_PATH, "extra"],
    "a pulls path": ["gh", "api", "repos/acme-test/app/pulls/7"],
    "a path with a query": ["gh", "api", GOOD_PATH + "?per_page=1"],
    "a path with a newline": ["gh", "api", GOOD_PATH + "\n"],
    "a path with a leading slash": ["gh", "api", "/" + GOOD_PATH],
    "a non-number issue": ["gh", "api", "repos/acme-test/app/issues/x"],
    "the graph query endpoint": ["gh", "api", "graphql"],
    "another program": ["git", "api", GOOD_PATH],
    "not a list": "gh api " + GOOD_PATH,
    "a non-text word": ["gh", "api", 7],
}


@pytest.mark.parametrize("argv", list(REFUSED.values()), ids=list(REFUSED))
def test_each_refused_shape_is_refused_before_the_runner_is_called(argv):
    runner, clock = FakeRunner(OK), Clock()
    with pytest.raises(gh_read.GhRefused):
        gh_read.check_argv(argv)
    with pytest.raises(gh_read.GhRefused):
        gh_read.read(argv, runner, clock)
    assert runner.calls == [] and clock.waits == []


def test_the_passing_case_sits_beside_every_negative():
    runner = FakeRunner(OK)
    assert gh_read.read(GOOD_ARGV, runner, Clock()) is not None
    assert [c[0] for c in runner.calls] == [GOOD_ARGV]


@pytest.mark.parametrize(
    "repo, number",
    [
        ("acme-test", 7),
        ("acme-test/app/extra", 7),
        ("{owner}/{repo}", 7),
        ("acme-test/app\n", 7),
        ("acme test/app", 7),
        ("", 7),
        (None, 7),
        ("acme-test/app", 0),
        ("acme-test/app", -1),
        ("acme-test/app", "7"),
        ("acme-test/app", 7.0),
        ("acme-test/app", True),
        ("acme-test/app", None),
    ],
)
def test_a_repo_or_number_that_cannot_form_the_path_is_refused_first(repo, number):
    runner = FakeRunner(OK)
    with pytest.raises(gh_read.GhRefused):
        gh_read.issue(repo, number, runner, Clock())
    assert runner.calls == []


def test_a_refusal_names_a_fixed_reason_and_never_the_value():
    with pytest.raises(gh_read.GhRefused) as caught:
        gh_read.check_argv(["gh", "api", "repos/secret-value/{x}/issues/1"])
    assert caught.value.reason == "argv-path"
    assert "secret-value" not in str(caught.value)


# ---------------------------------------------------------------- three tries
def test_three_failed_tries_return_none_after_sleeps_of_one_and_two():
    runner, clock = FakeRunner(FAIL, FAIL, FAIL), Clock()
    assert gh_read.issue("acme-test/app", 7, runner, clock) is None
    assert len(runner.calls) == 3
    assert clock.waits == [1, 2]


def test_bad_json_and_a_non_zero_exit_both_count_as_failed_tries():
    runner, clock = FakeRunner(FAIL, BAD_JSON, FAIL), Clock()
    assert gh_read.issue("acme-test/app", 7, runner, clock) is None
    assert len(runner.calls) == 3 and clock.waits == [1, 2]


@pytest.mark.parametrize(
    "answer",
    [
        (0, "[]", ""),
        (0, "{}", ""),
        (0, json.dumps({"state": 3}), ""),
        (0, json.dumps({"state": "open", "assignees": "person-a"}), ""),
        (0, json.dumps({"state": "open", "assignees": [{"id": 3}]}), ""),
        (0, json.dumps({"state": "open", "state_reason": 5}), ""),
        (0, "", ""),
    ],
    ids=[
        "a list",
        "no state",
        "state not text",
        "assignees not a list",
        "assignee without a login",
        "state_reason not text",
        "empty output",
    ],
)
def test_an_answer_that_is_not_an_issue_is_a_failed_try(answer):
    runner, clock = FakeRunner(answer, answer, answer), Clock()
    assert gh_read.issue("acme-test/app", 7, runner, clock) is None
    assert len(runner.calls) == 3 and clock.waits == [1, 2]


@pytest.mark.parametrize(
    "answers, waits",
    [
        ([OK], []),
        ([FAIL, OK], [1]),
        ([FAIL, BAD_JSON, OK], [1, 2]),
    ],
)
def test_the_first_good_answer_ends_the_tries(answers, waits):
    runner, clock = FakeRunner(*answers), Clock()
    assert gh_read.issue("acme-test/app", 7, runner, clock)["state"] == "open"
    assert len(runner.calls) == len(answers) and clock.waits == waits


@pytest.mark.parametrize(
    "failure",
    [
        subprocess.TimeoutExpired(["gh"], 30, stderr=SENTINEL.encode()),
        FileNotFoundError(SENTINEL),
        PermissionError(SENTINEL),
        subprocess.CalledProcessError(1, ["gh"], stderr=SENTINEL),
    ],
    ids=["timeout", "program missing", "not allowed", "called process error"],
)
def test_a_runner_that_raises_is_a_failed_try(failure):
    runner, clock = FakeRunner(failure, failure, OK), Clock()
    assert gh_read.issue("acme-test/app", 7, runner, clock)["state"] == "open"
    assert len(runner.calls) == 3 and clock.waits == [1, 2]


def test_no_stderr_text_reaches_any_output(capsys):
    runner = FakeRunner(FAIL, BAD_JSON, (2, "", SENTINEL))
    result = gh_read.issue("acme-test/app", 7, runner, Clock())
    seen = capsys.readouterr()
    assert result is None
    assert SENTINEL not in seen.out + seen.err + repr(result)


def test_a_good_answer_ignores_stderr_and_returns_no_stderr_text(capsys):
    runner = FakeRunner((0, issue_json(), f"warning: {SENTINEL}"))
    result = gh_read.issue("acme-test/app", 7, runner, Clock())
    seen = capsys.readouterr()
    assert SENTINEL not in seen.out + seen.err + repr(result)


# ---------------------------------------------------------------- the four fields
def test_only_the_named_fields_come_back_and_a_closed_duplicate_is_read():
    runner = FakeRunner(
        (0, issue_json("closed", "duplicate", logins=("person-a", "person-b")), "")
    )
    result = gh_read.issue("acme-test/app", 7, runner, Clock())
    assert set(result) == {
        "state",
        "state_reason",
        "repository",
        "number",
        "url",
        "assignees",
    }
    assert result["state"] == "closed" and result["state_reason"] == "duplicate"
    assert result["assignees"] == ["person-a", "person-b"]


def test_a_transferred_issue_is_returned_under_the_repository_it_now_lives_in():
    runner = FakeRunner((0, issue_json(repo="acme-test/other-place"), ""))
    result = gh_read.issue("acme-test/app", 7, runner, Clock())
    assert result["repository"] == "acme-test/other-place"


def test_a_transferred_issue_keeps_the_number_and_page_it_now_has():
    runner = FakeRunner((0, issue_json(repo="acme-test/other-place", number=99), ""))
    result = gh_read.issue("acme-test/app", 7, runner, Clock())
    assert result["number"] == 99
    assert result["url"] == "https://github.com/acme-test/other-place/issues/99"


@pytest.mark.parametrize(
    "url",
    [None, "", "http://api.github.com/repos/acme-test/app", "repos/acme-test/app"],
)
def test_a_missing_or_odd_repository_url_gives_no_repository(url):
    body = json.loads(issue_json())
    body["repository_url"] = url
    runner = FakeRunner((0, json.dumps(body), ""))
    assert gh_read.issue("acme-test/app", 7, runner, Clock())["repository"] is None


def test_no_assignees_gives_an_empty_list():
    body = json.loads(issue_json())
    body["assignees"] = None
    runner = FakeRunner((0, json.dumps(body), ""))
    assert gh_read.issue("acme-test/app", 7, runner, Clock())["assignees"] == []


# ---------------------------------------------------------------- the module text
def test_the_module_imports_only_the_standard_library_at_the_top():
    tree = ast.parse(TEXT)
    names = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names |= {a.name.split(".")[0] for a in node.names}
        elif isinstance(node, ast.ImportFrom):
            names.add((node.module or "").split(".")[0])
    assert names == {"json", "re", "subprocess", "time"}


def test_the_text_never_holds_the_words_the_write_verb_scan_reads():
    # the pattern of WRITE_VERB_RE in tests/skills/test_worker_contract.py, for the two gh forms
    assert not re.search(r"\bgh\s+(?:pr|api)(?![\w-])", TEXT)
    assert chr(0x2014) not in TEXT and chr(0x2013) not in TEXT


# ---------------------------------------------------------------- parity with the planning reader (DV-R4)
def load_planning_gh():
    """The planning skill's module under a unique name; never ``sys.modules["lib"]``."""
    name = "iterclick_parity_planning_gh"
    spec = importlib.util.spec_from_file_location(name, PLAN_GH)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = (
        module  # its dataclass needs the module to be findable while it loads
    )
    try:
        spec.loader.exec_module(module)
    finally:
        del sys.modules[name]
    return module


PLAN = load_planning_gh()
CFG = {
    "organization": "acme-test",
    "project_number": 1,
    "repositories": [{"key": "app", "repo": "acme-test/app"}],
}


class PlanTransport:
    """The planning reader's transport: the same recorded answers, its own ``Result`` type."""

    def __init__(self, *answers):
        self.answers = list(answers)
        self.calls = []

    def run(self, args):
        self.calls.append(list(args))
        code, out, err = self.answers.pop(0)
        return PLAN.Result(code, out, err)


def plan_reader(*answers):
    transport, clock = PlanTransport(*answers), Clock()
    return PLAN.Gh(CFG, transport=transport, sleep=clock), transport, clock


def test_the_planning_module_loaded_by_path_leaves_sys_modules_alone():
    assert "iterclick_parity_planning_gh" not in sys.modules
    assert PLAN.__name__ == "iterclick_parity_planning_gh"


PARITY_REFUSED = [
    ["-X", "POST", GOOD_PATH],
    ["--method", "POST", GOOD_PATH],
    ["--input", "body.json", GOOD_PATH],
    ["-f", "a=b", GOOD_PATH],
    ["-F", "a=1", GOOD_PATH],
    ["--field", "a=b", GOOD_PATH],
    ["--raw-field", "a=b", GOOD_PATH],
    ["repos/{owner}/{repo}/issues/7"],
    ["https://example.test/" + GOOD_PATH],
    ["--hostname", "example.test", GOOD_PATH],
]
PARITY_REFUSED_OTHER = [
    ["issue", "create", "--repo", "acme-test/app"],
    ["pr", "merge", "7", "--repo", "acme-test/app"],
    ["repo", "set-default", "acme-test/app"],
]


@pytest.mark.parametrize(
    "words",
    [["api", *w] for w in PARITY_REFUSED] + PARITY_REFUSED_OTHER,
    ids=lambda w: " ".join(w)[:48],
)
def test_both_readers_refuse_the_same_shapes_before_anything_runs(words):
    gh, transport, clock = plan_reader((0, issue_json(), ""))
    with pytest.raises(PLAN.GhError):
        gh.read(list(words))
    runner = FakeRunner(OK)
    with pytest.raises(gh_read.GhRefused):
        gh_read.read(["gh", *words], runner, Clock())
    assert transport.calls == [] and runner.calls == [] and clock.waits == []


def test_both_readers_pass_the_same_plain_read_and_send_the_same_words():
    gh, transport, _ = plan_reader((0, issue_json(), ""))
    runner = FakeRunner((0, issue_json(), ""))
    assert gh.issue("app", 7)["state"] == "open"
    assert gh_read.issue("acme-test/app", 7, runner, Clock())["state"] == "open"
    assert ["gh", *transport.calls[0]] == runner.calls[0][0] == GOOD_ARGV


@pytest.mark.parametrize(
    "answers",
    [
        [(0, issue_json(), "")],
        [(0, issue_json("closed", "duplicate", logins=("person-a", "person-b")), "")],
        [(0, issue_json(repo="acme-test/other-place"), "")],
        [(1, "", SENTINEL), (0, issue_json("closed", "completed"), "")],
        [(1, "", SENTINEL), (2, "", SENTINEL), (0, issue_json(), "")],
    ],
    ids=["open", "closed duplicate", "transferred", "second try", "third try"],
)
def test_both_readers_give_the_same_answer_and_the_same_waits(answers):
    gh, transport, plan_clock = plan_reader(*answers)
    runner, clock = FakeRunner(*answers), Clock()
    theirs = gh.issue("app", 7)
    ours = gh_read.issue("acme-test/app", 7, runner, clock)
    assert ours["state"] == theirs["state"]
    assert ours["state_reason"] == theirs["state_reason"]
    assert ours["assignees"] == [p["login"] for p in theirs["assignees"]]
    assert theirs["repository_url"].endswith("/" + ours["repository"])
    assert len(runner.calls) == len(transport.calls)
    assert clock.waits == plan_clock.waits


def test_both_readers_fail_the_same_way_after_three_failed_exits():
    answers = [(1, "", SENTINEL), (4, "", SENTINEL), (1, "", SENTINEL)]
    gh, transport, plan_clock = plan_reader(*answers)
    runner, clock = FakeRunner(*answers), Clock()
    with pytest.raises(PLAN.GhError) as theirs:
        gh.issue("app", 7)
    assert (
        theirs.value.exit_code == 3
    )  # the planning reader's "read failed", where this one gives None
    assert gh_read.issue("acme-test/app", 7, runner, clock) is None
    assert len(runner.calls) == len(transport.calls) == 3
    assert clock.waits == plan_clock.waits == [1, 2]
