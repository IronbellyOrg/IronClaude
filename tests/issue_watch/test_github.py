"""Tests for ``github.py`` of the issue watcher, part A.

Part A covers the argv builders G1 to G7 (design 8.1), the jq and GraphQL
constants, ``classify`` (design 8.2), the rate-limit time (design 8.3, DF-35)
and the ``_assumed_shape`` fixtures (DF-32). Every expected argv is written out
literally; no case runs a real command.
"""

from __future__ import annotations

import json
import re
from dataclasses import replace
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

from superclaude.cli.issue_watch import audit, github
from superclaude.cli.issue_watch.predicates import (
    ADVANCE_MARKER_PREFIX,
    CLAIM_MARKER,
    ROLE_READ_KINDS,
    ApproverPolicy,
    ApproverSnapshot,
    Blocker,
    CommentEdit,
    DiscoveredIssue,
    EditEvidence,
    IssueSnapshot,
    LabelEvent,
    Login,
    MarkerEvidence,
    ProjectItem,
    StatusEvent,
    advance_marker_newer,
    approval_of,
)

from .conftest import FakeRunner, load_fixture, result, role_reply

FIXTURES = Path(__file__).parent / "fixtures" / "_assumed_shape"
NOW = datetime(2026, 11, 7, 12, 0, 0, tzinfo=timezone.utc)
G1_ARGV = ("gh", "api", "user", "--include")
EVENTS_JQ = (
    "[.[] | {id, event, label: .label.name, actor_id: .actor.id, "
    "actor_login: .actor.login, actor_type: .actor.type, created_at}]"
)
MARKER_JQ = (
    "[.[] | {id, login: .user.login, created_at, updated_at, "
    'marker: (.body | contains("<!-- sc:issue:claim -->"))}]'
)
REREAD_JQ = (
    "{number, state, labels: ([.labels[].name] + [.issue_field_values[]? | "
    'select(.issue_field_name == "Approved" and '
    '.single_select_option.name == "Yes") | "issue-field:Approved"]), '
    "assignees: [.assignees[].login]}"
)

# The two GraphQL drafts, written out literally (plan step 3.6): a change to the
# page size, a field name or the paging block in github.py must fail a test.
EDITS_QUERY = """query($owner: String!, $name: String!, $number: Int!, $after: String) {
  repository(owner: $owner, name: $name) {
    issue(number: $number) {
      createdAt
      lastEditedAt
      comments(first: 100, after: $after) {
        nodes { databaseId author { login } createdAt lastEditedAt }
        pageInfo { hasNextPage endCursor }
      }
    }
  }
}"""
PROJECT_ITEMS_QUERY = """query($owner: String!, $name: String!, $number: Int!, $after: String) {
  repository(owner: $owner, name: $name) {
    issue(number: $number) {
      projectItems(first: 100, after: $after) {
        nodes {
          isArchived
          project { id }
          status: fieldValueByName(name: "Status") {
            ... on ProjectV2ItemFieldSingleSelectValue { name }
          }
          pipeline: fieldValueByName(name: "Pipeline") {
            ... on ProjectV2ItemFieldSingleSelectValue { name }
          }
        }
        pageInfo { hasNextPage endCursor }
      }
    }
  }
}"""


def load(name: str) -> dict:
    """Return one ``_assumed_shape`` fixture as a dict."""
    return json.loads((FIXTURES / name).read_text(encoding="utf-8"))


def fail(
    stderr: str, *, stdout: str = "", returncode: int = 1, argv: tuple[str, ...] = ()
):
    """A non-zero ``gh`` result."""
    return result(stdout=stdout, stderr=stderr, returncode=returncode, argv=argv)


def g1_result(headers: list[str], argv: tuple[str, ...] = G1_ARGV):
    """A G1 result: status line, ``headers``, a blank line, then a JSON body.

    [UNVERIFIED, assumed shape] design 835 (the ``--include`` layout) and 838
    (``Retry-After``, ``x-ratelimit-reset``); the captured-layout twin is the
    fixture ``gh_api_user_include_429.json``. FU-1 replaces both.
    """
    head = "".join(f"{h}\n" for h in headers)
    stdout = f"HTTP/2.0 429 Too Many Requests\n{head}\n{{}}\n"
    return result(stdout=stdout, returncode=1, argv=argv)


def all_argvs() -> list[list[str]]:
    """Every argv the builders can make, with and without a cursor, every page."""
    argvs = [
        github.argv_user(),
        github.argv_discover("sc:issue", "owner-login", repo=github.REPO),
        github.argv_reread(42, repo=github.REPO),
    ]
    for page in range(1, 6):
        argvs.append(github.argv_events(42, page, repo=github.REPO))
        argvs.append(github.argv_comments(42, page, repo=github.REPO))
        argvs.append(github.argv_blockers(42, page, repo=github.REPO))
    for after in (None, "Y3Vyc29yOjE="):
        argvs.append(github.argv_edits(42, after, repo=github.REPO))
        argvs.append(github.argv_project_items(42, after, repo=github.REPO))
    return argvs


# --- argv G1 to G7 (design 8.1) ------------------------------------------------


def test_g1_argv_is_literal__fr002() -> None:
    assert github.argv_user() == ["gh", "api", "user", "--include"]


def test_g2_argv_is_the_fr003_literal__fr003() -> None:
    assert github.argv_discover("sc:issue", "owner-login", repo=github.REPO) == [
        "gh",
        "issue",
        "list",
        "--repo",
        "IronbellyOrg/IronClaude",
        "--state",
        "open",
        "--label",
        "sc:issue",
        "--assignee",
        "owner-login",
        "--json",
        "number,labels,assignees,state",
        "-L",
        "100",
    ]


def test_g3_argv_is_literal__fr005_fr006() -> None:
    assert github.argv_events(42, 2, repo=github.REPO) == [
        "gh",
        "api",
        "--method",
        "GET",
        "repos/IronbellyOrg/IronClaude/issues/42/events",
        "-F",
        "per_page=100",
        "-F",
        "page=2",
        "--jq",
        EVENTS_JQ,
    ]


def test_g4_argv_is_literal__fr009() -> None:
    assert github.argv_comments(7, 1, repo=github.REPO) == [
        "gh",
        "api",
        "--method",
        "GET",
        "repos/IronbellyOrg/IronClaude/issues/7/comments",
        "-F",
        "per_page=100",
        "-F",
        "page=1",
        "--jq",
        MARKER_JQ,
    ]


def test_g4_argv_with_the_advance_marker_changes_only_the_jq() -> None:
    claim = github.argv_comments(7, 1, repo=github.REPO)
    advance = github.argv_comments(7, 1, marker=ADVANCE_MARKER_PREFIX, repo=github.REPO)
    assert advance[:-1] == claim[:-1]
    assert advance[-1] == github.ADVANCE_MARKER_JQ != github.MARKER_JQ
    assert json.dumps(ADVANCE_MARKER_PREFIX) in advance[-1]
    assert github.argv_comments(7, 1, marker=CLAIM_MARKER, repo=github.REPO) == claim


def test_advance_marker_comments_flags_only_advance_comments(fake_runner) -> None:
    runner = fake_runner(
        {
            tuple(
                github.argv_comments(
                    42, 1, marker=ADVANCE_MARKER_PREFIX, repo=github.REPO
                )
            ): ok(
                [
                    marker_item(1, login="watcher-bot", marker=True),
                    marker_item(2, login="other-user", marker=False),
                ],
            )
        }
    )
    got = github.advance_marker_comments(
        runner, github.CallBudget(), 42, timeout, repo=github.REPO
    )
    assert got.reason is None
    assert [(m.id, m.marker) for m in got.value] == [(1, True), (2, False)]
    assert advance_marker_newer(got.value, "watcher-bot", STAMPED - timedelta(hours=1))
    assert not advance_marker_newer(
        got.value, "other-user", STAMPED - timedelta(hours=1)
    )


@pytest.mark.parametrize("reply", ["{}", "null", "not json"])
def test_advance_marker_comments_fails_closed(fake_runner, reply: str) -> None:
    argv = tuple(
        github.argv_comments(42, 1, marker=ADVANCE_MARKER_PREFIX, repo=github.REPO)
    )
    runner = fake_runner({argv: result(stdout=reply, argv=argv)})
    got = github.advance_marker_comments(
        runner, github.CallBudget(), 42, timeout, repo=github.REPO
    )
    assert (got.value, got.reason) == (None, "marker_unreadable")


def test_advance_marker_comments_failed_call_is_not_an_empty_tuple(fake_runner) -> None:
    argv = tuple(
        github.argv_comments(42, 1, marker=ADVANCE_MARKER_PREFIX, repo=github.REPO)
    )
    runner = fake_runner({argv: result(returncode=1, stderr="boom", argv=argv)})
    got = github.advance_marker_comments(
        runner, github.CallBudget(), 42, timeout, repo=github.REPO
    )
    assert got.value is None and got.reason == "marker_unreadable"


REPO_VARS = ["-f", "owner=IronbellyOrg", "-f", "name=IronClaude"]


def test_g5_argv_first_page_has_no_cursor__fr003() -> None:
    assert github.argv_edits(42, repo=github.REPO) == [
        "gh",
        "api",
        "graphql",
        "-f",
        f"query={EDITS_QUERY}",
        *REPO_VARS,
        "-F",
        "number=42",
    ]


def test_g5_argv_later_page_adds_the_cursor() -> None:
    assert github.argv_edits(42, "Y3Vyc29yOjE=", repo=github.REPO) == [
        "gh",
        "api",
        "graphql",
        "-f",
        f"query={EDITS_QUERY}",
        *REPO_VARS,
        "-F",
        "number=42",
        "-f",
        "after=Y3Vyc29yOjE=",
    ]


def test_g6_argv_first_page_has_no_cursor__fr007() -> None:
    assert github.argv_project_items(42, repo=github.REPO) == [
        "gh",
        "api",
        "graphql",
        "-f",
        f"query={PROJECT_ITEMS_QUERY}",
        *REPO_VARS,
        "-F",
        "number=42",
    ]


def test_g6_argv_later_page_adds_the_cursor__fr007() -> None:
    assert github.argv_project_items(42, "Y3Vyc29yOjI=", repo=github.REPO) == [
        "gh",
        "api",
        "graphql",
        "-f",
        f"query={PROJECT_ITEMS_QUERY}",
        *REPO_VARS,
        "-F",
        "number=42",
        "-f",
        "after=Y3Vyc29yOjI=",
    ]


# --- the repository is a parameter (plan Task 15) -----------------------------------

OTHER = "Other-Org/Other.Repo"


def _every_argv_for(repo: str) -> dict[str, list[str]]:
    return {
        "discover": github.argv_discover("sc:issue", "owner-login", repo=repo),
        "events": github.argv_events(42, 1, repo=repo),
        "comments": github.argv_comments(42, 1, repo=repo),
        "blockers": github.argv_blockers(42, 1, repo=repo),
        "edits": github.argv_edits(42, None, repo=repo),
        "project_items": github.argv_project_items(42, None, repo=repo),
        "approval_events": github.argv_approval_events(42, None, repo=repo),
        "status_events": github.argv_status_events(42, None, repo=repo),
        "reread": github.argv_reread(42, repo=repo),
    }


def test_every_argv_carries_the_passed_repo_and_not_the_default() -> None:
    owner, name = OTHER.split("/")
    for kind, argv in _every_argv_for(OTHER).items():
        joined = "\n".join(argv)
        assert "IronbellyOrg" not in joined and "IronClaude" not in joined, kind
        if kind in ("edits", "project_items", "approval_events", "status_events"):
            assert f"owner={owner}" in argv and f"name={name}" in argv, kind
        else:
            assert OTHER in joined, kind


def test_the_repo_constant_is_the_forks_and_is_what_gets_read() -> None:
    assert github.REPO == "IronbellyOrg/IronClaude"
    assert f"repos/{github.REPO}/issues/42/events" in " ".join(
        github.argv_events(42, 2, repo=github.REPO)
    )


@pytest.mark.parametrize(
    "bad",
    ["a/b/c", "", "a b/c", "a/b c", "-a/b", "a/-b", "a", "/b", "a/", "a/..", "a/b\n"],
)
def test_a_repo_that_is_not_owner_slash_name_is_refused_before_any_call(
    bad: str,
) -> None:
    for build in (
        lambda: github.argv_discover("sc:issue", "owner-login", repo=bad),
        lambda: github.argv_events(42, 1, repo=bad),
        lambda: github.argv_comments(42, 1, repo=bad),
        lambda: github.argv_blockers(42, 1, repo=bad),
        lambda: github.argv_edits(42, None, repo=bad),
        lambda: github.argv_project_items(42, None, repo=bad),
        lambda: github.argv_approval_events(42, None, repo=bad),
        lambda: github.argv_status_events(42, None, repo=bad),
        lambda: github.argv_reread(42, repo=bad),
    ):
        with pytest.raises(ValueError):
            build()


def test_the_public_reads_pass_the_repo_and_raise_before_a_call() -> None:
    fake_runner = FakeRunner()
    budget = github.CallBudget()
    with pytest.raises(ValueError):
        github.events(fake_runner, budget, 42, lambda: 30.0, repo="a/b/c")
    with pytest.raises(ValueError):
        github.reread(fake_runner, budget, 42, lambda: 30.0, repo=" ")
    with pytest.raises(ValueError):
        github.blocked_by(fake_runner, budget, 42, lambda: 30.0, repo="a/b/c")
    assert fake_runner.calls == []


def test_g7_argv_is_literal__fr011() -> None:
    assert github.argv_reread(42, repo=github.REPO) == [
        "gh",
        "api",
        "--method",
        "GET",
        "repos/IronbellyOrg/IronClaude/issues/42",
        "--jq",
        REREAD_JQ,
    ]


def test_every_gh_api_argv_but_g1_and_graphql_has_method_get() -> None:
    """Design line 554 and DF-28: REST path calls carry ``--method GET``."""
    checked = 0
    for argv in all_argvs():
        if argv[1] != "api" or argv == list(G1_ARGV) or argv[2] == "graphql":
            continue
        checked += 1
        i = argv.index("--method")
        assert argv[i + 1] == "GET"
    assert checked == 16  # 5 pages each of events, comments, blockers; one re-read


def test_no_graphql_argv_has_method() -> None:
    """GraphQL is POST by design (DF-28): no ``--method`` anywhere in it."""
    graphql = [a for a in all_argvs() if a[1] == "api" and a[2] == "graphql"]
    assert len(graphql) == 4
    assert all("--method" not in a for a in graphql)


# --- constants -----------------------------------------------------------------


@pytest.mark.parametrize("query", [github.EDITS_QUERY, github.PROJECT_ITEMS_QUERY])
def test_graphql_constants_name_the_repo_and_never_mutate(query: str) -> None:
    assert "repository(owner: $owner, name: $name)" in query
    assert re.findall(r"\$(\w+): String!", query) == ["owner", "name"]
    assert query.count("String!") == 2
    assert "IronClaude" not in query
    assert "mutation" not in query.lower() and "subscription" not in query.lower()
    assert "$after: String" in query
    assert "$after: String!" not in query
    assert re.search(r"\$after: String(?!!)", query)


def test_graphql_constants_equal_the_literal_drafts__df14() -> None:
    assert github.EDITS_QUERY == EDITS_QUERY
    assert github.PROJECT_ITEMS_QUERY == PROJECT_ITEMS_QUERY


@pytest.mark.parametrize(
    ("query", "tokens"),
    [
        (
            github.EDITS_QUERY,
            [
                "comments(first: 100, after: $after)",
                "createdAt",
                "lastEditedAt",
                "databaseId",
                "author { login }",
                "pageInfo { hasNextPage endCursor }",
            ],
        ),
        (
            github.PROJECT_ITEMS_QUERY,
            [
                "projectItems(first: 100, after: $after)",
                "isArchived",
                "project { id }",
                'status: fieldValueByName(name: "Status")',
                'pipeline: fieldValueByName(name: "Pipeline")',
                "ProjectV2ItemFieldSingleSelectValue { name }",
                "pageInfo { hasNextPage endCursor }",
            ],
        ),
    ],
    ids=["G5", "G6"],
)
def test_graphql_query_asks_for_what_the_parsers_read__df14(
    query: str, tokens: list[str]
) -> None:
    """DF-14: page size 100 and every field ``github.py`` parses must be requested."""
    for token in tokens:
        assert token in query, token


