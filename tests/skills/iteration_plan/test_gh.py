"""gh.py: read calls only, every call tied to the configured repositories, organization and Project, three tries."""

import json
import re

import pytest
from lib import gh

from .conftest import FIXTURES, FakeGh, fail, ok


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
    # only the Orca command is refused; a word "orca" in a path (a repository named IronOrca, a label) is a normal read
    g.validate(["api", "repos/sample-org/web/issues?labels=orca"])
    refused(g, ["api", "orgs/other-org/members"])
    refused(g, ["api", "gists"])
    refused(g, ["api", "repos/{owner}/{repo}/issues"])  # never the placeholder form
    refused(g, ["api", "repos/:owner/:repo/issues"])
    refused(g, ["api", "https://api.example.invalid/repos/sample-org/web"])  # a host
    refused(g, ["api", "--hostname", "example.invalid", "user"])
    refused(g, [])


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


# ---------------------------------------------------------------- the closed set of write calls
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
    assert (
        paths
        == [
            ("POST", f"repos/{WEB}/issues/12/assignees"),
            ("DELETE", f"repos/{WEB}/issues/12/assignees"),
            ("POST", f"repos/{WEB}/issues/12/labels"),
        ]
    )  # the Approved write is made only through set_approved(): tests/skills/iteration_plan/test_approved_guard.py
    assert len(fake.write_calls()) == 6  # one transport call for each write, no retry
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


# ---------------------------------------------------------------- the module's write text sits only in the write functions, tests never reach gh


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


@pytest.mark.parametrize(
    "args",
    [
        ["api", "repos/sample-org/web", "-XDELETE"],
        ["api", "repos/sample-org/web", "-iXPOST"],
        ["api", "repos/sample-org/web", "-ifq=1"],
        ["api", "repos/sample-org/web", "-iFq=1"],
        ["issue", "view", "1", "--repo", "sample-org/web", "-Rother/repo"],
        ["pr", "view", "1", "--repo", "sample-org/web", "-wRother/repo"],
    ],
)
def test_a_glued_write_or_repository_flag_is_refused(team_config, args):
    g = gh.Gh(team_config, transport=FakeGh(), sleep=lambda s: None)
    with pytest.raises(gh.GhError) as caught:
        g.validate(args)
    assert caught.value.code == "E-ITER-REPO-REFUSED"
