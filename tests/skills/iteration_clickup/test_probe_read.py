"""The read half of the ``probe`` verb of ``scripts/iterclick.py`` (design sections 14, 18).

Every case runs on the fake ClickUp transport, a fake ``gh`` runner and made-up
fixtures: the probe is never run live here. Each refusal sits beside a passing case.
"""

import json
import subprocess
import sys

import pytest

from . import idrules
from .fake_clickup import (
    PASS,
    TIMEOUT,
    FakeClickUp,
    Response,
    Sequence,
    http,
    load_fixture,
)
from .loader import FIXTURES, SKILL, load_api, load_iterclick

api = load_api()
iterclick = load_iterclick()

CONFIG = FIXTURES / "config" / "team-example.json"
TOKEN = "sentinel-made-up-token"
PARENT = load_fixture("task-with-subtasks.json")
READ_ARGS = [
    "--parent-task",
    "parent0001",
    "--closed-subtask",
    "sub0001",
    "--archived-subtask",
    "sub0002",
    "--missing-task",
    "gone0001",
    "--hidden-task",
    "hidden0001",
]
FACT = "include_subtasks_lists_closed_and_archived_subtasks"


def task_route(parent):
    def answer(request):
        task_id = request["path"].rsplit("/", 1)[1]
        if task_id == "parent0001":
            return parent
        if task_id == "hidden0001":
            return Response({"err": "hidden"}, 403)
        return Response({"err": "gone"}, 404)

    return answer


def make_fake(parent=PARENT, **kwargs):
    return FakeClickUp(
        routes={
            ("GET", "/list/{list_id}"): "list.json",
            ("GET", "/task/{task_id}"): task_route(parent),
        },
        **kwargs,
    )


class FakeGh:
    """A ``subprocess.run`` stand-in that records each argv and its keyword arguments."""

    def __init__(self, answers=None, returncode=0):
        self.answers = answers or {}
        self.returncode = returncode
        self.calls = []

    def __call__(self, argv, **kwargs):
        self.calls.append((list(argv), kwargs))
        body = self.answers.get(argv[-1], {})
        return subprocess.CompletedProcess(
            argv, self.returncode, stdout=json.dumps(body), stderr=""
        )


@pytest.fixture
def token(monkeypatch):
    monkeypatch.setenv("CLICKUP_API_TOKEN", TOKEN)


def run(capsys, out, *extra, fake=None, gh=None, config=CONFIG):
    """Run ``iterclick.main``; return ``(exit code, stdout lines, stderr)``."""
    argv = ["probe", "--config", str(config), "--out", str(out), *extra]
    code = iterclick.main(argv, transport=fake or make_fake(), runner=gh or FakeGh())
    captured = capsys.readouterr()
    return code, captured.out.strip().splitlines(), captured.err


def facts_of(out):
    return json.loads((out / "probe-read-facts.json").read_text(encoding="utf-8"))


def everything_written(out):
    return {
        p.relative_to(out).as_posix(): p.read_text(encoding="utf-8")
        for p in sorted(out.rglob("*"))
        if p.is_file()
    }


# --- the happy path ------------------------------------------------------------------------


def test_the_happy_path_writes_scrubbed_fixtures_and_the_facts(token, capsys, tmp_path):
    out = tmp_path / "out"
    fake = make_fake()
    code, lines, err = run(capsys, out, *READ_ARGS, fake=fake)
    assert code == 0 and err == ""
    assert lines == ["ITERCLICK probe ok recorded=6 subtask_fact=true"]
    assert sorted(everything_written(out)) == [
        "probe-read-facts.json",
        "recorded/list.json",
        "recorded/parent-task.json",
        "recorded/task-hidden.json",
        "recorded/task-missing.json",
        "recorded/user.json",
    ]
    facts = facts_of(out)
    assert facts[FACT] is True
    assert facts["list"]["status_closed_is_a_status"] is True
    assert facts["department_read_back"] == {"present": True, "matches_option": True}
    assert facts["missing_task_answer"] == "not_found"
    assert facts["hidden_task_answer"] == "inaccessible"