def test_repo_and_caps_are_literal() -> None:
    assert github.REPO == "IronbellyOrg/IronClaude"
    assert github.PAGE_SIZE == 100
    assert github.PAGE_CAP == 5


def test_marker_jq_embeds_the_claim_marker__fr009() -> None:
    assert CLAIM_MARKER in github.MARKER_JQ
    assert github.MARKER_JQ == MARKER_JQ


def test_events_jq_equals_the_design_projection__fr005_fr006() -> None:
    assert github.EVENTS_JQ == EVENTS_JQ


def test_reread_jq_equals_the_design_projection__fr011() -> None:
    assert github.REREAD_JQ == REREAD_JQ


def test_no_argv_requests_title_or_body_as_an_output_field__fr003_nfr002() -> None:
    """Design line 556: the only body access is ``contains(<marker>)`` in G4."""
    contains_marker = "(.body | contains(" + json.dumps(CLAIM_MARKER) + "))"
    assert github.MARKER_JQ.count("body") == 1
    assert contains_marker in github.MARKER_JQ
    for argv in all_argvs():
        for element in argv:
            assert "title" not in element
            if element != github.MARKER_JQ:
                assert "body" not in element
    g4 = github.argv_comments(42, 1, repo=github.REPO)
    assert g4[g4.index("--jq") + 1] == github.MARKER_JQ


def test_no_argv_names_the_upstream_or_a_placeholder() -> None:
    for argv in all_argvs():
        for element in argv:
            assert "SuperClaude-Org" not in element
            assert "{owner}" not in element
            assert "{repo}" not in element


@pytest.mark.parametrize("bad", [0, -1, True, "42", None, 1.0])
def test_bad_issue_number_never_reaches_an_argv(bad: object) -> None:
    with pytest.raises(ValueError):
        github.argv_reread(bad, repo=github.REPO)  # type: ignore[arg-type]


@pytest.mark.parametrize("page", [0, 6, True, "1"])
def test_bad_page_never_reaches_an_argv(page: object) -> None:
    with pytest.raises(ValueError):
        github.argv_events(42, page, repo=github.REPO)  # type: ignore[arg-type]


# --- classify (design 8.2) -----------------------------------------------------


def test_classify_timeout() -> None:
    reply = github.classify(result(timed_out=True))
    assert reply.kind == "timeout"
    assert reply.payload is None


def test_classify_ok_parses_the_json() -> None:
    reply = github.classify(result(stdout='[{"number": 1}]'))
    assert reply.kind == "ok"
    assert reply.payload == [{"number": 1}]


def test_classify_exit_zero_with_text_is_non_json() -> None:
    assert github.classify(result(stdout="not json")).kind == "non_json"
    assert github.classify(result(stdout="")).kind == "non_json"


def test_classify_g1_is_parsed_after_the_header_block__fr002() -> None:
    fixture = load("gh_api_user_include.json")
    reply = github.classify(
        result(stdout=fixture["raw"], argv=G1_ARGV), include_headers=True
    )
    assert reply.kind == "ok"
    assert reply.payload == {"login": "owner-login", "id": 1001}


def test_classify_g1_without_a_header_block_is_non_json__fr002() -> None:
    reply = github.classify(
        result(stdout='{"login": "x", "id": 1}', argv=G1_ARGV), include_headers=True
    )
    assert reply.kind == "non_json"


def test_classify_auth_failed_from_the_401_fixture() -> None:
    fixture = load("gh_stderr_auth_401.json")
    reply = github.classify(fail(fixture["stderr"], returncode=fixture["exit"]))
    assert reply.kind == "auth_failed"


def test_classify_auth_failed_from_gh_auth_login_alone() -> None:
    reply = github.classify(fail("To get started with GitHub CLI, run: gh auth login"))
    assert reply.kind == "auth_failed"


@pytest.mark.parametrize(
    "stdout, stderr",
    [
        (
            json.dumps(load("gh_graphql_insufficient_scopes.json")["payload"]),
            "gh: exit status 1",
        ),
        ("", load("gh_stderr_scope_read_project.json")["stderr"]),
    ],
    ids=["graphql-fixture", "stderr-read-project"],
)
def test_classify_scope_missing(stdout: str, stderr: str) -> None:
    assert github.classify(fail(stderr, stdout=stdout)).kind == "scope_missing"


@pytest.mark.parametrize(
    "stdout, stderr",
    [
        ("", load("gh_stderr_rate_403.json")["stderr"]),
        ("", load("gh_stderr_rate_429.json")["stderr"]),
        ("", "gh: HTTP 403: Secondary RATE LIMIT hit"),
        (
            json.dumps(load("gh_graphql_rate_limited.json")["payload"]),
            "gh: exit status 1",
        ),
    ],
    ids=["403-fixture", "429-fixture", "case-insensitive", "graphql-fixture"],
)
def test_classify_rate_limited__fr028(stdout: str, stderr: str) -> None:
    assert github.classify(fail(stderr, stdout=stdout)).kind == "rate_limited"


def test_classify_403_without_rate_limit_text_is_failed() -> None:
    assert github.classify(fail("gh: HTTP 403: Resource not accessible")).kind == (
        "failed"
    )


def test_classify_transient_for_http_502() -> None:
    fixture = load("gh_stderr_http_502.json")
    reply = github.classify(fail(fixture["stderr"], returncode=fixture["exit"]))
    assert reply.kind == "transient"


# [UNVERIFIED, assumed shape] The inline stderr strings in the classify tests
# below stand in for gh text that design 838 / DF-37 mark as unverified; the
# captured-text twins are the ``gh_stderr_*.json`` fixtures. FU-1 replaces both.
@pytest.mark.parametrize(
    "stderr", ["gh: something else went wrong", "", "gh: HTTP 404: Not Found"]
)
def test_classify_anything_else_is_failed(stderr: str) -> None:
    assert github.classify(fail(stderr)).kind == "failed"


def test_classify_spawn_error_is_failed() -> None:
    assert github.classify(result(spawn_error="FileNotFoundError")).kind == "failed"


def test_classify_gh_error_signs_table_is_the_one_place() -> None:
    assert set(github.GH_ERROR_SIGNS) == {
        "auth_stderr",
        "scope_types",
        "scope_stderr",
        "rate_status_stderr",
        "rate_text_stderr",
        "rate_types",
        "transient_stderr_re",
    }


# --- rate-limit time (design 8.3, DF-35) ---------------------------------------


def test_retry_after_reads_the_g1_header__fr028() -> None:
    assert github.retry_after(g1_result(["Retry-After: 120"])) == 120


def test_retry_after_is_none_when_absent_or_unparseable__fr028() -> None:
    assert github.retry_after(g1_result([])) is None
    assert github.retry_after(g1_result(["Retry-After: soon"])) is None
    assert github.retry_after(g1_result(["Retry-After: -5"])) is None


def test_retry_after_is_none_for_a_call_without_include__fr028() -> None:
    other = g1_result(["Retry-After: 120"], argv=("gh", "api", "user"))
    assert github.retry_after(other) is None


EPOCH = int(NOW.timestamp())


@pytest.mark.parametrize(
    "headers, seconds, reason",
    [
        (["Retry-After: 120"], 120, "rate_limited"),
        (["Retry-After: 1"], 1, "rate_limited"),
        (["Retry-After: 3600"], 3600, "rate_limited"),
        (["Retry-After: 3601"], 3600, "rate_limit_clamped"),
        (["Retry-After: 0"], 3600, "rate_limit_clamped"),
        ([], 3600, "rate_limit_clamped"),
        (["Retry-After: soon"], 3600, "rate_limit_clamped"),
        (["Retry-After: Wed, 21 Oct 2026 07:28:00 GMT"], 3600, "rate_limit_clamped"),
        ([f"x-ratelimit-reset: {EPOCH + 1800}"], 1800, "rate_limited"),
        ([f"X-RateLimit-Reset: {EPOCH + 3600}"], 3600, "rate_limited"),
        ([f"x-ratelimit-reset: {EPOCH + 3601}"], 3600, "rate_limit_clamped"),
        ([f"x-ratelimit-reset: {EPOCH - 10}"], 3600, "rate_limit_clamped"),
        (["x-ratelimit-reset: tomorrow"], 3600, "rate_limit_clamped"),
        (["Retry-After: 60", f"x-ratelimit-reset: {EPOCH + 1800}"], 60, "rate_limited"),
    ],
)
def test_rate_limit_wait_rows__fr028(
    headers: list[str], seconds: int, reason: str
) -> None:
    when, why = github.rate_limit_wait(g1_result(headers), NOW)
    assert when == NOW + timedelta(seconds=seconds)
    assert when.tzinfo is not None
    assert why == reason


def test_rate_limit_wait_clamps_a_call_without_include__fr028() -> None:
    """Absent is clamped: only G1 carries headers (design 8.3)."""
    other = g1_result(
        ["Retry-After: 120"], argv=("gh", "api", "--method", "GET", "repos/x")
    )
    assert github.rate_limit_wait(other, NOW) == (
        NOW + timedelta(seconds=3600),
        "rate_limit_clamped",
    )


# --- the Date header and the G1 header parse -----------------------------------


def test_date_header_parses_the_fixture() -> None:
    fixture = load("gh_api_user_include.json")
    parsed = github.date_header(result(stdout=fixture["raw"], argv=G1_ARGV))
    assert parsed == datetime(2026, 11, 7, 12, 0, 0, tzinfo=timezone.utc)


def test_date_header_is_none_when_absent_unparseable_or_not_g1() -> None:
    assert github.date_header(g1_result([])) is None
    assert github.date_header(g1_result(["Date: not a date"])) is None
    fixture = load("gh_api_user_include.json")
    no_include = result(stdout=fixture["raw"], argv=("gh", "api", "user"))
    assert github.date_header(no_include) is None


def test_user_reads_login_id_and_date_from_the_g1_fixture__fr002(fake_runner) -> None:
    fixture = load("gh_api_user_include.json")
    runner = fake_runner({G1_ARGV: result(stdout=fixture["raw"], argv=G1_ARGV)})
    read = github.user(runner, lambda: 30.0)
    assert read.reason is None
    assert read.value == Login(
        "owner-login", 1001, datetime(2026, 11, 7, 12, 0, 0, tzinfo=timezone.utc)
    )
    assert runner.calls == [(G1_ARGV, None)]


# --- fixtures (DF-32) ----------------------------------------------------------


def test_every_assumed_shape_fixture_parses_and_is_labelled() -> None:
    """Stands in for the check-json hook that is not installed locally."""
    files = sorted(FIXTURES.glob("*.json"))
    assert len(files) == 26  # the two launch replies of the live test are captured
    for path in files:
        data = json.loads(path.read_text(encoding="utf-8"))
        assert data["_assumed_shape"] is True, path.name
        assert isinstance(data["source"], str) and data["source"], path.name


def test_every_captured_fixture_parses_and_says_when_it_was_captured() -> None:
    files = sorted((FIXTURES.parent / "captured").glob("*.json"))
    assert len(files) == 3
    for path in files:
        data = json.loads(path.read_text(encoding="utf-8"))
        assert "_assumed_shape" not in data, path.name
        assert data["captured"].startswith("2026-12-02 live test"), path.name
        assert isinstance(data["source"], str) and data["source"], path.name


def test_every_assumed_shape_fixture_is_read_by_a_test__df32() -> None:
    """A fixture no test reads pins nothing, so FU-1 could not detect a wrong shape.

    This test names no fixture itself, so a file is found only if some test file
    of the suite loads it by name.
    """
    source = "\n".join(
        p.read_text(encoding="utf-8")
        for p in sorted(Path(__file__).parent.glob("test_*.py"))
    )
    for path in sorted(FIXTURES.glob("*.json")):
        assert f'"{path.name}"' in source, f"no test reads {path.name}"


# ==============================================================================
# Part B: paging, null rules, discovery and the call budget (design 8.2, DF-02,
# DF-18, DF-19). Every scripted argv is the literal builder output.
# ==============================================================================

STAMP = "2026-11-07T10:00:00Z"
STAMPED = datetime(2026, 11, 7, 10, 0, 0, tzinfo=timezone.utc)


def timeout() -> float:
    """A ``timeout_for`` that always allows the next call."""
    return 30.0


def ok(payload: object, argv: tuple[str, ...] = ()):
    """An exit-0 ``gh`` result whose stdout is ``payload`` as JSON."""
    return result(stdout=json.dumps(payload), argv=argv)


def event_item(i: int, event: str = "labeled", **over: object) -> dict:
    """One projected G3 item; ``over`` replaces fields.

    [UNVERIFIED, assumed shape] design 836; twin: ``rest_events_page.json``.
    """
    item: dict = {
        "id": i,
        "event": event,
        "label": "sc:issue",
        "actor_id": 1001,
        "actor_login": "owner-login",
        "actor_type": "User",
        "created_at": STAMP,
    }
    item.update(over)
    return item


def marker_item(i: int, **over: object) -> dict:
    """One projected G4 item; ``over`` replaces fields.

    [UNVERIFIED, assumed shape] design 546; twin: ``rest_comments_marker.json``.
    """
    item: dict = {
        "id": i,
        "login": "owner-login",
        "created_at": STAMP,
        "updated_at": STAMP,
        "marker": False,
    }
    item.update(over)
    return item


def full_page(item, page: int) -> list[dict]:
    """100 items with ids that no other full page shares."""
    return [item(i) for i in range((page - 1) * 100 + 1, page * 100 + 1)]


def page_script(argv_for, pages: list[list[dict]]) -> dict:
    """Script page ``p`` of issue 42 to the JSON of ``pages[p - 1]``."""
    script = {}
    for page, items in enumerate(pages, start=1):
        argv = tuple(argv_for(42, page, repo=github.REPO))
        script[argv] = ok(items, argv)
    return script


def page_argvs(argv_for, last: int) -> list[tuple[str, ...]]:
    """The literal argvs of pages 1 to ``last`` of issue 42."""
    return [tuple(argv_for(42, page, repo=github.REPO)) for page in range(1, last + 1)]


REST_READS = pytest.mark.parametrize(
    "read, argv_for, item, unreadable, incomplete",
    [
        (
            github.events,
            github.argv_events,
            event_item,
            "events_unreadable",
            "events_incomplete",
        ),
        (
            github.marker_comments,
            github.argv_comments,
            marker_item,
            "marker_unreadable",
            "marker_unreadable",
        ),
    ],
    ids=["events", "marker"],
)


# --- REST paging (design 8.2, DF-19) ---------------------------------------------


@REST_READS
def test_rest_99_items_is_one_complete_call__fr005_fr006_fr009(
    fake_runner, read, argv_for, item, unreadable, incomplete
) -> None:
    runner = fake_runner(page_script(argv_for, [[item(i) for i in range(1, 100)]]))
    budget = github.CallBudget()
    got = read(runner, budget, 42, timeout, repo=github.REPO)
    assert (got.reason, got.kind) == (None, "ok")
    assert len(got.value) == 99
    assert runner.calls == [(page_argvs(argv_for, 1)[0], None)]
    assert budget.calls == 1


@REST_READS
def test_rest_exactly_100_items_fetches_page_2__fr005_fr006_fr009(
    fake_runner, read, argv_for, item, unreadable, incomplete
) -> None:
    pages = [full_page(item, 1), [item(101), item(102)]]
    runner = fake_runner(page_script(argv_for, pages))
    budget = github.CallBudget()
    got = read(runner, budget, 42, timeout, repo=github.REPO)
    assert (got.reason, got.kind) == (None, "ok")
    assert len(got.value) == 102
    assert [call[0] for call in runner.calls] == page_argvs(argv_for, 2)
    assert budget.calls == 2


@REST_READS
def test_rest_101_items_in_one_page_is_unreadable_not_incomplete__df19(
    fake_runner, read, argv_for, item, unreadable, incomplete
) -> None:
    pages = [[item(i) for i in range(1, 102)]]
    runner = fake_runner(page_script(argv_for, pages))
    got = read(runner, github.CallBudget(), 42, timeout, repo=github.REPO)
    assert got.value is None
    assert got.reason == unreadable
    assert got.kind == "non_json"
    assert got.reason != "events_incomplete"
    assert len(runner.calls) == 1


