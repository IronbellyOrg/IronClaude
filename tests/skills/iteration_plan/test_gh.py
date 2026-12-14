"""gh.py: read calls only, every call tied to the configured repositories, organization and Project, three tries."""

import json
import re

import pytest
from lib import gh

from .conftest import FIXTURES, SKILL, FakeGh, fail, ok


def make(team_config, fake):
    return gh.Gh(team_config, transport=fake, sleep=lambda s: None)


def refused(g, args):
    with pytest.raises(gh.GhError) as ei:
        g.validate(args)
    assert ei.value.code in (
        "E-ITER-REPO-REFUSED",
        "E-ITER-CONFIG-INVALID",
    ) and ei.value.exit_code in (2, 4)
    return ei.value


# ---------------------------------------------------------------- every repository call carries --repo <config repo>
def test_repository_calls_carry_the_configured_repo(team_config, fake_gh):
    g = make(team_config, fake_gh)
    g.validate(["issue", "list", "--repo", "sample-org/web", "--state", "open"])
    g.validate(["pr", "view", "7", "--repo", "sample-org/docs"])
    g.validate(["repo", "view", "sample-org/web"])
    refused(g, ["issue", "list", "--state", "open"])  # no --repo
    refused(g, ["pr", "list"])  # a bare gh pr
    refused(
        g, ["issue", "view", "3", "--repo", "other-org/web"]
    )  # another organization
    refused(
        g, ["issue", "view", "3", "--repo", "sample-org/unknown"]
    )  # not a configured repository
    refused(
        g,
        ["issue", "view", "3", "--repo", "sample-org/web", "--repo", "sample-org/docs"],
    )  # two repositories
    refused(g, ["repo", "set-default", "sample-org/web"])  # never a default repository


def test_api_paths_are_the_configured_repositories_or_organization(
    team_config, fake_gh
):
    g = make(team_config, fake_gh)
    for ok_path in (
        "repos/sample-org/web/issues/12",
        "repos/sample-org/docs",
        "orgs/sample-org/issue-fields",
        "user",
        "rate_limit",
    ):
        g.validate(["api", ok_path])
    g.validate(
        ["api", "--paginate", "--slurp", "repos/sample-org/web/issues?state=open"]
    )
    g.validate(["api", "user", "--jq", ".login"])
    refused(g, ["api", "repos/other-org/web/issues"])
    refused(g, ["api", "repos/sample-org/elsewhere/issues"])
    refused(g, ["api", "orgs/other-org/members"])
    refused(g, ["api", "gists"])
    refused(g, ["api", "repos/{owner}/{repo}/issues"])  # never the placeholder form
    refused(g, ["api", "repos/:owner/:repo/issues"])
    refused(g, ["api", "https://api.example.invalid/repos/sample-org/web"])  # a host
    refused(g, ["api", "--hostname", "example.invalid", "user"])
    refused(g, [])


def test_project_calls_carry_the_configured_organization_and_number(
    team_config, fake_gh
):
    g = make(team_config, fake_gh)
    g.validate(
        ["project", "item-list", "3", "--owner", "sample-org", "--format", "json"]
    )
    g.validate(["project", "field-list", "3", "--owner", "sample-org"])
    g.validate(
        ["project", "item-list", "3", "--owner", "sample-org", "--limit", "200"]
    )  # another number is not the Project number
    refused(
        g, ["project", "item-list", "--owner", "sample-org", "--limit", "3"]
    )  # the number must follow the subcommand
    refused(g, ["project", "item-list", "200", "--owner", "sample-org", "--limit", "3"])
    refused(g, ["project", "item-list", "3", "--owner", "other-org"])
    refused(g, ["project", "item-list", "4", "--owner", "sample-org"])
    refused(g, ["project", "item-list", "3"])
    refused(g, ["project", "item-add", "3", "--owner", "sample-org", "--url", "x"])