def test_the_probe_makes_only_get_requests(token, capsys, tmp_path):
    fake = make_fake()
    run(capsys, tmp_path / "out", *READ_ARGS, fake=fake)
    assert fake.requests and {r["method"] for r in fake.requests} == {"GET"}
    assert fake.writes() == []
    assert all(r["has_auth"] for r in fake.requests)


def test_an_existing_empty_out_folder_is_accepted(token, capsys, tmp_path):
    out = tmp_path / "out"
    out.mkdir()
    assert run(capsys, out)[0] == 0


# --- the subtask fact ------------------------------------------------------------------------


def test_a_parent_that_lists_both_subtasks_gives_true_and_one_that_lacks_one_false(
    token, capsys, tmp_path
):
    assert facts_after(capsys, tmp_path / "a", READ_ARGS)[FACT] is True
    lacking = dict(
        PARENT, subtasks=[s for s in PARENT["subtasks"] if s["id"] != "sub0002"]
    )
    assert facts_after(capsys, tmp_path / "b", READ_ARGS, parent=lacking)[FACT] is False
    no_subtasks = {k: v for k, v in PARENT.items() if k != "subtasks"}
    assert (
        facts_after(capsys, tmp_path / "c", READ_ARGS, parent=no_subtasks)[FACT]
        is False
    )


def facts_after(capsys, out, extra, parent=PARENT):
    code, lines, _ = run(capsys, out, *extra, fake=make_fake(parent))
    assert code == 0 and lines[0].startswith("ITERCLICK probe ok")
    return facts_of(out)


@pytest.mark.parametrize(
    "extra",
    [
        [],  # no parent task named
        ["--parent-task", "parent0001"],  # a parent, but no subtask id named
        [
            "--parent-task",
            "parent0001",
            "--closed-subtask",
            "sub0001",
        ],  # only one of two
        ["--parent-task", "parent0001", "--archived-subtask", "sub0002"],
    ],
)
def test_fewer_than_both_subtask_ids_named_is_not_tested(
    token, capsys, tmp_path, extra
):
    assert facts_after(capsys, tmp_path / "out", extra)[FACT] == "not_tested"
    # the passing case beside it: both named and both listed is true
    assert facts_after(capsys, tmp_path / "ok", READ_ARGS)[FACT] is True


def test_the_same_id_as_the_closed_and_the_archived_subtask_is_refused(
    token, capsys, tmp_path
):
    fake = make_fake()
    args = ["--parent-task", "parent0001", "--closed-subtask", "sub0001"]
    code, lines, _ = run(
        capsys, tmp_path / "out", *args, "--archived-subtask", "sub0001", fake=fake
    )
    assert code == 2 and "code=E-CLK-CONFIG-INVALID" in lines[0]
    assert fake.requests == [] and not (tmp_path / "out").exists()


def test_what_the_owner_did_not_name_is_recorded_as_skipped(token, capsys, tmp_path):
    out = tmp_path / "out"
    run(capsys, out)
    facts = facts_of(out)
    assert set(facts["skipped"]) == {
        "parent_task",
        "missing_task",
        "hidden_task",
        "github_issues",
    }
    assert facts["missing_task_answer"] == "not_tested"
    assert facts["department_read_back"] == "not_tested"


def test_status_closed_that_the_list_lacks_is_recorded_false(token, capsys, tmp_path):
    config = tmp_path / "team.json"
    data = json.loads(CONFIG.read_text())
    data["status_closed"] = "Closed"
    config.write_text(json.dumps(data))
    out = tmp_path / "out"
    assert run(capsys, out, config=config)[0] == 0
    assert facts_of(out)["list"]["status_closed_is_a_status"] is False


# --- the team file, the token and the other stops --------------------------------------------


def stop_case(capsys, tmp_path, *extra, config=CONFIG, fake=None, gh=None):
    out = tmp_path / "out"
    fake = fake or make_fake()
    code, lines, err = run(capsys, out, *extra, config=config, fake=fake, gh=gh)
    assert len(lines) == 1 and lines[0].startswith("ITERCLICK probe stop ")
    assert not out.exists()  # nothing written
    return code, lines[0], fake