@REST_READS
def test_rest_repeated_id_across_pages_is_incomplete__fr005_fr006_fr009(
    fake_runner, read, argv_for, item, unreadable, incomplete
) -> None:
    pages = [full_page(item, 1), [item(100)]]
    runner = fake_runner(page_script(argv_for, pages))
    got = read(runner, github.CallBudget(), 42, timeout, repo=github.REPO)
    assert got.value is None
    assert (got.reason, got.kind) == (incomplete, "incomplete")
    assert [call[0] for call in runner.calls] == page_argvs(argv_for, 2)


@REST_READS
def test_rest_repeated_id_inside_one_page_is_incomplete__fr005_fr006_fr009(
    fake_runner, read, argv_for, item, unreadable, incomplete
) -> None:
    runner = fake_runner(page_script(argv_for, [[item(1), item(2), item(1)]]))
    got = read(runner, github.CallBudget(), 42, timeout, repo=github.REPO)
    assert got.value is None
    assert (got.reason, got.kind) == (incomplete, "incomplete")


@REST_READS
def test_rest_page_cap_never_fetches_a_sixth_page__fr005_fr006_fr009(
    fake_runner, read, argv_for, item, unreadable, incomplete
) -> None:
    pages = [full_page(item, page) for page in range(1, 6)]
    runner = fake_runner(page_script(argv_for, pages))
    budget = github.CallBudget()
    got = read(runner, budget, 42, timeout, repo=github.REPO)
    assert got.value is None
    assert (got.reason, got.kind) == (incomplete, "incomplete")
    assert [call[0] for call in runner.calls] == page_argvs(argv_for, 5)
    assert budget.calls == 5
    assert github.PAGE_CAP == 5


@REST_READS
def test_rest_refused_budget_mid_paging_makes_no_further_call__nfr009(
    fake_runner, read, argv_for, item, unreadable, incomplete
) -> None:
    runner = fake_runner(page_script(argv_for, [full_page(item, 1)]))
    budget = github.CallBudget()
    for _ in range(github.CALL_CAP - github.RESERVED_CALLS - 1):
        assert budget.spend()
    got = read(runner, budget, 42, timeout, repo=github.REPO)
    assert got.value is None
    assert (got.reason, got.kind) == ("budget_exhausted", "budget_exhausted")
    assert [call[0] for call in runner.calls] == page_argvs(argv_for, 1)
    assert budget.calls == github.CALL_CAP - github.RESERVED_CALLS


@REST_READS
def test_rest_timeout_for_none_makes_no_runner_call__fr029_nfr008(
    fake_runner, read, argv_for, item, unreadable, incomplete
) -> None:
    runner = fake_runner()
    budget = github.CallBudget()
    got = read(runner, budget, 42, lambda: None, repo=github.REPO)
    assert got.value is None
    assert (got.reason, got.kind) == ("budget_exhausted", "budget_exhausted")
    assert runner.calls == []
    assert budget.calls == 0


@REST_READS
def test_rest_timeout_for_none_before_page_2_stops_paging__fr029_nfr008(
    fake_runner, read, argv_for, item, unreadable, incomplete
) -> None:
    runner = fake_runner(page_script(argv_for, [full_page(item, 1)]))
    budget = github.CallBudget()
    allowed = iter([30.0])
    got = read(runner, budget, 42, lambda: next(allowed, None), repo=github.REPO)
    assert got.value is None
    assert got.reason == "budget_exhausted"
    assert [call[0] for call in runner.calls] == page_argvs(argv_for, 1)
    assert budget.calls == 1


def test_events_reserved_flag_spends_the_reserved_calls__nfr009(fake_runner) -> None:
    """G3' may use the last 3 calls; the ordinary G3 may not."""
    argv = tuple(github.argv_events(42, 1, repo=github.REPO))
    runner = fake_runner({argv: ok([event_item(1)], argv)})
    budget = github.CallBudget()
    for _ in range(github.CALL_CAP - github.RESERVED_CALLS):
        assert budget.spend()
    refused = github.events(runner, budget, 42, timeout, repo=github.REPO)
    assert refused.reason == "budget_exhausted"
    assert runner.calls == []
    allowed = github.events(
        runner, budget, 42, timeout, reserved=True, repo=github.REPO
    )
    assert allowed.reason is None
    assert len(allowed.value) == 1
    assert budget.calls == github.CALL_CAP - github.RESERVED_CALLS + 1


# --- DF-18 null rules ------------------------------------------------------------


def read_events(fake_runner, items: list[dict]):
    """Run G3 over one scripted page of ``items``."""
    runner = fake_runner(page_script(github.argv_events, [items]))
    return github.events(runner, github.CallBudget(), 42, timeout, repo=github.REPO)


def read_markers(fake_runner, items: list[dict]):
    """Run G4 over one scripted page of ``items``."""
    runner = fake_runner(page_script(github.argv_comments, [items]))
    return github.marker_comments(
        runner, github.CallBudget(), 42, timeout, repo=github.REPO
    )


def test_renamed_event_with_null_label_and_actor_parses__df18_fr005_fr006(
    fake_runner,
) -> None:
    renamed = event_item(
        5,
        "renamed",
        label=None,
        actor_id=None,
        actor_login=None,
        actor_type=None,
    )
    got = read_events(fake_runner, [renamed, event_item(6)])
    assert got.reason is None
    assert got.value[0] == LabelEvent(5, "renamed", None, None, None, None, STAMPED)
    assert got.value[1].event == "labeled"
    assert got.value[1].label == "sc:issue"


@pytest.mark.parametrize("event", ["labeled", "unlabeled"])
@pytest.mark.parametrize("field", ["label", "actor_id", "actor_login", "actor_type"])
def test_labeled_event_with_a_null_predicate_field_is_unreadable__df18_fr005_fr006(
    fake_runner, event: str, field: str
) -> None:
    got = read_events(fake_runner, [event_item(5, event, **{field: None})])
    assert got.value is None
    assert (got.reason, got.kind) == ("events_unreadable", "non_json")


@pytest.mark.parametrize("field", ["event", "created_at"])
def test_any_event_with_a_null_core_field_is_unreadable__df18_fr005_fr006(
    fake_runner, field: str
) -> None:
    got = read_events(fake_runner, [{**event_item(5, "renamed"), field: None}])
    assert got.value is None
    assert got.reason == "events_unreadable"


def test_event_with_a_bad_time_is_unreadable__df18_fr005_fr006(fake_runner) -> None:
    got = read_events(fake_runner, [event_item(5, created_at="yesterday")])
    assert (got.value, got.reason) == (None, "events_unreadable")


@pytest.mark.parametrize("bad", [True, 0, -3, "7", 1.0, None])
def test_event_with_a_bool_or_non_positive_id_is_unreadable__df18_fr005_fr006(
    fake_runner, bad: object
) -> None:
    got = read_events(fake_runner, [event_item(bad)])  # type: ignore[arg-type]
    assert (got.value, got.reason) == (None, "events_unreadable")


@pytest.mark.parametrize("bad", [True, 0, -3, "7", 1.0, None])
def test_marker_with_a_bool_or_non_positive_id_is_unreadable__df18_fr009(
    fake_runner, bad: object
) -> None:
    got = read_markers(fake_runner, [marker_item(bad)])  # type: ignore[arg-type]
    assert (got.value, got.reason) == (None, "marker_unreadable")


def test_marker_with_a_null_login_parses_as_not_own__df18_fr009(fake_runner) -> None:
    got = read_markers(
        fake_runner, [marker_item(1, login=None, marker=True), marker_item(2)]
    )
    assert got.reason is None
    assert got.value == (MarkerEvidence(2, "owner-login", STAMPED, STAMPED, False),)


def test_marker_read_keeps_the_marker_flag__fr009(fake_runner) -> None:
    got = read_markers(fake_runner, [marker_item(3, marker=True)])
    assert got.value == (MarkerEvidence(3, "owner-login", STAMPED, STAMPED, True),)


@pytest.mark.parametrize("field", ["marker", "created_at", "updated_at"])
def test_marker_with_a_null_required_field_is_unreadable__df18_fr009(
    fake_runner, field: str
) -> None:
    got = read_markers(fake_runner, [marker_item(1, **{field: None})])
    assert got.value is None
    assert (got.reason, got.kind) == ("marker_unreadable", "non_json")


@pytest.mark.parametrize("reply", ["{}", '"text"', "null", "7"])
def test_rest_reply_that_is_not_an_array_is_unreadable__df19(
    fake_runner, reply: str
) -> None:
    for argv_for, read, reason in (
        (github.argv_events, github.events, "events_unreadable"),
        (github.argv_comments, github.marker_comments, "marker_unreadable"),
    ):
        argv = tuple(argv_for(42, 1, repo=github.REPO))
        runner = fake_runner({argv: result(stdout=reply, argv=argv)})
        got = read(runner, github.CallBudget(), 42, timeout, repo=github.REPO)
        assert (got.value, got.reason) == (None, reason)


# --- GraphQL paging, G5 and G6 (design line 575, DF-19) ----------------------------


# [UNVERIFIED, assumed shape] The helpers ``gql``, ``comment_node`` and
# ``item_node`` and the inline ``errors`` bodies below build GraphQL replies in
# the shape of design 837 / 838 (G5, G6, error ``type`` names). The captured-shape
# twins are ``graphql_edits.json``, ``graphql_project_items.json`` and the
# ``gh_graphql_*.json`` fixtures, which part C reads. FU-1 replaces them all.


def gql(connection: str, nodes: list, more: bool, cursor: object, **issue: object):
    """A GraphQL reply body: ``issue`` fields plus one paged connection."""
    page_info = {"hasNextPage": more, "endCursor": cursor}
    issue[connection] = {"nodes": nodes, "pageInfo": page_info}
    return {"data": {"repository": {"issue": issue}}}


def comment_node(i: int, **over: object) -> dict:
    """One G5 comment node; ``over`` replaces fields."""
    node: dict = {
        "databaseId": i,
        "author": {"login": "owner-login"},
        "createdAt": STAMP,
        "lastEditedAt": None,
    }
    node.update(over)
    return node


def item_node(i: int = 0, **over: object) -> dict:
    """One G6 Project item node (``i`` only fits the shared node signature)."""
    node: dict = {
        "isArchived": False,
        "project": {"id": "PVT_1"},
        "status": {"name": "Research", "createdAt": STAMP, "updatedAt": STAMP},
        "pipeline": None,
    }
    node.update(over)
    return node


def edits_page(nodes: list, more: bool = False, cursor: object = None, **issue):
    """A G5 reply; the issue times are set unless ``issue`` replaces them."""
    fields = {"createdAt": STAMP, "lastEditedAt": None, **issue}
    return gql("comments", nodes, more, cursor, **fields)


def project_page(nodes: list, more: bool = False, cursor: object = None, **issue):
    """A G6 reply."""
    return gql("projectItems", nodes, more, cursor, **issue)


def cursor_script(argv_for, replies: list) -> dict:
    """Script reply ``k`` to the call after cursor ``c{k}`` (the first has none)."""
    script = {}
    for k, reply in enumerate(replies):
        argv = tuple(argv_for(42, None if k == 0 else f"c{k}", repo=github.REPO))
        script[argv] = ok(reply, argv)
    return script


GQL_READS = pytest.mark.parametrize(
    "read, argv_for, page, node, unreadable",
    [
        (github.edits, github.argv_edits, edits_page, comment_node, "edits_unreadable"),
        (
            github.project_items,
            github.argv_project_items,
            project_page,
            item_node,
            "project_unreadable",
        ),
    ],
    ids=["edits", "project"],
)


def test_edits_has_next_page_then_false_reads_both_pages__fr005_fr006(
    fake_runner,
) -> None:
    replies = [
        edits_page([comment_node(1), comment_node(2)], True, "c1"),
        edits_page([comment_node(3, lastEditedAt=STAMP, author=None)], False, "c2"),
    ]
    runner = fake_runner(cursor_script(github.argv_edits, replies))
    budget = github.CallBudget()
    got = github.edits(runner, budget, 42, timeout, repo=github.REPO)
    assert (got.reason, got.kind) == (None, "ok")
    assert got.value == EditEvidence(
        STAMPED,
        None,
        (
            CommentEdit(1, "owner-login", STAMPED, None),
            CommentEdit(2, "owner-login", STAMPED, None),
            CommentEdit(3, None, STAMPED, STAMPED),
        ),
    )
    assert [c[0] for c in runner.calls] == [
        tuple(github.argv_edits(42, repo=github.REPO)),
        tuple(github.argv_edits(42, "c1", repo=github.REPO)),
    ]
    assert budget.calls == 2


def test_project_items_has_next_page_then_false_reads_both_pages__fr007(
    fake_runner,
) -> None:
    replies = [
        project_page([item_node()], True, "c1"),
        project_page([item_node(status=None, isArchived=True)], False, None),
    ]
    runner = fake_runner(cursor_script(github.argv_project_items, replies))
    got = github.project_items(
        runner, github.CallBudget(), 42, timeout, repo=github.REPO
    )
    assert (got.reason, got.kind) == (None, "ok")
    assert got.value == (
        ProjectItem(False, "PVT_1", "Research", None),
        ProjectItem(True, "PVT_1", None),
    )
    assert [c[0] for c in runner.calls] == [
        tuple(github.argv_project_items(42, repo=github.REPO)),
        tuple(github.argv_project_items(42, "c1", repo=github.REPO)),
    ]


@GQL_READS
def test_graphql_repeated_end_cursor_is_incomplete__df19(
    fake_runner, read, argv_for, page, node, unreadable
) -> None:
    replies = [page([node(1)], True, "c1"), page([node(2)], True, "c1")]
    runner = fake_runner(cursor_script(argv_for, replies))
    got = read(runner, github.CallBudget(), 42, timeout, repo=github.REPO)
    assert got.value is None
    assert (got.reason, got.kind) == (unreadable, "incomplete")
    assert len(runner.calls) == 2


@GQL_READS
@pytest.mark.parametrize("cursor", ["", None])
def test_graphql_empty_cursor_with_has_next_page_is_incomplete__df19(
    fake_runner, read, argv_for, page, node, unreadable, cursor: object
) -> None:
    runner = fake_runner(cursor_script(argv_for, [page([node(1)], True, cursor)]))
    got = read(runner, github.CallBudget(), 42, timeout, repo=github.REPO)
    assert got.value is None
    assert (got.reason, got.kind) == (unreadable, "incomplete")
    assert len(runner.calls) == 1


@GQL_READS
def test_graphql_page_cap_never_fetches_a_sixth_page__df19(
    fake_runner, read, argv_for, page, node, unreadable
) -> None:
    replies = [page([node(k + 1)], True, f"c{k + 1}") for k in range(5)]
    runner = fake_runner(cursor_script(argv_for, replies))
    budget = github.CallBudget()
    got = read(runner, budget, 42, timeout, repo=github.REPO)
    assert got.value is None
    assert (got.reason, got.kind) == (unreadable, "incomplete")
    assert len(runner.calls) == 5
    assert tuple(argv_for(42, "c5", repo=github.REPO)) not in [
        c[0] for c in runner.calls
    ]
    assert budget.calls == 5


@GQL_READS
def test_graphql_101_nodes_in_one_page_is_unreadable__df19(
    fake_runner, read, argv_for, page, node, unreadable
) -> None:
    replies = [page([node(i) for i in range(1, 102)])]
    runner = fake_runner(cursor_script(argv_for, replies))
    got = read(runner, github.CallBudget(), 42, timeout, repo=github.REPO)
    assert got.value is None
    assert (got.reason, got.kind) == (unreadable, "non_json")


@GQL_READS
def test_graphql_100_nodes_in_one_page_is_complete__df19(
    fake_runner, read, argv_for, page, node, unreadable
) -> None:
    replies = [page([node(i) for i in range(1, 101)])]
    runner = fake_runner(cursor_script(argv_for, replies))
    got = read(runner, github.CallBudget(), 42, timeout, repo=github.REPO)
    assert got.reason is None
    assert len(runner.calls) == 1


@GQL_READS
def test_graphql_errors_list_is_unreadable_even_with_data__df02(
    fake_runner, read, argv_for, page, node, unreadable
) -> None:
    body = {**page([node(1)]), "errors": [{"type": "SOMETHING_ELSE", "message": "x"}]}
    runner = fake_runner(cursor_script(argv_for, [body]))
    got = read(runner, github.CallBudget(), 42, timeout, repo=github.REPO)
    assert got.value is None
    assert (got.reason, got.kind) == (unreadable, "failed")