def test_nothing_that_writes_is_accepted(team_config, fake_gh):
    g = make(team_config, fake_gh)
    for args in (
        ["api", "-X", "PATCH", "repos/sample-org/web/issues/1"],
        ["api", "--method", "x", "repos/sample-org/web/issues/1"],
        ["api", "repos/sample-org/web/issues/1/labels", "-f", "labels[]=x"],
        ["api", "repos/sample-org/web/issues", "--input", "body.json"],
        [
            "api",
            "graphql",
            "-f",
            "query=mutation { addProjectV2ItemById(input: {}) { clientMutationId } }",
        ],
        ["issue", "create", "--repo", "sample-org/web"],
        ["issue", "edit", "1", "--repo", "sample-org/web"],
        ["pr", "create", "--repo", "sample-org/web"],
        ["auth", "login"],
        ["release", "list"],
        ["orca", "x"],
    ):
        refused(g, args)
    g.validate(
        ["api", "graphql", "-f", "query=query { viewer { login } }"]
    )  # a read query is fine
    assert fake_gh.calls == []


# ---------------------------------------------------------------- three tries, then E-ITER-GH-READ, nothing written
def test_a_read_that_fails_three_times_raises_gh_read_and_writes_nothing(team_config):
    fake = FakeGh().on("repos/sample-org/web", fail("HTTP 502"))
    g = make(team_config, fake)
    with pytest.raises(gh.GhError) as ei:
        g.api_json("repos/sample-org/web")
    assert ei.value.code == "E-ITER-GH-READ" and ei.value.exit_code == 3
    assert len(fake.calls) == 3 and fake.write_calls() == []


def test_a_read_that_succeeds_on_the_third_try_returns_it(team_config, recorded):
    fake = FakeGh().on(
        "repos/sample-org/web",
        fail("HTTP 502"),
        fail("HTTP 502"),
        ok(json.dumps(recorded("repo-web"))),
    )
    g = make(team_config, fake)
    assert g.repo("WEB")["node_id"] == "R_web" and len(fake.calls) == 3


def test_a_transport_that_raises_counts_as_a_failed_try(team_config):
    fake = FakeGh().on("user", OSError("no network"), ok("kim-sample\n"))
    assert make(team_config, fake).login() == "kim-sample" and len(fake.calls) == 2


def test_no_token_is_ever_printed(team_config):
    secret = "ghp_" + "A1b2C3d4E5f6G7h8I9j0K1l2"
    fake = FakeGh().on("user", fail(f"401 token {secret} rejected"))
    with pytest.raises(gh.GhError) as ei:
        make(team_config, fake).login()
    assert (
        secret not in str(ei.value)
        and secret not in ei.value.message
        and "[token removed]" in ei.value.message
    )
    assert secret not in gh.scrub(f"Authorization: bearer {secret}")


# ---------------------------------------------------------------- the reads the later verbs use
def test_pagination_is_flattened_and_helpers_read(team_config, recorded):
    fake = FakeGh()
    fake.on("--paginate", ok(json.dumps([[{"n": 1}, {"n": 2}], [{"n": 3}]])))
    fake.on("issues/12", ok(json.dumps(recorded("issue-web-12"))))
    fake.on("auth status", ok("Logged in"))
    fake.on("graphql", ok(json.dumps({"data": {"viewer": {"login": "x"}}})))
    g = make(team_config, fake)
    assert [
        r["n"]
        for r in g.api_json("repos/sample-org/web/issues?state=open", paginate=True)
    ] == [1, 2, 3]
    assert g.issue("WEB", 12)["number"] == 12 and g.auth_status() is True
    assert (
        g.graphql("query { viewer { login } }", first=5)["data"]["viewer"]["login"]
        == "x"
    )
    assert fake.write_calls() == []


# ---------------------------------------------------------------- the fake counts every kind of write
@pytest.mark.parametrize(
    "call",
    [
        ["project", "item-add", "7", "--owner", "sample-org", "--url", "u"],
        ["project", "item-edit", "--id", "I", "--project-id", "P", "--field-id", "F"],
        ["project", "item-create", "7", "--owner", "sample-org"],
        ["project", "item-delete", "7", "--owner", "sample-org"],
        ["api", "-X", "POST", "repos/sample-org/web/issues/1/labels", "--input", "f"],
        ["api", "repos/sample-org/web/issues/1/assignees", "--input", "f"],
        ["api", "graphql", "-f", "query=mutation { x }"],
        ["issue", "edit", "1", "--repo", "sample-org/web", "--add-label", "x"],
        ["pr", "merge", "1", "--repo", "sample-org/web"],
    ],
)
def test_write_calls_counts_a_project_item_add_or_edit_and_every_other_write(call):
    fake = FakeGh()
    fake.calls.append(call)
    assert fake.write_calls() == [call]