def test_a_missing_team_file_stops_before_any_request(token, capsys, tmp_path):
    code, line, fake = stop_case(capsys, tmp_path, config=tmp_path / "nope.json")
    assert (code, "code=E-CLK-CONFIG-MISSING" in line) == (2, True)
    assert fake.requests == []


@pytest.mark.parametrize(
    "text, key",
    [
        ("{not json", "key=$"),
        ("[]", "key=$"),
        ('{"workspace_id": "team0001"}', "key=list_id"),
        ('{"list_id": "list0001"}', "key=workspace_id"),
        ('{"workspace_id": 5, "list_id": "list0001"}', "key=workspace_id"),
        ('{"workspace_id": "a b", "list_id": "list0001"}', "key=workspace_id"),
        (
            '{"workspace_id": "team0001", "list_id": "list0001", "department": {"x": 1}}',
            "key=department.field_id",
        ),
        (
            '{"workspace_id": "team0001", "list_id": "list0001", "status_closed": ""}',
            "key=status_closed",
        ),
    ],
)
def test_an_invalid_team_file_stops_naming_the_key_before_any_request(
    token, capsys, tmp_path, text, key
):
    config = tmp_path / "team.json"
    config.write_text(text)
    code, line, fake = stop_case(capsys, tmp_path, config=config)
    assert code == 2 and "code=E-CLK-CONFIG-INVALID" in line and key in line
    assert fake.requests == []
    assert (
        run(capsys, tmp_path / "ok")[0] == 0
    )  # the passing case: the fixture file works


def test_a_token_shaped_value_in_the_team_file_is_refused_and_never_echoed(
    token, capsys, tmp_path
):
    secret = "pk_000000_NOTAREALTOKENVALUE"
    config = tmp_path / "team.json"
    data = json.loads(CONFIG.read_text())
    data["department"]["name"] = secret
    config.write_text(json.dumps(data))
    code, line, fake = stop_case(capsys, tmp_path, config=config)
    assert code == 2 and "code=E-CLK-CONFIG-INVALID" in line
    assert "key=$.department.name" in line and secret not in line
    assert fake.requests == []


def test_a_team_file_over_64_kb_or_that_is_a_folder_is_invalid(token, capsys, tmp_path):
    big = tmp_path / "big.json"
    big.write_text(
        '{"workspace_id": "team0001", "list_id": "list0001", "pad": "%s"}'
        % ("x" * 70000)
    )
    assert stop_case(capsys, tmp_path, config=big)[0] == 2
    assert (
        stop_case(capsys, tmp_path, config=tmp_path)[0] == 2
    )  # a folder is not a regular file


def test_an_unset_or_empty_token_stops_before_any_request_and_writes_nothing(
    capsys, tmp_path, monkeypatch
):
    code, line, fake = stop_case(capsys, tmp_path)
    assert (code, "code=E-CLK-NO-TOKEN" in line) == (2, True)
    assert fake.requests == []
    monkeypatch.setenv("CLICKUP_API_TOKEN", "  ")
    assert stop_case(capsys, tmp_path)[0] == 2


def test_a_401_stops_with_the_auth_code_and_a_failed_read_with_the_read_code(
    token, capsys, tmp_path
):
    code, line, _ = stop_case(capsys, tmp_path, fake=make_fake(forced=[http(401)]))
    assert (code, "code=E-CLK-AUTH" in line) == (4, True)
    code, line, _ = stop_case(capsys, tmp_path, fake=make_fake(forced=[http(500)]))
    assert (code, "code=E-CLK-READ" in line) == (3, True)
    code, line, _ = stop_case(
        capsys, tmp_path, fake=make_fake(forced=[http(429, **{"Retry-After": "100"})])
    )
    assert (code, "code=E-CLK-RATE-LIMITED" in line) == (3, True)
    assert run(capsys, tmp_path / "ok")[0] == 0  # the passing case beside them