@GQL_READS
def test_graphql_scope_error_with_exit_zero_surfaces_as_scope_missing__df02(
    fake_runner, read, argv_for, page, node, unreadable
) -> None:
    body = {"data": None, "errors": [{"type": "INSUFFICIENT_SCOPES", "message": "x"}]}
    runner = fake_runner(cursor_script(argv_for, [body]))
    got = read(runner, github.CallBudget(), 42, timeout, repo=github.REPO)
    assert got.value is None
    assert (got.reason, got.kind) == (unreadable, "scope_missing")


@GQL_READS
def test_graphql_scope_missing_reply_surfaces_as_the_reply_kind__df02(
    fake_runner, read, argv_for, page, node, unreadable
) -> None:
    payload = load("gh_graphql_insufficient_scopes.json")["payload"]
    argv = tuple(argv_for(42, None, repo=github.REPO))
    runner = fake_runner(
        {argv: fail("gh: exit status 1", stdout=json.dumps(payload), argv=argv)}
    )
    got = read(runner, github.CallBudget(), 42, timeout, repo=github.REPO)
    assert got.value is None
    assert (got.reason, got.kind) == (unreadable, "scope_missing")


@GQL_READS
@pytest.mark.parametrize("more", [None, "true", 1])
def test_graphql_non_bool_has_next_page_is_unreadable__df19(
    fake_runner, read, argv_for, page, node, unreadable, more: object
) -> None:
    runner = fake_runner(cursor_script(argv_for, [page([node(1)], more, "c1")]))
    got = read(runner, github.CallBudget(), 42, timeout, repo=github.REPO)
    assert (got.value, got.reason) == (None, unreadable)


@GQL_READS
@pytest.mark.parametrize("body", [[], "text", {"data": None}, {"data": {}}])
def test_graphql_reply_of_the_wrong_shape_is_unreadable__df19(
    fake_runner, read, argv_for, page, node, unreadable, body: object
) -> None:
    runner = fake_runner(cursor_script(argv_for, [body]))
    got = read(runner, github.CallBudget(), 42, timeout, repo=github.REPO)
    assert (got.value, got.reason, got.kind) == (None, unreadable, "non_json")


def test_edits_null_created_at_is_unreadable__df18_fr005_fr006(fake_runner) -> None:
    replies = [edits_page([comment_node(1)], createdAt=None)]
    runner = fake_runner(cursor_script(github.argv_edits, replies))
    got = github.edits(runner, github.CallBudget(), 42, timeout, repo=github.REPO)
    assert (got.value, got.reason) == (None, "edits_unreadable")


@pytest.mark.parametrize("field", ["createdAt", "databaseId"])
def test_edits_comment_with_a_null_field_is_unreadable__df18_fr005_fr006(
    fake_runner, field: str
) -> None:
    replies = [edits_page([comment_node(1, **{field: None})])]
    runner = fake_runner(cursor_script(github.argv_edits, replies))
    got = github.edits(runner, github.CallBudget(), 42, timeout, repo=github.REPO)
    assert (got.value, got.reason) == (None, "edits_unreadable")


@pytest.mark.parametrize(
    "over",
    [{"isArchived": None}, {"isArchived": "no"}, {"project": None}, {"project": {}}],
)
def test_project_item_with_a_null_field_is_unreadable__df18_fr007(
    fake_runner, over: dict
) -> None:
    replies = [project_page([item_node(**over)])]
    runner = fake_runner(cursor_script(github.argv_project_items, replies))
    got = github.project_items(
        runner, github.CallBudget(), 42, timeout, repo=github.REPO
    )
    assert (got.value, got.reason) == (None, "project_unreadable")


def test_project_items_reserved_flag_spends_the_reserved_calls__nfr009(
    fake_runner,
) -> None:
    runner = fake_runner(cursor_script(github.argv_project_items, [project_page([])]))
    budget = github.CallBudget()
    for _ in range(github.CALL_CAP - github.RESERVED_CALLS):
        assert budget.spend()
    refused = github.project_items(runner, budget, 42, timeout, repo=github.REPO)
    assert refused.reason == "budget_exhausted"
    assert runner.calls == []
    allowed = github.project_items(
        runner, budget, 42, timeout, reserved=True, repo=github.REPO
    )
    assert (allowed.reason, allowed.value) == (None, ())


@GQL_READS
def test_graphql_timeout_for_none_makes_no_runner_call__fr029_nfr008(
    fake_runner, read, argv_for, page, node, unreadable
) -> None:
    runner = fake_runner()
    budget = github.CallBudget()
    got = read(runner, budget, 42, lambda: None, repo=github.REPO)
    assert got.value is None
    assert (got.reason, got.kind) == ("budget_exhausted", "budget_exhausted")
    assert runner.calls == []
    assert budget.calls == 0


# --- discovery, G2 (FR-003, FR-004) ------------------------------------------------


def discovered(number: object) -> dict:
    """One G2 element.

    [UNVERIFIED, assumed shape] design 834; twin: ``gh_issue_list.json``.
    """
    return {
        "number": number,
        "labels": [{"name": "sc:issue"}],
        "assignees": [{"login": "owner-login"}],
        "state": "OPEN",
    }


def read_discovery(fake_runner, items: list):
    """Run G2 over a scripted reply of ``items``."""
    argv = tuple(github.argv_discover("sc:issue", "owner-login", repo=github.REPO))
    runner = fake_runner({argv: ok(items, argv)})
    got = github.discover(runner, "sc:issue", "owner-login", timeout, repo=github.REPO)
    assert runner.calls == [(argv, None)]
    return got


def test_discover_99_valid_results_are_all_read__ac2_fr003_fr004(fake_runner) -> None:
    got = read_discovery(fake_runner, [discovered(n) for n in range(1, 100)])
    assert (got.reason, got.kind) == (None, "ok")
    assert len(got.value) == 99
    assert got.value[0] == DiscoveredIssue(1, ("sc:issue",), ("owner-login",), "OPEN")


@pytest.mark.parametrize("count", [100, 101])
def test_discover_100_or_more_results_are_truncated__ac2_fr004(
    fake_runner, count: int
) -> None:
    got = read_discovery(fake_runner, [discovered(n) for n in range(1, count + 1)])
    assert got.value is None
    assert (got.reason, got.kind) == ("truncated", "truncated")


def test_discover_repeated_number_is_a_duplicate__ac2_fr004(fake_runner) -> None:
    got = read_discovery(fake_runner, [discovered(4), discovered(5), discovered(4)])
    assert got.value is None
    assert (got.reason, got.kind) == ("discovery_duplicate",) * 2


@pytest.mark.parametrize("bad", [True, 7.0, "7", 0, 10**9, -1, None])
def test_discover_element_with_a_bad_number_is_non_json__ac2_fr003(
    fake_runner, bad: object
) -> None:
    got = read_discovery(fake_runner, [discovered(1), discovered(bad)])
    assert got.value is None
    assert (got.reason, got.kind) == ("gh_non_json", "non_json")


def test_discover_empty_list_is_an_empty_read__fr003(fake_runner) -> None:
    got = read_discovery(fake_runner, [])
    assert (got.reason, got.value) == (None, ())


@pytest.mark.parametrize("reply", ["{}", "null", '"x"', "[7]", '[{"number": 3}]'])
def test_discover_reply_of_the_wrong_shape_is_non_json__fr003(
    fake_runner, reply: str
) -> None:
    argv = tuple(github.argv_discover("sc:issue", "owner-login", repo=github.REPO))
    runner = fake_runner({argv: result(stdout=reply, argv=argv)})
    got = github.discover(runner, "sc:issue", "owner-login", timeout, repo=github.REPO)
    assert (got.value, got.reason, got.kind) == (None, "gh_non_json", "non_json")


def test_discover_timeout_for_none_makes_no_runner_call__fr029_nfr008(
    fake_runner,
) -> None:
    runner = fake_runner()
    got = github.discover(
        runner, "sc:issue", "owner-login", lambda: None, repo=github.REPO
    )
    assert got.value is None
    assert (got.reason, got.kind) == ("gh_timeout", "timeout")
    assert runner.calls == []


def test_user_timeout_for_none_makes_no_runner_call__fr029_nfr008(fake_runner) -> None:
    runner = fake_runner()
    got = github.user(runner, lambda: None)
    assert got.value is None
    assert (got.reason, got.kind) == ("gh_timeout", "timeout")
    assert runner.calls == []


# --- CallBudget (NFR-009) -----------------------------------------------------------


def test_call_budget_allows_30_ordinary_calls_and_refuses_the_31st__nfr009() -> None:
    budget = github.CallBudget()
    assert all(budget.spend() for _ in range(30))
    assert budget.spend() is False
    assert budget.calls == 30
    assert budget.total == 30


def test_call_budget_allows_5_reserved_calls_up_to_35__nfr009() -> None:
    budget = github.CallBudget()
    for _ in range(30):
        assert budget.spend()
    assert [budget.spend(reserved=True) for _ in range(6)] == [True] * 5 + [False]
    assert budget.calls == 35
    assert budget.spend() is False
    assert github.CALL_CAP == 35
    assert github.RESERVED_CALLS == 5


def test_call_budget_reserved_calls_may_come_first__nfr009() -> None:
    budget = github.CallBudget()
    assert budget.spend(reserved=True)
    assert budget.calls == 1
    assert sum(budget.spend() for _ in range(40)) == 29


def test_call_budget_shared_calls_count_in_total_not_against_the_cap__nfr009() -> None:
    budget = github.CallBudget()
    budget.spend_shared()
    budget.spend_shared()
    assert (budget.calls, budget.shared_calls, budget.total) == (0, 2, 2)
    assert all(budget.spend() for _ in range(30))
    assert budget.spend() is False
    assert all(budget.spend(reserved=True) for _ in range(5))
    assert (budget.calls, budget.shared_calls, budget.total) == (35, 2, 37)


# ==============================================================================
# Part C: Gate A fix cycle 1. Fixture-driven reads (A-1, A-3), failure mapping of
# every read (A-10, A-11, A-12), G7 (A-9), per-call timeouts (A-17), CRLF headers
# (A-18), missing-key edits (A-6) and hostile argv values (A-8).
# ==============================================================================


def utc(*parts: int) -> datetime:
    """An aware UTC time from year, month, day, hour, minute, second."""
    return datetime(*parts, tzinfo=timezone.utc)


# --- A-1: the five replies that only fixtures described --------------------------


def test_discover_reads_the_gh_issue_list_fixture__fr003(fake_runner) -> None:
    got = read_discovery(fake_runner, load("gh_issue_list.json")["payload"])
    assert (got.reason, got.kind) == (None, "ok")
    assert got.value == (
        DiscoveredIssue(
            101,
            ("issue-watch:trigger", "issue-watch:approved"),
            ("owner-login",),
            "OPEN",
        ),
        DiscoveredIssue(102, ("issue-watch:trigger",), ("owner-login",), "OPEN"),
    )


def test_events_reads_the_rest_events_fixture__fr005_fr006(fake_runner) -> None:
    got = read_events(fake_runner, load("rest_events_page.json")["payload"])
    assert got.reason is None
    assert got.value == (
        LabelEvent(
            1001,
            "labeled",
            "trigger-label",
            2001,
            "issue-author",
            "User",
            utc(2026, 1, 1, 0, 0, 0),
        ),
        LabelEvent(
            1002,
            "labeled",
            "approval-label",
            2002,
            "allowed-approver",
            "User",
            utc(2026, 1, 1, 0, 5, 0),
        ),
        LabelEvent(
            1003,
            "unlabeled",
            "approval-label",
            2002,
            "allowed-approver",
            "User",
            utc(2026, 1, 1, 0, 10, 0),
        ),
        LabelEvent(1004, "renamed", None, None, None, None, utc(2026, 1, 1, 0, 15, 0)),
    )
    # The fixture's approval is unlabeled again, so the predicate must refuse it.
    verdict = approval_of(
        got.value,
        labels_now=("trigger-label", "approval-label"),
        trigger_label="trigger-label",
        approval_label="approval-label",
        snapshot=ApproverSnapshot.static({2002}),
        store_created_at=utc(2025, 12, 31, 0, 0, 0),
    )
    assert (verdict.approved, verdict.reason) == (False, "not_approved")


def test_marker_comments_reads_the_rest_comments_fixture__fr009(fake_runner) -> None:
    got = read_markers(fake_runner, load("rest_comments_marker.json")["payload"])
    assert got.reason is None
    # Comment 3003 has a null login and is dropped (DF-18).
    assert got.value == (
        MarkerEvidence(
            3001,
            "watcher-bot",
            utc(2026, 1, 1, 1, 0, 0),
            utc(2026, 1, 1, 1, 0, 0),
            True,
        ),
        MarkerEvidence(
            3002,
            "other-user",
            utc(2026, 1, 1, 1, 5, 0),
            utc(2026, 1, 1, 1, 5, 0),
            False,
        ),
    )


def test_edits_reads_the_graphql_edits_fixture__fr005(fake_runner) -> None:
    payload = load("graphql_edits.json")["payload"]
    argv = tuple(github.argv_edits(42, repo=github.REPO))
    runner = fake_runner({argv: ok(payload, argv)})
    got = github.edits(runner, github.CallBudget(), 42, timeout, repo=github.REPO)
    assert (got.reason, got.kind) == (None, "ok")
    assert got.value == EditEvidence(
        utc(2026, 1, 1, 0, 0, 0),
        None,
        (
            CommentEdit(1001, "test-user", utc(2026, 1, 1, 0, 10, 0), None),
            CommentEdit(
                1002, None, utc(2026, 1, 1, 0, 20, 0), utc(2026, 1, 1, 0, 30, 0)
            ),
        ),
    )


def test_project_items_reads_the_graphql_project_fixture__fr007(fake_runner) -> None:
    payload = load("graphql_project_items.json")["payload"]
    argv = tuple(github.argv_project_items(42, repo=github.REPO))
    runner = fake_runner({argv: ok(payload, argv)})
    got = github.project_items(
        runner, github.CallBudget(), 42, timeout, repo=github.REPO
    )
    assert (got.reason, got.kind) == (None, "ok")
    assert got.value == (
        ProjectItem(
            False,
            "PVT_test_project_0001",
            "Research",
            "Worktree",
        ),
    )
    assert re.fullmatch(r"PVT_[A-Za-z0-9_-]{1,64}", got.value[0].project_id)


def test_project_item_with_a_pipeline_value_keeps_its_name(
    fake_runner,
) -> None:
    replies = [project_page([item_node(pipeline={"name": "Full Submit"})])]
    runner = fake_runner(cursor_script(github.argv_project_items, replies))
    got = github.project_items(
        runner, github.CallBudget(), 42, timeout, repo=github.REPO
    )
    (only,) = got.value
    assert only.pipeline_name == "Full Submit"


def test_project_item_with_a_null_pipeline_is_none_not_an_error__r34(
    fake_runner,
) -> None:
    replies = [project_page([item_node(pipeline=None)])]
    runner = fake_runner(cursor_script(github.argv_project_items, replies))
    got = github.project_items(
        runner, github.CallBudget(), 42, timeout, repo=github.REPO
    )
    assert got.reason is None
    (only,) = got.value
    assert only.pipeline_name is None


# --- G8: the Approved issue field events (R35) ---------------------------------


def field_node(kind: str = "IssueFieldAddedEvent", **over: object) -> dict:
    """One G8 node; the shape was read from a live issue on 2026-11-19."""
    node: dict = {
        "__typename": kind,
        "createdAt": STAMP,
        "actor": {"__typename": "User", "login": "ironbelly", "databaseId": 7361222},
        "issueField": {"name": "Approved"},
    }
    if kind == "IssueFieldAddedEvent":
        node["value"] = "Yes"
    elif kind == "IssueFieldChangedEvent":
        node["newValue"] = "Yes"
    node.update(over)
    return node


def field_page(nodes: list, more: bool = False, cursor: object = None):
    return gql("timelineItems", nodes, more, cursor)


def read_field_events(fake_runner, replies: list):
    runner = fake_runner(cursor_script(github.argv_approval_events, replies))
    return github.approval_events(
        runner, github.CallBudget(), 42, timeout, repo=github.REPO
    )


