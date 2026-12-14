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
        ["api", "-XDELETE", "repos/sample-org/web/issues/1"],
        ["api", "repos/sample-org/web/issues/1", "-XPATCH"],
        ["api", "-iXPOST", "repos/sample-org/web/issues/1/labels"],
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


# ---------------------------------------------------------------- the module has no write call, tests never reach gh
def test_gh_py_holds_no_write_verb_or_issue_field_write():
    text = (SKILL / "scripts" / "lib" / "gh.py").read_text()
    assert not re.search(r"\b(POST|PATCH|PUT|DELETE)\b", text)
    assert not re.search(
        r"set_approved|addProjectV2|updateProjectV2|createIssue|updateIssue|setIssueField|IssueFieldValue",
        text,
    )
    assert not re.search(r"\.(post|patch|put|delete)\(", text)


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