@pytest.mark.parametrize(
    "call",
    [
        ["project", "item-list", "7", "--owner", "sample-org"],
        ["project", "field-list", "7", "--owner", "sample-org"],
        ["project", "view", "7", "--owner", "sample-org"],
        ["api", "repos/sample-org/web/issues/1"],
        ["api", "graphql", "-f", "query=query { viewer { login } }"],
        ["issue", "view", "1", "--repo", "sample-org/web"],
        ["issue", "list", "--repo", "sample-org/web"],
        ["pr", "view", "1", "--repo", "sample-org/web"],
        ["auth", "status"],
    ],
)
def test_write_calls_counts_no_read(call):
    fake = FakeGh()
    fake.calls.append(call)
    assert fake.write_calls() == []


# ---------------------------------------------------------------- the closed set of write calls (design section 11, D27)
WEB = "sample-org/web"
LABEL = "issue-watch:trigger"


def bound(team_config, fake):
    g = make(team_config, fake)
    g.set_project_id("PVT_sample")
    return g


def do(g, call, **kw):
    """Build the arguments of one closed write and send them through `Gh.write`."""
    args, text = g.build_write(call, **kw)
    return g.write(call, args, text, kw.get("tmp_dir"))


def write_refused(g, args, tmp_path):
    with pytest.raises(gh.GhError) as ei:
        g.validate_write(args, tmp_path)
    assert ei.value.code == "E-ITER-REPO-REFUSED" and ei.value.exit_code == 4
    return ei.value


def test_each_write_call_is_accepted_in_exactly_its_one_form(team_config, tmp_path):
    fake = FakeGh()
    fake.on("", ok("done"))
    g = bound(team_config, fake)
    url = f"https://github.com/{WEB}/issues/12"
    edit = dict(item_id="PVTI_1", project_id="PVT_sample", field_id="PVTF_1")
    assert do(g, "board-add", url=url).rc == 0
    assert do(g, "item-edit", iteration_id="it1", **edit).rc == 0
    assert do(g, "item-edit", option_id="opt1", **edit).rc == 0
    body = lambda **kw: dict(repo=WEB, number=12, tmp_dir=tmp_path, **kw)  # noqa: E731
    assert do(g, "assignee-add", body={"assignees": ["lou-sample"]}, **body()).rc == 0
    assert (
        do(g, "assignee-remove", body={"assignees": ["max-sample"]}, **body()).rc == 0
    )
    assert do(g, "trigger-label", body={"labels": [LABEL]}, **body()).rc == 0
    assert do(g, "approved", body={"issue_field_values": []}, **body()).rc == 0
    calls = fake.calls
    assert calls[0] == [
        "project",
        "item-add",
        "3",
        "--owner",
        "sample-org",
        "--url",
        url,
    ]
    assert calls[1][:2] == ["project", "item-edit"] and calls[1][-2:] == [
        "--iteration-id",
        "it1",
    ]
    assert calls[2][-2:] == ["--single-select-option-id", "opt1"]
    paths = [(c[2], c[3]) for c in calls[3:]]
    assert paths == [
        ("POST", f"repos/{WEB}/issues/12/assignees"),
        ("DELETE", f"repos/{WEB}/issues/12/assignees"),
        ("POST", f"repos/{WEB}/issues/12/labels"),
        ("POST", f"repos/{WEB}/issues/12/issue-field-values"),
    ]
    assert len(fake.write_calls()) == 7  # one transport call for each write, no retry
    assert all(c[0] == "api" and c[4] == "--input" for c in calls[3:])
    for c in calls[3:]:
        f = (tmp_path / c[5].split("/")[-1]).resolve()
        assert f.parent == tmp_path.resolve() and f.stat().st_mode & 0o077 == 0