def test_approval_events_added_yes_by_a_user_is_a_labeled_event__r35(fake_runner):
    got = read_field_events(fake_runner, [field_page([field_node()])])
    assert (got.reason, got.kind) == (None, "ok")
    (event,) = got.value
    assert (event.event, event.label, event.actor_id, event.actor_type) == (
        "labeled",
        "issue-field:Approved",
        7361222,
        "User",
    )
    assert (event.actor_login, event.created_at) == ("ironbelly", STAMPED)
    assert event.id == int(STAMPED.timestamp())


def test_approval_events_changed_and_removed_follow_the_value__r35(fake_runner):
    nodes = [
        field_node("IssueFieldChangedEvent"),
        field_node("IssueFieldChangedEvent", newValue="No"),
        field_node("IssueFieldRemovedEvent"),
    ]
    got = read_field_events(fake_runner, [field_page(nodes)])
    assert [e.event for e in got.value] == ["labeled", "unlabeled", "unlabeled"]


def test_approval_events_ignore_other_fields_and_keep_a_bot_with_id_zero__r35(
    fake_runner,
):
    nodes = [
        field_node(issueField={"name": "Complexity"}, value="Simple"),
        field_node(issueField={}),
        field_node(actor={"__typename": "Bot", "login": "app[bot]"}),
        field_node(actor=None),
    ]
    got = read_field_events(fake_runner, [field_page(nodes)])
    assert [(e.actor_id, e.actor_type) for e in got.value] == [(0, "Bot"), (0, None)]


@pytest.mark.parametrize(
    "over",
    [
        {"createdAt": None},
        {"createdAt": "x"},
        {"__typename": "Surprise"},
        {"value": None, "__typename": "IssueFieldAddedEvent", "actor": 5},
    ],
)
def test_approval_events_malformed_node_is_unreadable__r35(fake_runner, over):
    got = read_field_events(fake_runner, [field_page([field_node(**over)])])
    assert (got.value, got.reason) == (None, "events_unreadable")


def test_approval_events_missing_actor_key_is_unreadable__r35(fake_runner):
    node = field_node()
    del node["actor"]
    got = read_field_events(fake_runner, [field_page([node])])
    assert (got.value, got.reason) == (None, "events_unreadable")


def test_approval_events_repeated_end_cursor_is_incomplete__r35(fake_runner):
    replies = [
        field_page([field_node()], True, "c1"),
        field_page([field_node()], True, "c1"),
    ]
    got = read_field_events(fake_runner, replies)
    assert (got.value, got.reason) == (None, "events_unreadable")


def test_approval_events_read_the_recorded_shape_fixture__r35(fake_runner):
    payload = load("graphql_issue_field_events.json")["payload"]
    argv = tuple(github.argv_approval_events(42, repo=github.REPO))
    runner = fake_runner({argv: ok(payload, argv)})
    got = github.approval_events(
        runner, github.CallBudget(), 42, timeout, repo=github.REPO
    )
    assert [(e.event, e.actor_id) for e in got.value] == [("labeled", 7361222)]


# --- G9: the Project Status change events (issue 891) --------------------------


def status_node(**over: object) -> dict:
    """One G9 node; the shape was read from a live issue on 2026-11-30."""
    node: dict = {
        "__typename": "ProjectV2ItemStatusChangedEvent",
        "createdAt": STAMP,
        "previousStatus": "In review",
        "status": "Implement",
        "wasAutomated": False,
        "actor": {"__typename": "User", "login": "ironbelly", "databaseId": 7361222},
        "project": {"id": "PVT_test_project_0001"},
    }
    node.update(over)
    return node


def status_page(nodes: list, more: bool = False, cursor: object = None):
    return gql("timelineItems", nodes, more, cursor)


def read_status_events(fake_runner, replies: list):
    runner = fake_runner(cursor_script(github.argv_status_events, replies))
    return github.status_events(
        runner, github.CallBudget(), 42, timeout, repo=github.REPO
    )


def test_status_events_argv_is_the_graphql_form_with_the_repo_variables__i891() -> None:
    argv = github.argv_status_events(42, repo=github.REPO)
    assert argv == github._argv_graphql(
        github.STATUS_EVENTS_QUERY, 42, None, repo=github.REPO
    )
    assert argv[:3] == ["gh", "api", "graphql"]
    assert f"query={github.STATUS_EVENTS_QUERY}" in argv
    assert all(
        v in argv for v in ("owner=IronbellyOrg", "name=IronClaude", "number=42")
    )
    assert "PROJECT_V2_ITEM_STATUS_CHANGED_EVENT" in github.STATUS_EVENTS_QUERY
    # the event-level __typename is what the parser's type check reads (M-01)
    assert "nodes {\n          __typename" in github.STATUS_EVENTS_QUERY
    assert github.argv_status_events(42, "Y3Vyc29yOjE=", repo=github.REPO) != argv


def test_status_events_a_user_actor_keeps_its_database_id__i891(fake_runner):
    got = read_status_events(fake_runner, [status_page([status_node()])])
    assert (got.reason, got.kind) == (None, "ok")
    (event,) = got.value
    assert event == StatusEvent(
        created_at=STAMPED,
        status="Implement",
        previous_status="In review",
        automated=False,
        actor_id=7361222,
        actor_type="User",
        actor_login="ironbelly",
        project_id="PVT_test_project_0001",
    )


def test_status_events_bot_null_actor_null_project_and_null_previous__i891(
    fake_runner,
):
    nodes = [
        status_node(actor={"__typename": "Bot", "login": "github-project-automation"}),
        status_node(actor=None),
        status_node(project=None, previousStatus=None, wasAutomated=True),
    ]
    got = read_status_events(fake_runner, [status_page(nodes)])
    bot, deleted, odd = got.value
    assert (bot.actor_id, bot.actor_type, bot.actor_login) == (
        0,
        "Bot",
        "github-project-automation",
    )
    assert (deleted.actor_id, deleted.actor_type, deleted.actor_login) == (
        0,
        None,
        None,
    )
    assert (odd.project_id, odd.previous_status, odd.automated) == (None, "", True)


def test_status_events_page_through_a_cursor__i891(fake_runner):
    replies = [
        status_page([status_node(status="Plan")], True, "c1"),
        status_page([status_node(status="Implement")]),
    ]
    got = read_status_events(fake_runner, replies)
    assert [e.status for e in got.value] == ["Plan", "Implement"]


@pytest.mark.parametrize(
    "over",
    [
        {"createdAt": None},
        {"createdAt": "x"},
        {"__typename": "Surprise"},
        {"__typename": None},
        {"wasAutomated": "false"},
        {"wasAutomated": None},
        {"status": None},
        {"actor": 5},
        {"actor": {"__typename": "User", "login": "x", "databaseId": True}},
        {"actor": {"__typename": "User", "login": "x", "databaseId": 0}},
        {"project": 5},
        {"project": {"id": None}},
    ],
)
def test_status_events_malformed_node_is_unreadable__i891(fake_runner, over):
    got = read_status_events(fake_runner, [status_page([status_node(**over)])])
    assert (got.value, got.reason) == (None, "events_unreadable")


@pytest.mark.parametrize(
    "key", ["createdAt", "previousStatus", "status", "wasAutomated", "actor", "project"]
)
def test_status_events_missing_key_is_unreadable__i891(fake_runner, key):
    node = status_node()
    del node[key]
    got = read_status_events(fake_runner, [status_page([node])])
    assert (got.value, got.reason) == (None, "events_unreadable")


def test_status_events_repeated_end_cursor_is_incomplete__i891(fake_runner):
    replies = [
        status_page([status_node()], True, "c1"),
        status_page([status_node()], True, "c1"),
    ]
    got = read_status_events(fake_runner, replies)
    assert (got.value, got.reason) == (None, "events_unreadable")


def test_status_events_failed_call_is_not_an_empty_tuple__i891(fake_runner) -> None:
    argv = tuple(github.argv_status_events(42, repo=github.REPO))
    runner = fake_runner({argv: result(returncode=1, stderr="boom", argv=argv)})
    got = github.status_events(
        runner, github.CallBudget(), 42, timeout, repo=github.REPO
    )
    assert got.value is None and got.reason == "events_unreadable"


def test_reread_projection_shows_an_approved_yes_field_as_the_pseudo_label__r35():
    """REREAD_JQ turns ``Approved`` = ``Yes`` into the pseudo label (jq is not run here)."""
    assert '"issue-field:Approved"' in github.REREAD_JQ
    assert '.issue_field_name == "Approved"' in github.REREAD_JQ
    assert '.single_select_option.name == "Yes"' in github.REREAD_JQ


# --- A-3: fixtures for the replies that had none ---------------------------------


def test_user_rate_limited_g1_fixture_carries_retry_after__fr028(fake_runner) -> None:
    fixture = load("gh_api_user_include_429.json")
    reply = result(
        stdout=fixture["raw"],
        stderr=fixture["stderr"],
        returncode=fixture["exit"],
        argv=G1_ARGV,
    )
    got = github.user(fake_runner({G1_ARGV: reply}), timeout)
    assert (got.value, got.reason, got.kind) == (None, "rate_limited", "rate_limited")
    assert got.retry_after_s == 120
    assert github.rate_limit_wait(reply, NOW) == (
        NOW + timedelta(seconds=120),
        "rate_limited",
    )


# --- A-10: failure mapping of the shared reads G1 and G2 --------------------------

SHARED_FAILURES = [
    pytest.param(result(timed_out=True), "gh_timeout", "timeout", id="timeout"),
    pytest.param(
        fail(load("gh_stderr_http_502.json")["stderr"]),
        "gh_timeout",
        "transient",
        id="5xx",
    ),
    pytest.param(result(stdout="not json"), "gh_non_json", "non_json", id="non-json"),
    pytest.param(
        fail(load("gh_stderr_rate_403.json")["stderr"]),
        "rate_limited",
        "rate_limited",
        id="rate-limited",
    ),
    pytest.param(
        fail(load("gh_stderr_scope_read_project.json")["stderr"]),
        "project_read_failed",
        "scope_missing",
        id="scope-missing",
    ),
    pytest.param(
        fail(load("gh_stderr_auth_401.json")["stderr"]),
        "gh_auth_failed",
        "auth_failed",
        id="auth-failed",
    ),
    pytest.param(
        fail("gh: something else went wrong"),
        "gh_auth_failed",
        "failed",
        id="other-failure",
    ),
    pytest.param(
        result(spawn_error="FileNotFoundError"),
        "gh_auth_failed",
        "failed",
        id="spawn-error",
    ),
]


@pytest.mark.parametrize("reply, reason, kind", SHARED_FAILURES)
def test_user_failure_mapping__fr002_fr028(fake_runner, reply, reason, kind) -> None:
    got = github.user(fake_runner({G1_ARGV: reply}), timeout)
    assert (got.value, got.reason, got.kind) == (None, reason, kind)
    assert got.retry_after_s is None


@pytest.mark.parametrize("reply, reason, kind", SHARED_FAILURES)
def test_discover_failure_mapping__fr003_fr028(
    fake_runner, reply, reason, kind
) -> None:
    argv = tuple(github.argv_discover("sc:issue", "owner-login", repo=github.REPO))
    got = github.discover(
        fake_runner({argv: reply}), "sc:issue", "owner-login", timeout, repo=github.REPO
    )
    assert (got.value, got.reason, got.kind) == (None, reason, kind)
    assert got.retry_after_s is None  # only G1 carries headers


def g1_failure(headers: list[str], stderr: str):
    """A failed G1 result with header lines. [UNVERIFIED, assumed shape] design 835."""
    head = "".join(f"{h}\n" for h in headers)
    stdout = f"HTTP/2.0 429 Too Many Requests\n{head}\n{{}}\n"
    return result(stdout=stdout, stderr=stderr, returncode=1, argv=G1_ARGV)


@pytest.mark.parametrize(
    "headers, expected",
    [
        (["Retry-After: 120"], 120),
        (["Retry-After: 1"], 1),
        ([], None),
        (["Retry-After: soon"], None),
    ],
)
def test_user_rate_limit_carries_retry_after_seconds__fr028(
    fake_runner, headers, expected
) -> None:
    stderr = load("gh_stderr_rate_429.json")["stderr"]
    reply = g1_failure(headers, stderr)
    got = github.user(fake_runner({G1_ARGV: reply}), timeout)
    assert (got.reason, got.kind) == ("rate_limited", "rate_limited")
    assert got.retry_after_s == expected


G1_OK_RAW = load("gh_api_user_include.json")["raw"]


def g1_ok(body: str):
    """A successful G1 result around ``body``. [UNVERIFIED, assumed shape] design 835."""
    return result(stdout=f"HTTP/2.0 200 OK\n\n{body}\n", argv=G1_ARGV)


@pytest.mark.parametrize(
    "body",
    [
        '{"login": "x", "id": true}',
        '{"login": "x", "id": 0}',
        '{"login": "x", "id": -4}',
        '{"login": "x", "id": "7"}',
        '{"login": "x", "id": 7.0}',
        '{"login": null, "id": 7}',
        '{"login": 5, "id": 7}',
        '{"id": 7}',
        '{"login": "x"}',
        "[]",
        '"text"',
    ],
)
def test_user_malformed_body_is_non_json__fr002(fake_runner, body) -> None:
    got = github.user(fake_runner({G1_ARGV: g1_ok(body)}), timeout)
    assert (got.value, got.reason, got.kind) == (None, "gh_non_json", "non_json")


def test_user_without_a_date_header_still_reads__fr002(fake_runner) -> None:
    got = github.user(fake_runner({G1_ARGV: g1_ok('{"login": "x", "id": 7}')}), timeout)
    assert got.reason is None
    assert got.value == Login("x", 7, None)


# --- A-9: G7, the FR-011 pre-launch re-read ---------------------------------------


def reread_body(n: int = 42, **over: object) -> dict:
    """One projected G7 reply. [UNVERIFIED, assumed shape] design 8.1 G7."""
    body: dict = {
        "number": n,
        "state": "open",
        "labels": ["sc:issue", "approved"],
        "assignees": ["owner-login"],
    }
    body.update(over)
    return body


def run_reread(fake_runner, reply, n: int = 42, budget=None, timeout_for=timeout):
    argv = tuple(github.argv_reread(n, repo=github.REPO))
    runner = fake_runner({argv: reply})
    budget = budget or github.CallBudget()
    return (
        github.reread(runner, budget, n, timeout_for, repo=github.REPO),
        runner,
        budget,
    )


def test_reread_reads_the_snapshot_with_one_call__fr011(fake_runner) -> None:
    got, runner, budget = run_reread(fake_runner, ok(reread_body()))
    assert (got.reason, got.kind) == (None, "ok")
    assert got.value == IssueSnapshot(
        42, "open", ("sc:issue", "approved"), ("owner-login",)
    )
    assert runner.calls == [(tuple(github.argv_reread(42, repo=github.REPO)), None)]
    assert budget.calls == 1


def test_reread_reads_the_g7_fixture__fr011(fake_runner) -> None:
    fixture = load("gh_issue_reread.json")
    got, _, _ = run_reread(fake_runner, ok(fixture["payload"]), n=101)
    assert got.value == IssueSnapshot(
        101, "open", ("issue-watch:trigger", "issue-watch:approved"), ("owner-login",)
    )


def test_reread_accepts_empty_labels_and_assignees__fr011(fake_runner) -> None:
    got, _, _ = run_reread(fake_runner, ok(reread_body(labels=[], assignees=[])))
    assert got.value == IssueSnapshot(42, "open", (), ())


def test_reread_may_use_the_reserved_calls_but_not_a_36th__nfr009(fake_runner) -> None:
    argv = tuple(github.argv_reread(42, repo=github.REPO))
    runner = fake_runner({argv: ok(reread_body())})
    budget = github.CallBudget()
    for _ in range(github.CALL_CAP - github.RESERVED_CALLS):
        assert budget.spend()
    got = github.reread(runner, budget, 42, timeout, repo=github.REPO)
    assert got.reason is None
    assert budget.calls == github.CALL_CAP - github.RESERVED_CALLS + 1
    for _ in range(github.RESERVED_CALLS - 1):
        assert budget.spend(reserved=True)
    assert budget.calls == github.CALL_CAP
    runner.calls.clear()
    refused = github.reread(runner, budget, 42, timeout, repo=github.REPO)
    assert (refused.value, refused.reason, refused.kind) == (
        None,
        "budget_exhausted",
        "budget_exhausted",
    )
    assert runner.calls == []
    assert budget.calls == github.CALL_CAP