def test_a_401_on_a_task_read_is_inaccessible_when_the_user_read_works_else_a_stop(
    token, capsys, tmp_path
):
    # the token works (the user read answers), so one task refused to it is an answer
    fake = make_fake()
    fake.routes[("GET", "/task/{task_id}")] = lambda request: Response({}, 401)
    out = tmp_path / "answer"
    assert run(capsys, out, "--hidden-task", "hidden0001", fake=fake)[0] == 0
    assert facts_of(out)["hidden_task_answer"] == "inaccessible"
    # the user read fails the second time too: the token itself is refused, a stop
    fake = make_fake()
    fake.routes[("GET", "/task/{task_id}")] = lambda request: Response({}, 401)
    fake.routes[("GET", "/user")] = Sequence(
        [load_fixture("user.json"), Response({}, 401)]
    )
    code, line, _ = stop_case(
        capsys, tmp_path, "--hidden-task", "hidden0001", fake=fake
    )
    assert code == 4 and "code=E-CLK-AUTH" in line


@pytest.mark.parametrize(
    "extra",
    [
        ["--scratch-list", "list0001"],
        ["--cleanup"],
        ["--source", "words"],
        ["--by", "someone"],
        ["--channel", "chat"],
        ["--relayed-by", "someone"],
        ["--at", "now"],
    ],
)
def test_the_write_half_options_are_refused_with_a_usage_error(
    token, capsys, tmp_path, extra
):
    fake = make_fake()
    out = tmp_path / "out"
    code, lines, err = run(capsys, out, *extra, fake=fake)
    assert code == 2 and lines == [] and "unrecognized arguments" in err
    assert fake.requests == [] and not out.exists()
    assert run(capsys, out, fake=fake)[0] == 0  # the passing case: no write-half option


def test_a_non_empty_out_folder_or_a_file_as_out_is_refused(token, capsys, tmp_path):
    full = tmp_path / "full"
    full.mkdir()
    (full / "keep.txt").write_text("x")
    fake = make_fake()
    code, lines, _ = run(capsys, full, fake=fake)
    assert code == 2 and "key=--out" in lines[0] and fake.requests == []
    assert (full / "keep.txt").read_text() == "x" and [
        p.name for p in full.iterdir()
    ] == ["keep.txt"]
    afile = tmp_path / "afile"
    afile.write_text("x")
    assert run(capsys, afile)[0] == 2


@pytest.mark.parametrize(
    "bad",
    [
        "owner/repo",
        "owner/repo#",
        "owner/repo#12x",
        "../repo#5",
        "owner/..#5",
        "./repo#5",
        "owner repo#5",
        "owner/repo/extra#5",
        "{owner}/{repo}#5",
    ],
)
def test_a_bad_gh_issue_is_refused_before_anything_runs(token, capsys, tmp_path, bad):
    fake, gh = make_fake(), FakeGh()
    code, lines, _ = run(capsys, tmp_path / "out", "--gh-issue", bad, fake=fake, gh=gh)
    assert code == 2 and "key=--gh-issue" in lines[0]
    assert fake.requests == [] and gh.calls == []
    # the passing case: a well-formed issue runs
    run(capsys, tmp_path / "ok", "--gh-issue", "owner/repo#5", fake=fake, gh=gh)
    assert len(gh.calls) == 1


def test_a_bad_id_option_is_refused_before_any_request(token, capsys, tmp_path):
    fake = make_fake()
    code, lines, _ = run(capsys, tmp_path / "out", "--parent-task", "a/b", fake=fake)
    assert code == 2 and "key=--parent-task" in lines[0] and fake.requests == []


# --- the gh reads ----------------------------------------------------------------------------