@pytest.mark.parametrize(
    "args",
    [
        ["pr", "merge", "1", "--repo", WEB],
        ["pr", "view", "1", "--repo", WEB],
        ["issue", "edit", "1", "--repo", WEB, "--add-label", "x"],
        ["repo", "set-default", WEB],
        ["label", "create", "x", "--repo", WEB],
        [
            "project",
            "item-add",
            "3",
            "--owner",
            "other-org",
            "--url",
            f"https://github.com/{WEB}/issues/1",
        ],
        [
            "project",
            "item-add",
            "9",
            "--owner",
            "sample-org",
            "--url",
            f"https://github.com/{WEB}/issues/1",
        ],
        [
            "project",
            "item-add",
            "3",
            "--owner",
            "sample-org",
            "--url",
            "https://github.com/other-org/web/issues/1",
        ],
        [
            "project",
            "item-edit",
            "--id",
            "I",
            "--project-id",
            "PVT_other",
            "--field-id",
            "F",
            "--iteration-id",
            "x",
        ],
        ["project", "item-delete", "3", "--owner", "sample-org"],
        ["api", "graphql", "-f", "query=mutation { addProjectV2ItemById }"],
    ],
)
def test_a_write_outside_the_closed_set_is_refused_before_any_call(
    team_config, tmp_path, args
):
    write_refused(bound(team_config, FakeGh()), args, tmp_path)


def test_an_api_write_is_refused_unless_its_method_path_and_input_file_are_exact(
    team_config, tmp_path
):
    g = bound(team_config, FakeGh())
    f = tmp_path / "in.json"
    f.write_text("{}")
    good = ["api", "-X", "POST", f"repos/{WEB}/issues/5/labels", "--input", str(f)]
    assert g.validate_write(good, tmp_path) == "trigger-label"
    for bad in (
        [
            "api",
            "-X",
            "POST",
            f"repos/{WEB}/labels",
            "--input",
            str(f),
        ],  # never creates a label
        ["api", "-X", "PUT", f"repos/{WEB}/issues/5/labels", "--input", str(f)],
        [
            "api",
            "-X",
            "POST",
            "repos/sample-org/unknown/issues/5/labels",
            "--input",
            str(f),
        ],
        ["api", "-X", "POST", "repos/other-org/web/issues/5/labels", "--input", str(f)],
        [
            "api",
            "-X",
            "POST",
            f"repos/{WEB}/issues/5/labels",
            "--input",
            "/tmp/elsewhere.json",
        ],
        [
            "api",
            "-X",
            "POST",
            f"repos/{WEB}/issues/5/labels",
            "--input",
            str(f),
            "-f",
            "a=b",
        ],
        ["api", "-X", "POST", f"repos/{WEB}/issues/5/comments", "--input", str(f)],
        ["api", "-X", "POST", f"repos/{WEB}/issues/x/labels", "--input", str(f)],
    ):
        write_refused(g, bad, tmp_path)
    sub = tmp_path / "sub"
    sub.mkdir()
    inner = sub / "in.json"
    inner.write_text("{}")  # a real file, but not directly in the run's tmp folder
    write_refused(
        g,
        ["api", "-X", "POST", f"repos/{WEB}/issues/5/labels", "--input", str(inner)],
        tmp_path,
    )
    link = tmp_path / "link.json"
    link.symlink_to(f)
    write_refused(
        g,
        ["api", "-X", "POST", f"repos/{WEB}/issues/5/labels", "--input", str(link)],
        tmp_path,
    )


def test_an_item_edit_is_refused_for_any_project_but_the_one_resolved_live(
    team_config, tmp_path
):
    g = make(team_config, FakeGh())  # no project id resolved yet: refuse every edit
    edit = [
        "project",
        "item-edit",
        "--id",
        "I",
        "--project-id",
        "PVT_sample",
        "--field-id",
        "F",
        "--iteration-id",
        "x",
    ]
    write_refused(g, edit, tmp_path)
    g.set_project_id("PVT_sample")
    assert g.validate_write(edit, tmp_path) == "item-edit"


def test_the_trigger_label_call_adds_only_the_configured_label(team_config, tmp_path):
    g = bound(team_config, FakeGh())
    for body in ({"labels": ["other"]}, {"labels": [LABEL, "x"]}, {"labels": []}, {}):
        with pytest.raises(gh.GhError):
            do(g, "trigger-label", repo=WEB, number=5, body=body, tmp_dir=tmp_path)


def test_a_write_is_tried_once_and_its_error_text_loses_any_token(
    team_config, tmp_path
):
    fake = FakeGh()
    fake.on("", fail("denied gho_" + "a" * 30 + " for the caller", rc=1))
    res = do(
        bound(team_config, fake),
        "assignee-add",
        repo=WEB,
        number=5,
        body={"assignees": ["lou-sample"]},
        tmp_dir=tmp_path,
    )
    assert res.rc == 1 and len(fake.calls) == 1
    assert "gho_" not in res.err and "[token removed]" in res.err