def test_reread_timeout_for_none_makes_no_call__fr029_nfr008(fake_runner) -> None:
    got, runner, budget = run_reread(
        fake_runner, ok(reread_body()), timeout_for=lambda: None
    )
    assert (got.value, got.reason, got.kind) == (
        None,
        "budget_exhausted",
        "budget_exhausted",
    )
    assert runner.calls == []
    assert budget.calls == 0


@pytest.mark.parametrize(
    "number",
    [41, "42", None, 42.5, [42]],
    ids=["other", "str", "none", "float", "list"],
)
def test_reread_reply_for_another_issue_is_revalidation_failed__fr011(
    fake_runner, number
) -> None:
    got, _, _ = run_reread(fake_runner, ok(reread_body(number=number)))
    assert (got.value, got.reason, got.kind) == (
        None,
        "revalidation_failed",
        "non_json",
    )


def test_reread_bool_number_is_not_issue_1__fr011(fake_runner) -> None:
    """``True == 1`` in Python, so only ``valid_issue_number`` keeps this out."""
    got, _, _ = run_reread(fake_runner, ok(reread_body(1, number=True)), n=1)
    assert (got.value, got.reason, got.kind) == (
        None,
        "revalidation_failed",
        "non_json",
    )


@pytest.mark.parametrize(
    "over",
    [
        {"state": None},
        {"state": 7},
        {"labels": None},
        {"labels": "sc:issue"},
        {"labels": [1]},
        {"labels": [None]},
        {"assignees": None},
        {"assignees": [1]},
        {"assignees": "owner-login"},
    ],
)
def test_reread_malformed_fields_are_revalidation_failed__fr011(
    fake_runner, over
) -> None:
    got, _, _ = run_reread(fake_runner, ok(reread_body(**over)))
    assert (got.value, got.reason, got.kind) == (
        None,
        "revalidation_failed",
        "non_json",
    )


@pytest.mark.parametrize("missing", ["number", "state", "labels", "assignees"])
def test_reread_missing_key_is_revalidation_failed__fr011(fake_runner, missing) -> None:
    body = reread_body()
    del body[missing]
    got, _, _ = run_reread(fake_runner, ok(body))
    assert (got.value, got.reason, got.kind) == (
        None,
        "revalidation_failed",
        "non_json",
    )


@pytest.mark.parametrize("payload", [[], "text", None, 7])
def test_reread_reply_that_is_not_an_object_is_revalidation_failed__fr011(
    fake_runner, payload
) -> None:
    got, _, _ = run_reread(fake_runner, ok(payload))
    assert (got.value, got.reason, got.kind) == (
        None,
        "revalidation_failed",
        "non_json",
    )


@pytest.mark.parametrize(
    "reply, reason, kind",
    [
        pytest.param(
            result(timed_out=True), "revalidation_transient", "timeout", id="timeout"
        ),
        pytest.param(
            fail(load("gh_stderr_http_502.json")["stderr"]),
            "revalidation_transient",
            "transient",
            id="5xx",
        ),
        pytest.param(
            fail(load("gh_stderr_auth_401.json")["stderr"]),
            "revalidation_failed",
            "auth_failed",
            id="auth",
        ),
        pytest.param(
            fail(load("gh_stderr_rate_403.json")["stderr"]),
            "revalidation_failed",
            "rate_limited",
            id="rate-limited",
        ),
        pytest.param(
            fail(load("gh_stderr_scope_read_project.json")["stderr"]),
            "revalidation_failed",
            "scope_missing",
            id="scope",
        ),
        pytest.param(
            fail("gh: something else went wrong"),
            "revalidation_failed",
            "failed",
            id="other",
        ),
        pytest.param(
            result(stdout="not json"), "revalidation_failed", "non_json", id="non-json"
        ),
        pytest.param(
            result(spawn_error="FileNotFoundError"),
            "revalidation_failed",
            "failed",
            id="spawn-error",
        ),
    ],
)
def test_reread_failure_split_transient_versus_failed__fr011(
    fake_runner, reply, reason, kind
) -> None:
    got, runner, _ = run_reread(fake_runner, reply)
    assert (got.value, got.reason, got.kind) == (None, reason, kind)
    assert len(runner.calls) == 1


# --- A-11: REST reads given a non-ok reply ---------------------------------------

REST_FAILURES = [
    pytest.param(result(timed_out=True), "timeout", id="timeout"),
    pytest.param(
        fail(load("gh_stderr_auth_401.json")["stderr"]), "auth_failed", id="401"
    ),
    pytest.param(
        fail(load("gh_stderr_rate_403.json")["stderr"]), "rate_limited", id="rate-limit"
    ),
    pytest.param(
        fail(load("gh_stderr_http_502.json")["stderr"]), "transient", id="5xx"
    ),
    pytest.param(fail("gh: something else went wrong"), "failed", id="failure"),
    pytest.param(result(stdout="not json"), "non_json", id="non-json"),
    pytest.param(result(spawn_error="FileNotFoundError"), "failed", id="spawn-error"),
]


@REST_READS
@pytest.mark.parametrize("reply, kind", REST_FAILURES)
def test_rest_failed_first_page_is_unreadable__df02_fr005_fr009(
    fake_runner, read, argv_for, item, unreadable, incomplete, reply, kind
) -> None:
    argv = tuple(argv_for(42, 1, repo=github.REPO))
    runner = fake_runner({argv: reply})
    budget = github.CallBudget()
    got = read(runner, budget, 42, timeout, repo=github.REPO)
    assert (got.value, got.reason, got.kind) == (None, unreadable, kind)
    assert got.retry_after_s is None
    assert len(runner.calls) == 1
    assert budget.calls == 1


@REST_READS
@pytest.mark.parametrize("reply, kind", REST_FAILURES)
def test_rest_failed_page_2_discards_page_1__df02_fr005_fr009(
    fake_runner, read, argv_for, item, unreadable, incomplete, reply, kind
) -> None:
    script = page_script(argv_for, [full_page(item, 1)])
    script[tuple(argv_for(42, 2, repo=github.REPO))] = reply
    runner = fake_runner(script)
    got = read(runner, github.CallBudget(), 42, timeout, repo=github.REPO)
    assert (got.value, got.reason, got.kind) == (None, unreadable, kind)
    assert [call[0] for call in runner.calls] == page_argvs(argv_for, 2)


# --- A-12: exit-0 GraphQL ``errors`` lists ----------------------------------------


@GQL_READS
@pytest.mark.parametrize(
    "errors, kind",
    [
        pytest.param(
            load("gh_graphql_rate_limited.json")["payload"]["errors"],
            "rate_limited",
            id="rate-limited-fixture",
        ),
        pytest.param([{"type": "RATE_LIMITED"}], "rate_limited", id="rate-limited"),
        pytest.param(
            [{"type": "INSUFFICIENT_SCOPES"}, {"type": "RATE_LIMITED"}],
            "scope_missing",
            id="scope-wins-over-rate",
        ),
        pytest.param(
            [{"type": "SOMETHING_ELSE"}, {"type": "RATE_LIMITED"}],
            "rate_limited",
            id="rate-after-other",
        ),
        pytest.param(["not a dict"], "failed", id="non-dict-item"),
        pytest.param([{"message": "no type"}], "failed", id="no-type"),
        pytest.param([{"type": 5}], "failed", id="int-type"),
        pytest.param([{"type": None}], "failed", id="null-type"),
        pytest.param("boom", "failed", id="errors-is-a-string"),
        pytest.param({"type": "RATE_LIMITED"}, "failed", id="errors-is-a-dict"),
    ],
)
def test_graphql_exit_zero_errors_kind__df02_fr028(
    fake_runner, read, argv_for, page, node, unreadable, errors, kind
) -> None:
    body = {**page([node(1)]), "errors": errors}
    runner = fake_runner(cursor_script(argv_for, [body]))
    got = read(runner, github.CallBudget(), 42, timeout, repo=github.REPO)
    assert (got.value, got.reason, got.kind) == (None, unreadable, kind)


# --- A-6: a missing ``lastEditedAt`` key is not "never edited" --------------------


def test_edits_explicit_null_last_edited_at_means_never_edited__df18(
    fake_runner,
) -> None:
    runner = fake_runner(
        cursor_script(github.argv_edits, [edits_page([comment_node(1)])])
    )
    got = github.edits(runner, github.CallBudget(), 42, timeout, repo=github.REPO)
    assert got.reason is None
    assert got.value.issue_last_edited_at is None
    assert got.value.comments[0].last_edited_at is None


def test_edits_issue_without_the_last_edited_at_key_is_unreadable__df18(
    fake_runner,
) -> None:
    reply = edits_page([comment_node(1)])
    del reply["data"]["repository"]["issue"]["lastEditedAt"]
    runner = fake_runner(cursor_script(github.argv_edits, [reply]))
    got = github.edits(runner, github.CallBudget(), 42, timeout, repo=github.REPO)
    assert (got.value, got.reason, got.kind) == (None, "edits_unreadable", "non_json")


def test_edits_comment_without_the_last_edited_at_key_is_unreadable__df18(
    fake_runner,
) -> None:
    node = comment_node(1)
    del node["lastEditedAt"]
    runner = fake_runner(cursor_script(github.argv_edits, [edits_page([node])]))
    got = github.edits(runner, github.CallBudget(), 42, timeout, repo=github.REPO)
    assert (got.value, got.reason, got.kind) == (None, "edits_unreadable", "non_json")


# --- A-17: the per-call timeout reaches the runner -------------------------------


def timeouts_from(*values: float):
    """A ``timeout_for`` that returns ``values`` in order."""
    it = iter(values)
    return lambda: next(it)


def test_user_passes_its_timeout_to_the_runner__fr029_nfr008(fake_runner) -> None:
    runner = fake_runner({G1_ARGV: result(stdout=G1_OK_RAW, argv=G1_ARGV)})
    assert github.user(runner, timeouts_from(11.5)).reason is None
    assert runner.timeouts == [11.5]


def test_discover_passes_its_timeout_to_the_runner__fr029_nfr008(fake_runner) -> None:
    argv = tuple(github.argv_discover("sc:issue", "owner-login", repo=github.REPO))
    runner = fake_runner({argv: ok([], argv)})
    github.discover(
        runner, "sc:issue", "owner-login", timeouts_from(12.5), repo=github.REPO
    )
    assert runner.timeouts == [12.5]


def test_reread_passes_its_timeout_to_the_runner__fr029_nfr008(fake_runner) -> None:
    _, runner, _ = run_reread(
        fake_runner, ok(reread_body()), timeout_for=timeouts_from(9.75)
    )
    assert runner.timeouts == [9.75]


@REST_READS
def test_rest_pages_pass_each_timeout_to_the_runner__fr029_nfr008(
    fake_runner, read, argv_for, item, unreadable, incomplete
) -> None:
    pages = [full_page(item, 1), [item(101)]]
    runner = fake_runner(page_script(argv_for, pages))
    got = read(
        runner, github.CallBudget(), 42, timeouts_from(30.0, 17.25), repo=github.REPO
    )
    assert got.reason is None
    assert runner.timeouts == [30.0, 17.25]


@GQL_READS
def test_graphql_pages_pass_each_timeout_to_the_runner__fr029_nfr008(
    fake_runner, read, argv_for, page, node, unreadable
) -> None:
    replies = [page([node(1)], True, "c1"), page([node(2)], False, None)]
    runner = fake_runner(cursor_script(argv_for, replies))
    got = read(
        runner, github.CallBudget(), 42, timeouts_from(30.0, 17.25), repo=github.REPO
    )
    assert got.reason is None
    assert runner.timeouts == [30.0, 17.25]


# --- A-18: CRLF header blocks and malformed header lines --------------------------


def crlf(text: str) -> str:
    return text.replace("\n", "\r\n")


def test_classify_g1_with_crlf_line_endings_is_parsed__fr002() -> None:
    raw = crlf(load("gh_api_user_include.json")["raw"])
    assert "\r\n\r\n" in raw
    reply = github.classify(result(stdout=raw, argv=G1_ARGV), include_headers=True)
    assert reply.kind == "ok"
    assert reply.payload == {"login": "owner-login", "id": 1001}


def test_crlf_g1_headers_are_read__fr002_fr028() -> None:
    fixture = load("gh_api_user_include_429.json")
    reply = result(
        stdout=crlf(fixture["raw"]),
        stderr=fixture["stderr"],
        returncode=fixture["exit"],
        argv=G1_ARGV,
    )
    assert github.retry_after(reply) == 120
    assert github.date_header(reply) == utc(2026, 11, 7, 12, 0, 0)
    assert github.classify(reply, include_headers=True).kind == "rate_limited"


def test_user_reads_a_crlf_reply__fr002(fake_runner) -> None:
    raw = crlf(load("gh_api_user_include.json")["raw"])
    got = github.user(fake_runner({G1_ARGV: result(stdout=raw, argv=G1_ARGV)}), timeout)
    assert got.value == Login("owner-login", 1001, utc(2026, 11, 7, 12, 0, 0))


@pytest.mark.parametrize(
    "raw",
    [
        'HTTP/2.0 200 OK\nnot-a-header-line\n\n{"login": "x", "id": 1}\n',
        'Status: 200\n\n{"login": "x", "id": 1}\n',
        'HTTP/2.0 200 OK\nDate: x\n{"login": "x", "id": 1}\n',
    ],
    ids=["no-colon", "no-status-line", "no-blank-line"],
)
def test_classify_g1_malformed_header_block_is_non_json__fr002(raw: str) -> None:
    reply = github.classify(result(stdout=raw, argv=G1_ARGV), include_headers=True)
    assert reply.kind == "non_json"
    assert github.retry_after(result(stdout=raw, argv=G1_ARGV)) is None
    assert github.date_header(result(stdout=raw, argv=G1_ARGV)) is None


# --- A-8: hostile values never reach an argv --------------------------------------


@pytest.mark.parametrize(
    "trigger",
    ["", "a,b", "-x", "x" * 51, "bad\nlabel", "bad\x00", "tab\there", "\x7f", None, 5],
)
def test_argv_discover_rejects_an_unsafe_trigger__fr003(trigger) -> None:
    with pytest.raises(ValueError, match="invalid trigger label"):
        github.argv_discover(trigger, "owner-login", repo=github.REPO)  # type: ignore[arg-type]


@pytest.mark.parametrize(
    "trigger", ["issue-watch:trigger", "sc:issue", "x" * 50, "with space", "a"]
)
def test_argv_discover_accepts_a_safe_trigger__fr003(trigger: str) -> None:
    argv = github.argv_discover(trigger, "owner-login", repo=github.REPO)
    assert argv[argv.index("--label") + 1] == trigger


@pytest.mark.parametrize(
    "login",
    [
        "",
        "-x",
        "-",
        "a b",
        "a,b",
        "x" * 40,
        "a\x00b",
        "a\nb",
        "bot[bot]",
        "_x",
        None,
        5,
    ],
)
def test_argv_discover_rejects_an_unsafe_login__fr003(login) -> None:
    with pytest.raises(ValueError, match="invalid login"):
        github.argv_discover("sc:issue", login, repo=github.REPO)  # type: ignore[arg-type]


@pytest.mark.parametrize("login", ["owner-login", "a", "x" * 39, "A1-b", "a-"])
def test_argv_discover_accepts_a_github_login__fr003(login: str) -> None:
    argv = github.argv_discover("sc:issue", login, repo=github.REPO)
    assert argv[argv.index("--assignee") + 1] == login


def test_discover_with_an_unsafe_value_makes_no_call__fr003(fake_runner) -> None:
    runner = fake_runner()
    with pytest.raises(ValueError):
        github.discover(runner, "a,b", "owner-login", timeout, repo=github.REPO)
    with pytest.raises(ValueError):
        github.discover(runner, "sc:issue", "a b", timeout, repo=github.REPO)
    assert runner.calls == []


@pytest.mark.parametrize("argv_for", [github.argv_edits, github.argv_project_items])
@pytest.mark.parametrize(
    "after",
    ["", "a b", "a\nb", "x" * 257, "a\x00b", "é", "a;b", "$(x)", 5, b"x"],
)
def test_graphql_argv_rejects_an_unsafe_cursor__df19(argv_for, after) -> None:
    with pytest.raises(ValueError, match="invalid cursor"):
        argv_for(42, after, repo=github.REPO)