def test_each_gh_issue_is_read_with_exactly_three_words_and_no_shell(
    token, capsys, tmp_path
):
    gh = FakeGh(
        answers={
            "repos/owner/repo/issues/5": {
                "state": "closed",
                "state_reason": "duplicate",
                "repository_url": "https://api.github.com/repos/owner/repo",
                "assignees": [{"id": 4242424, "login": "somebody"}],
                "title": "Secret title",
                "body": "Secret body",
            },
            "repos/owner/new/issues/6": {
                "state": "closed",
                "state_reason": "transferred",
                "repository_url": "https://api.github.com/repos/other/place",
                "assignees": [],
            },
        }
    )
    out = tmp_path / "out"
    code, lines, _ = run(
        capsys, out, "--gh-issue", "owner/repo#5", "--gh-issue", "owner/new#6", gh=gh
    )
    assert code == 0
    assert [argv for argv, _ in gh.calls] == [
        ["gh", "api", "repos/owner/repo/issues/5"],
        ["gh", "api", "repos/owner/new/issues/6"],
    ]
    for _, kwargs in gh.calls:
        assert kwargs["shell"] is False and kwargs["timeout"] == 30
    issues = facts_of(out)["github_issues"]
    assert issues[0] == {
        "read": "ok",
        "state": "closed",
        "state_reason": "duplicate",
        "assignee_count": 1,
        "in_the_named_repository": True,
    }
    assert issues[1]["in_the_named_repository"] is False  # transferred away
    written = "".join(everything_written(out).values())
    for leaked in (
        "Secret title",
        "Secret body",
        "somebody",
        "4242424",
        "api.github.com",
    ):
        assert leaked not in written


def test_a_failed_gh_read_is_recorded_and_the_probe_goes_on(token, capsys, tmp_path):
    out = tmp_path / "out"
    code, lines, _ = run(
        capsys, out, "--gh-issue", "owner/repo#5", gh=FakeGh(returncode=1)
    )
    assert code == 0 and lines[0].startswith("ITERCLICK probe ok")
    assert facts_of(out)["github_issues"] == [{"read": "failed"}]


# --- what reaches the files ------------------------------------------------------------------

LEAKS = [
    "86zq7secret",
    "86zq7parent",
    "86zq7sub1",
    "Secret Roadmap",
    "Confidential plan",
    "Acme",
    "Jane Roe",
    "jane.roe",
    "55555555",
    "66666666",
    "John Doe",
    "launch-secret",
    "5f2a9c1e",
    "1700000012345",
    "12345",
    "Real List Label",
    "Quarterly Folder",
    "app.clickup.com/t/86zq7secret",
]
REAL_LOOKING_PARENT = {
    "id": "86zq7secret",
    "name": "Secret Roadmap Q3",
    "markdown_description": "Confidential plan for Acme",
    "url": "https://app.clickup.com/t/86zq7secret",
    "status": {"status": "in review", "type": "custom"},
    "creator": {
        "id": 55555555,
        "username": "Jane Roe",
        "email": "jane.roe@acme.example",
    },
    "assignees": [{"id": 66666666, "username": "John Doe"}],
    "date_closed": "1700000012345",
    "orderindex": 5,
    "points": 12345,
    "custom_fields": [
        {
            "id": "5f2a9c1e-7b3d-4e8f-a1c2-9d0e8f7a6b5c",
            "name": "Department",
            "value": "Acme Platform",
        }
    ],
    "tags": [{"name": "launch-secret"}],
    "parent": "86zq7parent",
    "subtasks": [
        {"id": "86zq7sub1", "name": "Real List Label", "parent": "86zq7secret"}
    ],
}
REAL_LOOKING_LIST = {
    "id": "list7777777",
    "name": "Real List Label",
    "folder": {"id": "88888888", "name": "Quarterly Folder"},
    "statuses": [{"id": "st1", "status": "to do", "type": "open", "orderindex": 0}],
}