def test_write_takes_the_call_name_the_arguments_and_the_input_text(
    team_config, tmp_path
):
    fake = FakeGh()
    fake.on("", ok("done"))
    g = bound(team_config, fake)
    args, text = g.build_write(
        "assignee-add",
        repo=WEB,
        number=5,
        body={"assignees": ["lou-sample"]},
        tmp_dir=tmp_path,
    )
    assert args[5].startswith(str(tmp_path)) and text == '{"assignees": ["lou-sample"]}'
    for name, a, t in (
        ("trigger-label", args, text),  # the arguments are another call
        ("assignee-add", args, None),  # an API write has its input text
        ("assignee-add", [*args[:3], f"repos/{WEB}/issues/5/labels", *args[4:]], text),
        ("not-a-call", args, text),
    ):
        with pytest.raises(gh.GhError) as ei:
            g.write(name, a, t, tmp_path)
        assert ei.value.code == "E-ITER-REPO-REFUSED"
    with pytest.raises(gh.GhError):  # no tmp folder given
        g.write("assignee-add", args, text)
    assert fake.calls == []
    assert (
        g.write("assignee-add", args, text, tmp_path).rc == 0 and len(fake.calls) == 1
    )


def test_the_date_of_an_events_read_comes_from_the_response_header(team_config):
    fake = FakeGh()
    fake.on(
        "events",
        ok(
            'HTTP/2.0 200 OK\r\nDate: Mon, 14 Dec 2026 10:00:03 GMT\r\n\r\n[{"event": "labeled"}]'
        ),
    )
    g = make(team_config, fake)
    body, when = g.read_with_date(f"repos/{WEB}/issues/5/events")
    assert (
        body == [{"event": "labeled"}]
        and when.isoformat() == "2026-12-14T10:00:03+00:00"
    )
    assert fake.calls == [["api", "-i", f"repos/{WEB}/issues/5/events"]]
    for path in (f"repos/{WEB}/pulls/5", "repos/other-org/web/issues/5/events", "user"):
        with pytest.raises(gh.GhError):
            g.read_with_date(path)


# ---------------------------------------------------------------- the module's write text sits only in the write functions, tests never reach gh
WRITE_TEXT = re.compile(
    r"\b(POST|PATCH|PUT|DELETE)\b|set_approved|addProjectV2|updateProjectV2|createIssue|updateIssue|setIssueField|IssueFieldValue"
)
WRITE_FUNCTIONS = {"write"}  # `set_approved` joins it in Task 14


def test_gh_py_holds_write_text_only_in_the_write_functions():
    import ast

    path = SKILL / "scripts" / "lib" / "gh.py"
    text = path.read_text()
    tree = ast.parse(text)
    lines = text.splitlines()
    inside = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name in WRITE_FUNCTIONS:
            inside |= set(range(node.lineno, node.end_lineno + 1))
    outside = [
        (n, ln)
        for n, ln in enumerate(lines, 1)
        if n not in inside and WRITE_TEXT.search(ln)
    ]
    assert outside == []  # Gh.read, Gh.validate and the module text hold no write verb
    assert not re.search(r"\.(post|patch|put|delete)\(", text)
    names = {n.name for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)}
    assert WRITE_FUNCTIONS <= names


def test_the_fake_transport_is_the_default_in_every_test(
    team_config, _fake_is_the_default_transport
):
    g = gh.Gh(team_config, sleep=lambda s: None)
    assert g.transport is _fake_is_the_default_transport and isinstance(
        g.transport, FakeGh
    )
    with pytest.raises(
        gh.GhError
    ):  # the empty default fake answers with a failure, never with GitHub
        g.login()
    with pytest.raises(AssertionError, match="real gh"):
        gh.SubprocessTransport().run(["api", "user"])


def test_recorded_fixtures_carry_provenance_and_no_token_or_real_name():
    files = sorted((FIXTURES / "recorded").glob("*.json"))
    assert files
    for f in files:
        text = f.read_text()
        data = json.loads(text)
        assert data.get("_provenance"), f.name
        assert not re.search(
            r"gh[pousr]_[A-Za-z0-9]{20,}|github_pat_|ironbelly|clayphi|\bclay\b|\bryan\b|\bwilliam\b",
            text,
            re.I,
        ), f.name