@pytest.mark.parametrize("argv_for", [github.argv_edits, github.argv_project_items])
@pytest.mark.parametrize("after", ["Y3Vyc29yOjE=", "abc_-.:/+=", "x" * 256])
def test_graphql_argv_accepts_a_cursor_alphabet__df19(argv_for, after: str) -> None:
    argv = argv_for(42, after, repo=github.REPO)
    assert argv[-2:] == ["-f", f"after={after}"]


@GQL_READS
@pytest.mark.parametrize("cursor", ["a b", "a\nb", "x" * 257, "é", "$(touch x)"])
def test_graphql_hostile_end_cursor_is_unreadable_and_not_sent__df19(
    fake_runner, read, argv_for, page, node, unreadable, cursor
) -> None:
    runner = fake_runner(cursor_script(argv_for, [page([node(1)], True, cursor)]))
    got = read(runner, github.CallBudget(), 42, timeout, repo=github.REPO)
    assert (got.value, got.reason, got.kind) == (None, unreadable, "non_json")
    assert len(runner.calls) == 1


@GQL_READS
def test_graphql_odd_end_cursor_on_the_last_page_is_still_complete__df19(
    fake_runner, read, argv_for, page, node, unreadable
) -> None:
    """The cursor is checked only when it is about to be sent."""
    runner = fake_runner(cursor_script(argv_for, [page([node(1)], False, "a b")]))
    got = read(runner, github.CallBudget(), 42, timeout, repo=github.REPO)
    assert got.reason is None


# --- role holders argv and the additive _rest_read parameters (issue 753, Task 4) ---


def _role_page(argv_for, pages):
    return {
        tuple(argv_for(p)): ok(items, tuple(argv_for(p)))
        for p, items in enumerate(pages, start=1)
    }


def _include_reply(status: str, headers: list[str], body: str, argv, rc=0):
    head = "".join(f"{h}\n" for h in headers)
    return result(stdout=f"{status}\n{head}\n{body}", returncode=rc, argv=argv)


def test_role_holders_argv_is_literal_with_include_before_jq__t_argv() -> None:
    argv = github.argv_role_holders("IronbellyOrg/IronClaude", "maintain", 1)
    assert argv == [
        "gh",
        "api",
        "--method",
        "GET",
        "repos/IronbellyOrg/IronClaude/collaborators",
        "-F",
        "permission=maintain",
        "-F",
        "affiliation=all",
        "-F",
        "per_page=100",
        "-F",
        "page=1",
        "--include",
        "--jq",
        github.ROLE_HOLDERS_JQ,
    ]
    assert argv.index("--include") == argv.index("--jq") - 1
    assert argv[-2] == "--jq"
    for word in ("title", "body", "text", "message"):
        assert word not in github.ROLE_HOLDERS_JQ
    # The projection maps fields and never filters rows.
    assert "select(" not in github.ROLE_HOLDERS_JQ
    assert github.ROLE_PERMISSIONS == ("maintain", "admin")


@pytest.mark.parametrize(
    ("repo", "permission", "page"),
    [
        ("bad repo", "admin", 1),
        ("IronbellyOrg/IronClaude", "write", 1),
        ("IronbellyOrg/IronClaude", "admin", 0),
        ("IronbellyOrg/IronClaude", "admin", 6),
        ("IronbellyOrg/IronClaude", "admin", True),
    ],
)
def test_role_holders_argv_rejects_bad_input(repo, permission, page) -> None:
    with pytest.raises(ValueError):
        github.argv_role_holders(repo, permission, page)


def test_rest_read_with_no_budget_spends_no_per_issue_call(fake_runner) -> None:
    def argv_for(page):
        return github.argv_role_holders("IronbellyOrg/IronClaude", "admin", page)

    runner = fake_runner(_role_page(argv_for, [[{"id": 1}, {"id": 2}]]))
    got = github.rest_read(
        runner, None, timeout, argv_for, lambda i: i["id"], "u", "i", False
    )
    assert (got.value, got.kind) == ((1, 2), "ok")
    assert len(runner.calls) == 1
    # The same read with a budget spends one per-issue call; with None it spends none.
    budget = github.CallBudget()
    github.rest_read(
        runner, budget, timeout, argv_for, lambda i: i["id"], "u", "i", False
    )
    assert budget.calls == 1
    assert budget.shared_calls == 0


def test_rest_read_on_fail_receives_the_failing_reply(fake_runner) -> None:
    def argv_for(page):
        return github.argv_role_holders("IronbellyOrg/IronClaude", "admin", page)

    argv = tuple(argv_for(1))
    runner = fake_runner({argv: result(stderr="gh: HTTP 404", returncode=1, argv=argv)})
    seen: list[github.Reply] = []

    def on_fail(reply):
        seen.append(reply)
        return github.Read(None, "mapped", "mapped")

    got = github.rest_read(
        runner, None, timeout, argv_for, lambda i: i, "u", "i", False, on_fail=on_fail
    )
    assert (got.reason, got.kind) == ("mapped", "mapped")
    assert len(seen) == 1 and seen[0].kind == "failed"
    assert "HTTP 404" in seen[0].result.stderr


def test_rest_read_include_headers_parses_the_same_items_as_the_bare_body(
    fake_runner,
) -> None:
    items = [{"id": 5}, {"id": 6}]

    def argv_for(page):
        return github.argv_role_holders("IronbellyOrg/IronClaude", "admin", page)

    argv = tuple(argv_for(1))
    layout = _include_reply(
        "HTTP/2.0 200 OK", ["Content-Type: application/json"], json.dumps(items), argv
    )
    with_headers = github.rest_read(
        fake_runner({argv: layout}),
        None,
        timeout,
        argv_for,
        lambda i: i["id"],
        "u",
        "i",
        False,
        include_headers=True,
    )
    bare = github.rest_read(
        fake_runner({argv: ok(items, argv)}),
        None,
        timeout,
        argv_for,
        lambda i: i["id"],
        "u",
        "i",
        False,
    )
    assert with_headers.value == bare.value == (5, 6)


def test_rest_read_include_headers_failure_keeps_retry_after(fake_runner) -> None:
    def argv_for(page):
        return github.argv_role_holders("IronbellyOrg/IronClaude", "admin", page)

    argv = tuple(argv_for(1))
    reply = _include_reply(
        "HTTP/2.0 403 Forbidden",
        ["Retry-After: 120"],
        '{"message": "API rate limit exceeded"}',
        argv,
        rc=1,
    )
    reply = result(
        stdout=reply.stdout,
        stderr="gh: API rate limit exceeded (HTTP 403)",
        returncode=1,
        argv=argv,
    )
    got = github.rest_read(
        fake_runner({argv: reply}),
        None,
        timeout,
        argv_for,
        lambda i: i,
        "u",
        "i",
        False,
        include_headers=True,
    )
    assert (got.reason, got.kind, got.retry_after_s) == ("u", "rate_limited", 120)


# --- repo_role_holders, approver_snapshot and bounded_timeout_for (issue 753, Task 5) ---

ROLE_REPO = "IronbellyOrg/IronClaude"
INCLUDE_JSON = ["Content-Type: application/json"]


def _policy(rule: str = "on") -> ApproverPolicy:
    return ApproverPolicy(
        ROLE_REPO, frozenset(), frozenset(), frozenset(), role_rule=rule
    )


def _role_row(i: int, role: object = "maintain", type_: str = "User", **perms) -> dict:
    """One collaborator row in the observed shape (``permissions`` only when given)."""
    row = {"login": f"user-{i}", "id": i, "type": type_, "role_name": role}
    if perms:
        row["permissions"] = perms
    return row


def _role_script(maintain=(), admin=()) -> dict:
    """Script the two lists; a page is rows (an ``--include`` reply) or a result."""
    script = {}
    for permission, pages in (("maintain", maintain), ("admin", admin)):
        for p, page in enumerate(pages, start=1):
            argv = tuple(github.argv_role_holders(ROLE_REPO, permission, p))
            if isinstance(page, list):
                script[argv] = role_reply(page, INCLUDE_JSON, argv=argv)
            else:
                script[argv] = replace(page, argv=argv)
    return script


def _snapshot(fake_runner, maintain=(), admin=(), tf=timeout):
    runner = fake_runner(_role_script(maintain, admin))
    snap = github.approver_snapshot(_policy(), runner, tf, now=NOW)
    return snap, runner


def test_role_fixtures_follow_the_observed_shape_and_union_one_id_per_person(
    fake_runner,
) -> None:
    maintain = load_fixture("gh_collaborators_maintain_with_admin.json")["payload"]
    admin = load_fixture("gh_collaborators_admin.json")["payload"]
    for row in maintain + admin:
        assert set(row["permissions"]) == {
            "admin",
            "maintain",
            "pull",
            "push",
            "triage",
        }
    snap, runner = _snapshot(fake_runner, [maintain], [admin])
    assert (snap.role_state, snap.role_ids) == ("ok", frozenset({21, 22}))
    assert snap.read_at == NOW
    assert len(runner.calls) == 2


def test_role_snapshot_unions_the_two_reads__t_role(fake_runner) -> None:
    snap, _ = _snapshot(
        fake_runner,
        [[_role_row(11), _role_row(12)]],
        [[_role_row(12, "admin"), _role_row(13, "admin")]],
    )
    assert (snap.role_state, snap.role_ids) == ("ok", frozenset({11, 12, 13}))
    assert snap.role_read_kind is None


@pytest.mark.parametrize(
    "row",
    [
        _role_row(11, "write"),
        _role_row(11, "triage"),
        _role_row(11, "custom-role"),
        _role_row(11, "maintain", "Bot"),
        _role_row(11, "admin", "Organization"),
    ],
)
def test_role_non_holders_are_not_in_the_set__t_role(fake_runner, row) -> None:
    snap, _ = _snapshot(fake_runner, [[row, _role_row(12)]], [[]])
    assert snap.role_ids == frozenset({12})


LIVE_ROLE_REPLY = (
    "HTTP/2.0 200 OK\n"
    "Content-Type: application/json; charset=utf-8\n"
    'Etag: W/"0123abcd"\n'
    "X-Ratelimit-Limit: 5000\n"
    "X-Ratelimit-Remaining: 4708\n"
    "\n"
    '[{"id":31,"permissions":{"admin":true,"maintain":true},"role_name":"admin","type":"User"},'
    '{"id":32,"permissions":{"admin":false,"maintain":true},"role_name":"maintain","type":"User"}]'
)


def test_role_read_accepts_the_live_include_jq_layout__gate_u10(fake_runner) -> None:
    """Gate U-10, observed 2026-12-08: ``--include --jq`` prints the status line,
    the headers, a blank line, then the compact filtered JSON (keys sorted)."""
    argv = tuple(github.argv_role_holders(ROLE_REPO, "maintain", 1))
    admin_argv = tuple(github.argv_role_holders(ROLE_REPO, "admin", 1))
    runner = fake_runner(
        {
            argv: result(stdout=LIVE_ROLE_REPLY, argv=argv),
            admin_argv: result(stdout=LIVE_ROLE_REPLY, argv=admin_argv),
        }
    )
    snap = github.approver_snapshot(_policy(), runner, timeout, now=NOW)
    assert (snap.role_state, snap.role_ids) == ("ok", frozenset({31, 32}))


def test_role_row_without_the_optional_boolean_is_a_holder__t_role(
    fake_runner,
) -> None:
    rows = [_role_row(11, admin=None), _role_row(12, maintain=None, admin=False)]
    snap, _ = _snapshot(fake_runner, [rows], [[]])
    assert snap.role_ids == frozenset({11, 12})


@pytest.mark.parametrize(
    "row",
    [
        _role_row(11, "maintain", maintain=False),
        _role_row(11, "admin", admin=False),
        _role_row(11, None),
        _role_row(11, ""),
        _role_row(11, 5),
        {"id": 11, "type": "User"},
        _role_row(True),
        _role_row(None),
        _role_row(11, "maintain", maintain="yes"),
    ],
)
def test_role_contradictory_or_incomplete_row_makes_it_unreadable__t_role(
    fake_runner, row
) -> None:
    snap, _ = _snapshot(fake_runner, [[_role_row(12), row]], [[]])
    assert (snap.role_state, snap.role_read_kind) == ("unreadable", "non_json")
    assert snap.role_ids is None


def test_role_page_two_transient_failure_drops_page_one__t_fail(fake_runner) -> None:
    full = [_role_row(i) for i in range(1, 101)]
    stderr = load_fixture("gh_stderr_http_502.json")["stderr"]
    snap, runner = _snapshot(
        fake_runner, [full, result(stderr=stderr, returncode=1)], [[_role_row(500)]]
    )
    assert (snap.role_state, snap.role_read_kind) == ("unreadable", "gh_timeout")
    assert snap.role_ids is None
    assert len(runner.calls) == 2  # the failed read stops at once


def test_role_five_full_pages_are_incomplete__t_fail(fake_runner) -> None:
    pages = [[_role_row(p * 1000 + i + 1) for i in range(100)] for p in range(5)]
    snap, runner = _snapshot(fake_runner, pages)
    assert (snap.role_state, snap.role_read_kind) == ("unreadable", "incomplete")
    assert len(runner.calls) == github.PAGE_CAP


@pytest.mark.parametrize(
    ("fixture", "kind"),
    [
        ("gh_stderr_auth_401.json", "auth_failed"),
        ("gh_stderr_http_403_plain.json", "cannot_list"),
        ("gh_stderr_http_404.json", "cannot_list"),
        ("gh_stderr_scope_read_project.json", "failed"),
    ],
)
def test_role_stderr_fixtures_map_to_the_closed_kind__t_fail(
    fake_runner, fixture, kind
) -> None:
    stderr = load_fixture(fixture)["stderr"]
    snap, _ = _snapshot(fake_runner, [result(stderr=stderr, returncode=1)])
    assert (snap.role_state, snap.role_read_kind) == ("unreadable", kind)
    assert snap.wait_s is None


RATE_STDERR = "gh: API rate limit exceeded (HTTP 403)"


@pytest.mark.parametrize(
    ("status", "stderr", "headers", "wait"),
    [
        ("HTTP/2.0 403 Forbidden", RATE_STDERR, ["Retry-After: 120"], 120),
        ("HTTP/2.0 403 Forbidden", RATE_STDERR, None, 3600),
        ("HTTP/2.0 403 Forbidden", RATE_STDERR, ["Retry-After: 99999"], 3600),
        ("HTTP/2.0 403 Forbidden", RATE_STDERR, ["Retry-After: 0"], 3600),
        (
            "HTTP/2.0 429 Too Many Requests",
            "gh: rate limit (HTTP 429)",
            ["Retry-After: 120"],
            120,
        ),
    ],
)
def test_role_rate_limit_wait_comes_from_retry_after__t_fail(
    fake_runner, status, stderr, headers, wait
) -> None:
    reply = role_reply(
        {"message": "API rate limit exceeded"},
        headers,
        status=status,
        returncode=1,
        stderr=stderr,
    )
    snap, _ = _snapshot(fake_runner, [reply])
    assert snap.role_state == "rate_limited"
    assert (snap.role_read_kind, snap.wait_s) == ("rate_limited", wait)


def test_role_timeout_non_json_repeat_and_redirect_give_their_kinds__t_fail(
    fake_runner,
) -> None:
    redirect = result(stdout="HTTP/2.0 302 Found\nLocation: https://x\n\n")
    cases = [
        (result(timed_out=True), "gh_timeout"),
        (result(stdout="not json"), "non_json"),
        ([_role_row(5), _role_row(5)], "incomplete"),
        (redirect, "non_json"),
    ]
    for page, kind in cases:
        snap, _ = _snapshot(fake_runner, [page])
        assert (snap.role_state, snap.role_read_kind) == ("unreadable", kind)