def test_no_name_email_url_id_or_unlisted_label_of_the_input_reaches_a_file(
    token, capsys, tmp_path
):
    fake = FakeClickUp(
        routes={
            ("GET", "/list/{list_id}"): REAL_LOOKING_LIST,
            ("GET", "/task/{task_id}"): REAL_LOOKING_PARENT,
        }
    )
    out = tmp_path / "out"
    code, lines, err = run(capsys, out, "--parent-task", "parent0001", fake=fake)
    assert code == 0, lines
    files = everything_written(out)
    written = "\n".join(files.values())
    for leaked in LEAKS:
        assert leaked not in written, leaked
    # the words the scrub keeps are the status and type words only
    parent = json.loads(files["recorded/parent-task.json"])
    assert parent["status"] == {"status": "in review", "type": "custom"}
    assert parent["orderindex"] == 5 and parent["points"] == 0
    # every file the probe wrote passes the rule of the recorded fixtures
    for name, text in files.items():
        assert idrules.problems(json.loads(text)) == [], name


def test_the_scrub_maps_one_real_id_to_one_made_up_id_everywhere():
    scrubber = iterclick._Scrubber()
    first = scrubber.scrub(REAL_LOOKING_PARENT)
    assert first["subtasks"][0]["parent"] == first["id"]
    assert first["creator"]["id"] == 9000001 and first["assignees"][0]["id"] == 9000002
    again = scrubber.scrub({"id": "86zq7secret", "parent": "86zq7secret"})
    assert again == {"id": first["id"], "parent": first["id"]}
    assert first["custom_fields"][0]["id"] == "00000000-0000-4000-8000-000000000001"


def test_the_scrub_replaces_every_string_it_was_not_told_to_keep():
    scrubber = iterclick._Scrubber()
    out = scrubber.scrub(
        {
            "label": "A Real Label",
            "custom": {"anything": "else"},
            "type": "drop_down",
            "status": {"status": "to do", "type": "open"},
            "flag": True,
            "nothing": None,
            "count": 7,
            "big": 123456789,
            "empty": "",
        }
    )
    assert out["label"].startswith("Example text ")
    assert out["custom"]["anything"].startswith("Example text ")
    assert out["type"] == "drop_down"
    assert out["status"] == {"status": "to do", "type": "open"}
    assert (out["flag"], out["nothing"], out["count"], out["big"], out["empty"]) == (
        True,
        None,
        7,
        0,
        "",
    )


def test_a_sentinel_token_appears_in_no_stdout_stderr_or_written_file(
    token, capsys, tmp_path
):
    out = tmp_path / "out"
    code, lines, err = run(capsys, out, *READ_ARGS)
    assert code == 0
    assert TOKEN not in "".join(lines) and TOKEN not in err
    assert TOKEN not in "".join(everything_written(out).values())
    code, lines, err = run(
        capsys, tmp_path / "bad", *READ_ARGS, fake=make_fake(forced=[http(500)])
    )
    assert TOKEN not in "".join(lines) and TOKEN not in err


def test_a_body_that_holds_the_token_or_pk_stops_the_probe_and_writes_nothing(
    token, capsys, tmp_path
):
    for value in (TOKEN, "pk_000000_NOTREAL"):
        # an input field the scrub keeps (a type word) that holds the value
        listing = dict(
            load_fixture("list.json"), statuses=[{"status": "to do", "type": value}]
        )
        fake = FakeClickUp(routes={("GET", "/list/{list_id}"): listing})
        out = tmp_path / f"out-{len(value)}"
        code, lines, _ = run(capsys, out, fake=fake)
        assert (
            code == 3 and "code=E-CLK-READ" in lines[0] and "unsafe_output" in lines[0]
        )
        assert not out.exists()
        assert TOKEN not in lines[0]


def test_an_unexpected_failure_prints_a_closed_line_and_no_traceback(
    token, capsys, tmp_path
):
    def broken(req, timeout=None):
        raise RuntimeError("boom " + TOKEN)

    out = tmp_path / "out"
    code = iterclick.main(
        ["probe", "--config", str(CONFIG), "--out", str(out)],
        transport=broken,
        runner=FakeGh(),
    )
    captured = capsys.readouterr()
    assert code == 3
    assert (
        captured.out.strip() == "ITERCLICK probe stop code=E-CLK-READ reason=unexpected"
    )
    assert TOKEN not in captured.out + captured.err and "Traceback" not in captured.err