def test_role_every_kind_maps_into_the_closed_set_and_audits__t_fail(
    fake_runner,
) -> None:
    assert set(github._ROLE_KINDS.values()) <= ROLE_READ_KINDS
    pages = {
        "timeout": result(timed_out=True),
        "non_json": result(stdout="not json"),
        "auth_failed": result(stderr="gh: HTTP 401", returncode=1),
        "scope_missing": result(stderr="needs read:project", returncode=1),
        "rate_limited": result(stderr=RATE_STDERR, returncode=1),
        "transient": result(stderr="gh: HTTP 502", returncode=1),
        "failed": result(stderr="boom", returncode=1),
        "incomplete": [_role_row(5), _role_row(5)],
    }
    assert set(github._ROLE_KINDS) >= set(pages)
    snaps = {k: _snapshot(fake_runner, [page])[0] for k, page in pages.items()}
    snaps["budget_exhausted"], _ = _snapshot(fake_runner, [], tf=lambda: None)
    snaps["cannot_list"], _ = _snapshot(
        fake_runner, [result(stderr="gh: HTTP 404", returncode=1)]
    )
    for name, snap in snaps.items():
        assert snap.role_read_kind in ROLE_READ_KINDS, name
        built = audit.warning_line(
            ts="2026-11-07T12:00:00Z",
            host="box1",
            login="octo",
            cycle_id="c" * 32,
            dry_run=False,
            reason="approver_roles_unreadable",
            role_read_kind=snap.role_read_kind,
        )
        assert built["role_read_kind"] == snap.role_read_kind, name
    assert snaps["budget_exhausted"].role_read_kind == "budget_exhausted"
    assert snaps["scope_missing"].role_read_kind == "failed"
    assert snaps["transient"].role_read_kind == "gh_timeout"
    unknown = github._role_result(github.Read(None, "x", "brand_new"))
    assert unknown.kind == "failed"


def test_role_endless_full_pages_stop_and_use_only_shared_calls__t_cost(
    fake_runner,
) -> None:
    def endless(argv, cwd):
        page = int(next(a for a in argv if a.startswith("page=")).split("=")[1])
        rows = [_role_row(page * 1000 + i) for i in range(100)]
        return role_reply(rows, INCLUDE_JSON, argv=tuple(argv))

    script = {
        tuple(github.argv_role_holders(ROLE_REPO, perm, p)): endless
        for perm in github.ROLE_PERMISSIONS
        for p in range(1, github.PAGE_CAP + 1)
    }
    runner = fake_runner(script)
    budget = github.CallBudget()

    def tf() -> float:
        budget.spend_shared()
        return 30.0

    snap = github.approver_snapshot(_policy(), runner, tf, now=NOW)
    assert (snap.role_state, snap.role_read_kind) == ("unreadable", "incomplete")
    assert len(runner.calls) <= 2 * github.PAGE_CAP
    assert budget.calls == 0
    assert budget.shared_calls == len(runner.calls)


def test_role_rule_off_makes_no_call__t_role(fake_runner) -> None:
    runner = fake_runner({})
    snap = github.approver_snapshot(_policy("off"), runner, timeout, now=NOW)
    assert (snap.role_state, snap.role_ids, snap.role_read_kind) == ("off", None, None)
    assert runner.calls == [] and runner.unexpected == []


def test_bounded_timeout_for_stops_after_the_total__t_cost() -> None:
    clock = {"t": NOW}

    def now() -> datetime:
        current = clock["t"]
        clock["t"] = current + timedelta(seconds=35)
        return current

    asked: list[int] = []

    def inner() -> float:
        asked.append(1)
        return 100.0

    bounded = github.bounded_timeout_for(inner, now, 60)
    assert github.ROLE_READ_TOTAL_S == 60
    assert [bounded(), bounded(), bounded()] == [60, 25, None]
    assert len(asked) == 2  # a spent budget never reaches timeout_for


def test_bounded_timeout_for_never_gets_time_back_from_a_backward_clock() -> None:
    steps = iter([0, 50, -3600, -3600])

    def now() -> datetime:
        return NOW + timedelta(seconds=next(steps))

    bounded = github.bounded_timeout_for(lambda: 100.0, now, 60)
    assert [bounded(), bounded()] == [60, 10]
    assert bounded() == 10  # the clock went back an hour: still 50 s spent
    assert bounded() == 10


def test_bounded_timeout_for_passes_on_a_none_and_a_smaller_timeout() -> None:
    fixed = lambda: NOW  # noqa: E731
    assert github.bounded_timeout_for(lambda: None, fixed, 60)() is None
    assert github.bounded_timeout_for(lambda: 12.0, fixed, 60)() == 12.0


# --- read_approvers_source (issue 900, Task 3) ---

SRC_REPO = "IronbellyOrg/IronClaude"
SRC_BRANCH = "integration"
SRC_PATH = ".github/issue-watch-approvers/IronClaude.txt"
SRC_COMMIT = "a" * 40
SRC_OID = "b" * 40
SRC_TEXT = "# list\n193966884\n7361222\n"


def _src_argv() -> tuple[str, ...]:
    return tuple(github.argv_approvers_source(SRC_REPO, SRC_BRANCH, SRC_PATH))


def _src_body(**blob) -> dict:
    """A good GraphQL reply; keyword arguments replace blob fields."""
    fields = {
        "text": SRC_TEXT,
        "oid": SRC_OID,
        "byteSize": len(SRC_TEXT.encode()),
        "isBinary": False,
        "isTruncated": False,
    }
    fields.update(blob)
    return {
        "data": {
            "repository": {
                "object": fields,
                "ref": {"target": {"oid": SRC_COMMIT}},
            }
        }
    }


def _src_read(fake_runner, reply, tf=lambda: 30.0):
    argv = _src_argv()
    if isinstance(reply, (dict, list)):
        reply = result(stdout=json.dumps(reply), argv=argv)
    runner = fake_runner({argv: reply})
    read = github.read_approvers_source(
        runner, tf, repo=SRC_REPO, branch=SRC_BRANCH, path=SRC_PATH
    )
    return read, runner


def test_approvers_source_argv_keeps_branch_and_path_out_of_the_query__issue900():
    argv = github.argv_approvers_source(SRC_REPO, "my-branch", "d/List 1.txt")
    query = next(a for a in argv if a.startswith("query="))
    assert "my-branch" not in query and "d/List" not in query
    assert query == "query=" + github.APPROVERS_QUERY
    assert "expr=refs/heads/my-branch:d/List 1.txt" in argv
    assert "ref=refs/heads/my-branch" in argv
    assert argv[:3] == ["gh", "api", "graphql"]
    assert "owner=IronbellyOrg" in argv and "name=IronClaude" in argv
    assert all(argv[i] == "-f" for i in range(3, len(argv), 2))


@pytest.mark.parametrize(
    "kwargs",
    [
        {"branch": "refs/heads/x"},
        {"branch": "a..b"},
        {"branch": "-x"},
        {"branch": "a:b"},
        {"branch": "a b"},
        {"branch": ""},
        {"path": "/abs.txt"},
        {"path": "a/../b.txt"},
        {"path": "a//b.txt"},
        {"path": ""},
        {"path": "a\nb.txt"},
        {"repo": "not a repo"},
    ],
)
def test_approvers_source_argv_refuses_a_bad_argument__issue900(kwargs):
    args = {"repo": SRC_REPO, "branch": SRC_BRANCH, "path": SRC_PATH, **kwargs}
    with pytest.raises(ValueError):
        github.argv_approvers_source(**args)


def test_approvers_source_good_reply_gives_the_bytes_and_the_commit__issue900(
    fake_runner,
):
    read, runner = _src_read(fake_runner, _src_body())
    assert read.value == github.ApproversBlob(SRC_TEXT.encode(), SRC_COMMIT, SRC_OID)
    assert (read.reason, read.kind) == (None, "ok")
    assert len(runner.calls) == 1


def test_approvers_source_keeps_the_exact_bytes_of_the_text__issue900(fake_runner):
    text = "1\r\né\n"
    read, _ = _src_read(
        fake_runner, _src_body(text=text, byteSize=len(text.encode("utf-8")))
    )
    assert read.value.data == text.encode("utf-8")


@pytest.mark.parametrize(
    "body",
    [
        {
            "data": {
                "repository": {"object": None, "ref": {"target": {"oid": "a" * 40}}}
            }
        },
        {"data": {"repository": {"object": {"text": ""}, "ref": None}}},
        {"data": {"repository": None}},
    ],
)
def test_approvers_source_missing_file_branch_or_repo_is_not_found__issue900(
    fake_runner, body
):
    read, _ = _src_read(fake_runner, body)
    assert (read.value, read.reason, read.kind) == (
        None,
        "approvers_unreadable",
        "not_found",
    )


@pytest.mark.parametrize(
    "body",
    [
        _src_body(isTruncated=True),
        _src_body(isBinary=True),
        _src_body(isBinary=None),
        _src_body(text=None),
        _src_body(byteSize=5),
        _src_body(byteSize=True),
        _src_body(oid="short"),
        {"data": {"repository": {"object": {}, "ref": {"target": {"oid": "a" * 40}}}}},
        {"data": []},
        [],
    ],
)
def test_approvers_source_unusable_blob_is_malformed__issue900(fake_runner, body):
    read, _ = _src_read(fake_runner, body)
    assert (read.value, read.reason, read.kind) == (
        None,
        "approvers_unreadable",
        "malformed",
    )


@pytest.mark.parametrize("commit", ["A" * 40, "a" * 39, "a" * 41, "g" * 40, "", None])
def test_approvers_source_commit_not_40_lowercase_hex_is_malformed__issue900(
    fake_runner, commit
):
    body = _src_body()
    body["data"]["repository"]["ref"] = {"target": {"oid": commit}}
    read, _ = _src_read(fake_runner, body)
    assert (read.value, read.kind) == (None, "malformed")


def test_approvers_source_errors_key_fails_with_the_role_kind__issue900(fake_runner):
    plain = {"errors": [{"message": "boom"}], "data": None}
    rate = {"errors": [{"type": "RATE_LIMITED", "message": "x"}], "data": None}
    scope = {"errors": [{"type": "INSUFFICIENT_SCOPES"}], "data": None}
    for body, kind in ((plain, "failed"), (rate, "rate_limited"), (scope, "failed")):
        read, _ = _src_read(fake_runner, {**_src_body(), **body})
        assert (read.value, read.reason, read.kind) == (
            None,
            "approvers_unreadable",
            kind,
        )


def test_approvers_source_non_json_reply_fails__issue900(fake_runner):
    read, _ = _src_read(fake_runner, result(stdout="not json", argv=_src_argv()))
    assert (read.value, read.kind) == (None, "non_json")


@pytest.mark.parametrize(
    ("reply", "kind"),
    [
        (result(timed_out=True), "gh_timeout"),
        (result(stderr="gh: HTTP 502", returncode=1), "gh_timeout"),
        (result(stderr="gh: HTTP 401", returncode=1), "auth_failed"),
        (
            result(stderr="gh: API rate limit exceeded (HTTP 403)", returncode=1),
            "rate_limited",
        ),
        (result(stderr="needs read:project", returncode=1), "failed"),
        (result(stderr="boom", returncode=1), "failed"),
    ],
)
def test_approvers_source_failures_map_like_the_role_read__issue900(
    fake_runner, reply, kind
):
    read, _ = _src_read(fake_runner, reply)
    assert (read.value, read.reason, read.kind) == (None, "approvers_unreadable", kind)
    role = github._role_result(github._failed(github.classify(reply), "x"))
    assert read.kind == role.kind


def test_approvers_source_no_time_left_makes_no_call__issue900(fake_runner):
    read, runner = _src_read(fake_runner, _src_body(), tf=lambda: None)
    assert (read.value, read.kind) == (None, "gh_timeout")
    assert runner.calls == []


def test_approvers_source_is_one_shared_call_and_spends_no_budget__issue900(
    fake_runner,
):
    budget = github.CallBudget()

    def tf() -> float:
        budget.spend_shared()
        return 30.0

    read, runner = _src_read(fake_runner, _src_body(), tf=tf)
    assert read.value is not None
    assert len(runner.calls) == 1
    assert (budget.calls, budget.shared_calls) == (0, 1)


# ==============================================================================
# The "blocked by" read (issue 999)
# ==============================================================================

_BLOCKERS_JQ = "[.[] | {id, state, closed_at}]"


def _blockers_argv(page: int, n: int = 42) -> tuple[str, ...]:
    return (
        "gh",
        "api",
        "--method",
        "GET",
        f"repos/IronbellyOrg/IronClaude/issues/{n}/dependencies/blocked_by",
        "-F",
        "per_page=100",
        "-F",
        f"page={page}",
        "--jq",
        _BLOCKERS_JQ,
    )


def _blocker_item(i: int, state: object = "open", closed_at: object = None) -> dict:
    return {"id": i, "state": state, "closed_at": closed_at}


def _read_blockers(fake_runner, *replies, budget=None, **kwargs):
    script = {_blockers_argv(i + 1): reply for i, reply in enumerate(replies)}
    runner = fake_runner(script)
    budget = budget or github.CallBudget()
    got = github.blocked_by(runner, budget, 42, timeout, repo=github.REPO, **kwargs)
    return got, runner, budget


def test_blockers_command_is_exact_and_asks_for_no_text__i999(fake_runner) -> None:
    assert tuple(github.argv_blockers(42, 1, repo=github.REPO)) == _blockers_argv(1)
    assert github.BLOCKERS_JQ == _BLOCKERS_JQ
    got, runner, budget = _read_blockers(fake_runner, ok([]))
    assert got == github.Read(())
    assert [argv for argv, _ in runner.calls] == [_blockers_argv(1)]
    assert budget.calls == 1


def test_blockers_pages_and_takes_a_null_closed_at__i999(fake_runner) -> None:
    first = [_blocker_item(i, "closed", "2026-11-01T10:00:00Z") for i in range(1, 101)]
    got, runner, _ = _read_blockers(
        fake_runner, ok(first), ok([_blocker_item(101), _blocker_item(102, "closed")])
    )
    closed = datetime(2026, 11, 1, 10, 0, 0, tzinfo=timezone.utc)
    assert got.reason is None
    assert len(got.value) == 102
    assert got.value[0] == Blocker(False, closed)
    assert got.value[-2:] == (Blocker(True, None), Blocker(False, None))
    assert len(runner.calls) == 2


@pytest.mark.parametrize(
    "bad",
    [
        _blocker_item(2, "OPEN"),
        _blocker_item(2, None),
        _blocker_item(2, "closed", "yesterday"),
        _blocker_item(2, "closed", 5),
    ],
)
def test_blockers_bad_item_marks_the_read_and_keeps_the_others__i999(
    fake_runner, bad
) -> None:
    got, _, _ = _read_blockers(
        fake_runner, ok([_blocker_item(1), bad, _blocker_item(3)])
    )
    assert (got.reason, got.kind) == ("blockers_unreadable", "non_json")
    assert got.value == (Blocker(True, None), Blocker(True, None))


@pytest.mark.parametrize(
    ("second", "kind"),
    [
        (
            result(stderr="gh: API rate limit exceeded (HTTP 403)", returncode=1),
            "rate_limited",
        ),
        (result(stderr="gh: HTTP 404", returncode=1), "failed"),
        (result(timed_out=True), "timeout"),
        (ok({"message": "x"}), "non_json"),
        (ok([_blocker_item(1)]), "incomplete"),
    ],
)
def test_blockers_later_page_failure_keeps_what_was_parsed__i999(
    fake_runner, second, kind
) -> None:
    first = [_blocker_item(i) for i in range(1, 101)]
    got, _, _ = _read_blockers(fake_runner, ok(first), second)
    assert (got.reason, got.kind) == ("blockers_unreadable", kind)
    assert len(got.value) == 100


def test_blockers_page_cap_is_incomplete__i999(fake_runner) -> None:
    pages = [
        ok([_blocker_item(100 * p + i) for i in range(1, 101)])
        for p in range(github.PAGE_CAP)
    ]
    got, _, _ = _read_blockers(fake_runner, *pages)
    assert (got.reason, got.kind) == ("blockers_unreadable", "incomplete")
    assert len(got.value) == 100 * github.PAGE_CAP


def test_blockers_budget_refusal_and_the_reserved_call__i999(fake_runner) -> None:
    budget = github.CallBudget()
    for _ in range(github.CALL_CAP - github.RESERVED_CALLS):
        assert budget.spend()
    got, runner, _ = _read_blockers(fake_runner, budget=budget)
    assert (got.value, got.reason, got.kind) == (
        (),
        "blockers_unreadable",
        "budget_exhausted",
    )
    assert runner.calls == []
    for _ in range(github.RESERVED_CALLS - 1):
        assert budget.spend(reserved=True)
    got, _, _ = _read_blockers(fake_runner, ok([]), budget=budget, reserved=True)
    assert got.reason is None
    assert budget.calls == github.CALL_CAP