# --- the script as a program -----------------------------------------------------------------


def test_the_script_runs_from_another_folder_under_isolated_mode(tmp_path):
    script = SKILL / "scripts" / "iterclick.py"
    env = (
        api.env_without_token()
    )  # the child gets no token: it stops before any request
    out = tmp_path / "o"
    done = subprocess.run(
        [
            sys.executable,
            "-I",
            str(script),
            "probe",
            "--config",
            str(CONFIG),
            "--out",
            str(out),
        ],
        cwd=tmp_path,
        env=env,
        capture_output=True,
        text=True,
        timeout=60,
    )
    assert done.returncode == 2, done.stderr
    assert done.stdout.startswith("ITERCLICK probe stop ")
    assert "code=E-CLK-NO-TOKEN" in done.stdout and not out.exists()
    assert done.stderr == ""


def test_probe_help_names_the_read_options_and_none_of_the_write_half(tmp_path):
    script = SKILL / "scripts" / "iterclick.py"
    done = subprocess.run(
        [sys.executable, "-I", str(script), "probe", "--help"],
        cwd=tmp_path,
        env=api.env_without_token(),
        capture_output=True,
        text=True,
        timeout=60,
    )
    assert done.returncode == 0
    for option in (
        "--config",
        "--out",
        "--parent-task",
        "--closed-subtask",
        "--archived-subtask",
        "--missing-task",
        "--hidden-task",
        "--gh-issue",
    ):
        assert option in done.stdout
    for option in (
        "--scratch-list",
        "--cleanup",
        "--source",
        "--by",
        "--channel",
        "--relayed-by",
        "--at",
    ):
        assert option not in done.stdout


def test_the_script_names_neither_the_token_variable_nor_the_http_method_literal():
    text = (SKILL / "scripts" / "iterclick.py").read_text(encoding="utf-8")
    assert "CLICKUP_API_TOKEN" not in text
    assert "DEL" + "ETE" not in text
    assert "src/superclaude" not in text


# --- faults the team-file reader and the two answer reads must not turn into answers -----------


@pytest.mark.parametrize(
    "text",
    [
        "[" * 30000,  # under 64 KB, nested deeper than the parser allows
        '{"a":' * 450
        + "1"
        + "}" * 450,  # parses, but is deep for the token-shaped walk
        '{"a":' * 4000 + "1" + "}" * 4000,
    ],
)
def test_a_deeply_nested_team_file_is_invalid_not_an_unexpected_failure(
    token, capsys, tmp_path, text
):
    config = tmp_path / "team.json"
    config.write_text(text)
    assert len(text) < 64 * 1024
    code, line, fake = stop_case(capsys, tmp_path, config=config)
    assert (
        code == 2 and "code=E-CLK-CONFIG-INVALID" in line and "unexpected" not in line
    )
    assert fake.requests == []
    assert (
        run(capsys, tmp_path / "ok")[0] == 0
    )  # the passing case: the fixture file works


@pytest.mark.parametrize("label", ["missing", "hidden"])
@pytest.mark.parametrize(
    "failure, code_word, exit_code",
    [
        (http(500), "E-CLK-READ", 3),
        (TIMEOUT, "E-CLK-READ", 3),
        (http(429, **{"Retry-After": "100"}), "E-CLK-RATE-LIMITED", 3),
    ],
)
def test_a_failed_read_of_the_missing_or_hidden_task_stops_the_probe(
    token, capsys, tmp_path, label, failure, code_word, exit_code
):
    # the user read and the list read pass; the third request is the task read
    fake = make_fake(forced=[PASS, PASS, failure])
    code, line, _ = stop_case(
        capsys, tmp_path, f"--{label}-task", "gone0001", fake=fake
    )
    assert code == exit_code and f"code={code_word}" in line
    # the passing case beside it: a 404 is the answer for a task that does not exist
    out = tmp_path / "answer"
    assert run(capsys, out, f"--{label}-task", "gone0001")[0] == 0
    assert facts_of(out)[f"{label}_task_answer"] == "not_found"
