"""The collector's queries, against a made-up repository with two-page lists."""

import json
import re
import subprocess

import collect
import pytest

from superclaude.pr_submit.severity_router import finding_from_comment


def conn(*nodes, more=False, cursor="c1"):
    return {
        "nodes": list(nodes),
        "pageInfo": {"hasNextPage": more, "endCursor": cursor},
    }


def node(kind, ident, **fields):
    lists = {f: conn() for f in collect.LISTS.get(kind, {})}
    return {"__typename": kind, "id": ident, **lists, **fields}


COMMENT = node(
    "PullRequestReviewComment",
    "rc1",
    databaseId=7,
    author={"login": "augmentcode"},
    body="**Severity:** high\nbroken",
    path="a.py",
    line=None,
    originalLine=3,
    originalCommit={"oid": "old"},
    createdAt="2026-12-01T00:00:00Z",
    replyTo=None,
)
REVIEW = node(
    "PullRequestReview",
    "r1",
    author={"login": "augmentcode"},
    commit={"oid": "head"},
    state="COMMENTED",
    body="done",
    submittedAt="2026-12-01T00:00:00Z",
)


FORCE_PUSH = {
    "__typename": "HeadRefForcePushedEvent",
    "createdAt": "2026-12-01T01:00:00Z",
    "beforeCommit": {"oid": "replaced"},
    "afterCommit": {"oid": "head"},
}
READY = {"__typename": "ReadyForReviewEvent", "createdAt": "2026-12-01T02:00:00Z"}
ISSUE_COMMENT = node(
    "IssueComment",
    "ic1",
    author={"login": "chatgpt-codex-connector"},
    body="marker",
    createdAt="2026-12-01T03:00:00Z",
    updatedAt="2026-12-01T04:00:00Z",
    userContentEdits=conn(
        node(
            "UserContentEdit",
            "e1",
            editedAt="2026-12-01T04:00:00Z",
            editor={"login": "chatgpt-codex-connector"},
            diff="edit",
        )
    ),
)
CHECK = {
    "name": "ci",
    "startedAt": "2026-12-01T00:10:00Z",
    "completedAt": "2026-12-01T00:20:00Z",
    "conclusion": "SUCCESS",
}


class GitHub:
    """Answers each query; `second` holds the second page of a list by (id, field)."""

    def __init__(self):
        self.queries, self.second, self.gone = [], {}, set()
        thread = node(
            "PullRequestReviewThread", "t1", comments=conn(COMMENT, more=True)
        )
        self.second["t1", "comments"] = conn({**COMMENT, "databaseId": 8})
        self.second["pr", "reviewThreads"] = conn(node("PullRequestReviewThread", "t2"))
        self.pull = node(
            "PullRequest",
            "pr",
            number=1,
            createdAt="2026-11-30T00:00:00Z",
            mergedAt="2026-12-02T00:00:00Z",
            headRefOid="head",
            commits=conn(node("PullRequestCommit", "pc", commit={"oid": "head"})),
            timelineItems=conn(FORCE_PUSH, READY),
            comments=conn(ISSUE_COMMENT),
            reviews=conn(REVIEW),
            reviewThreads=conn(thread, more=True),
        )

    def __call__(self, argv, **kwargs):
        values = dict(v.split("=", 1) for v in argv[4::2])
        query = values["query"]
        self.queries.append(query)
        if "search(" in query:
            data = {"search": {**conn({"number": 1}), "issueCount": 1}}
        elif "node(id:" in query:
            field = re.search(r"on \w+\{(\w+)\(", query).group(1)
            data = {"node": {field: self.second.get((values["id"], field))}}
        elif "object(oid:" in query:
            run = node("CheckRun", "run", **CHECK)
            suite = node("CheckSuite", "s", checkRuns=conn(run))
            commit = node("Commit", "cm", oid=values["oid"], checkSuites=conn(suite))
            gone = values["oid"] in self.gone
            data = {"repository": {"object": None if gone else commit}}
        else:
            data = {"repository": {"pullRequest": self.pull}}
        return subprocess.CompletedProcess(argv, 0, json.dumps({"data": data}), "")


FIELDS = """createdAt mergedAt commit{oid} HeadRefForcePushedEvent ReadyForReviewEvent
reviews( author{login} state body submittedAt reviewThreads( path line originalLine
originalCommit{oid} replyTo{databaseId} comments( updatedAt userContentEdits( editedAt
checkSuites( checkRuns( startedAt completedAt conclusion""".split()


def test_every_listed_field_is_requested(tmp_path):
    github = GitHub()
    assert (
        collect.main(["--repo", "o/r", "--pr", "1", "--out", str(tmp_path)], github)
        == 0
    )
    asked = "\n".join(github.queries)
    assert [f for f in FIELDS if f not in asked] == []
    # Every page of check runs asks for replaced attempts too.
    runs = collect.page("CheckSuite", "checkRuns", ",after:$after")
    assert "checkRuns(first:30,after:$after,filterBy:{checkType:ALL})" in runs
    assert "checkRuns(first:30,filterBy:{checkType:ALL})" in asked


def test_fields_are_read_back_and_both_pages_are_kept(tmp_path):
    collect.main(["--repo", "o/r", "--pr", "1", "--out", str(tmp_path)], GitHub())
    pull = json.loads((tmp_path / "pr-1.json").read_text(encoding="utf-8"))
    assert pull["createdAt"] == "2026-11-30T00:00:00Z"
    assert pull["reviews"]["nodes"][0]["state"] == "COMMENTED"
    threads = pull["reviewThreads"]["nodes"]
    assert [t["id"] for t in threads] == ["t1", "t2"]
    comments = threads[0]["comments"]["nodes"]
    assert [c["databaseId"] for c in comments] == [7, 8]
    assert comments[0]["author"]["login"] == "augmentcode"
    assert (comments[0]["path"], comments[0]["originalLine"]) == ("a.py", 3)
    assert sorted(pull["checks"]) == ["head", "old", "replaced"]


def test_checks_are_read_for_a_reviewed_commit_that_was_replaced(tmp_path):
    github = GitHub()
    gone = {**REVIEW, "id": "r2", "commit": {"oid": "reviewed"}}
    github.pull["reviews"] = conn(gone, {**REVIEW, "id": "r3", "commit": None})
    collect.main(["--repo", "o/r", "--pr", "1", "--out", str(tmp_path)], github)
    pull = json.loads((tmp_path / "pr-1.json").read_text(encoding="utf-8"))
    assert "reviewed" in pull["checks"]


def test_every_listed_value_survives_into_the_saved_file(tmp_path):
    collect.main(["--repo", "o/r", "--pr", "1", "--out", str(tmp_path)], GitHub())
    pull = json.loads((tmp_path / "pr-1.json").read_text(encoding="utf-8"))
    assert pull["mergedAt"] == "2026-12-02T00:00:00Z"
    assert pull["commits"]["nodes"][0]["commit"] == {"oid": "head"}
    assert pull["timelineItems"]["nodes"] == [FORCE_PUSH, READY]
    assert pull["comments"]["nodes"] == [ISSUE_COMMENT]
    review = pull["reviews"]["nodes"][0]
    for key in ("author", "commit", "state", "body", "submittedAt"):
        assert review[key] == REVIEW[key], key
    comment = pull["reviewThreads"]["nodes"][0]["comments"]["nodes"][0]
    for key in ("body", "line", "originalCommit", "createdAt", "replyTo"):
        assert comment[key] == COMMENT[key], key
    suite = pull["checks"]["replaced"]["checkSuites"]["nodes"][0]
    check = suite["checkRuns"]["nodes"][0]
    assert {key: check[key] for key in CHECK} == CHECK


def test_a_slow_request_counts_as_not_read(tmp_path, capsys):
    def slow(argv, **kwargs):
        raise subprocess.TimeoutExpired(argv, 120)

    args = ["--repo", "o/r", "--pr", "1", "--pr", "2", "--out", str(tmp_path)]
    assert collect.main(args, slow) == 1
    assert "found 2 pull requests, saved 0" in capsys.readouterr().out


def test_a_collected_comment_is_a_valid_finding(tmp_path):
    collect.main(["--repo", "o/r", "--pr", "1", "--out", str(tmp_path)], GitHub())
    pull = json.loads((tmp_path / "pr-1.json").read_text(encoding="utf-8"))
    raw = pull["reviewThreads"]["nodes"][0]["comments"]["nodes"][0]
    finding = finding_from_comment(raw)
    assert (finding.severity_hint, finding.original_line) == ("high", 3)


@pytest.mark.parametrize("missing", [("pr", "reviewThreads"), ("t1", "comments")])
def test_a_missing_next_page_raises_and_saves_nothing(tmp_path, capsys, missing):
    github = GitHub()
    del github.second[missing]
    code = collect.main(["--repo", "o/r", "--pr", "1", "--out", str(tmp_path)], github)
    assert code == 1
    assert not (tmp_path / "pr-1.json").exists()
    assert "found 1 pull requests, saved 0" in capsys.readouterr().out


def test_a_commit_github_no_longer_has_is_listed(tmp_path):
    github = GitHub()
    github.gone.add("replaced")
    collect.main(["--repo", "o/r", "--pr", "1", "--out", str(tmp_path)], github)
    pull = json.loads((tmp_path / "pr-1.json").read_text(encoding="utf-8"))
    assert pull["missingCommits"] == ["replaced"]


def test_the_second_search_page_is_read_and_counted():
    cursors = []

    def github(argv, **kwargs):
        values = dict(v.split("=", 1) for v in argv[4::2])
        cursors.append(values.get("after"))
        more = "after" not in values
        page = {**conn({"number": 1 if more else 2}, more=more), "issueCount": 2}
        return subprocess.CompletedProcess(
            argv, 0, json.dumps({"data": {"search": page}}), ""
        )

    found = collect.merged_numbers(github, "o/r", "2026-11-01", "2026-12-25")
    assert found == [1, 2]
    assert cursors == [None, "c1"]


def test_window_mode_counts_what_it_found_and_saved(tmp_path, capsys):
    args = ["--repo", "o/r", "--since", "2026-11-01", "--until", "2026-12-25"]
    assert collect.main([*args, "--out", str(tmp_path)], GitHub()) == 0
    assert "found 1 pull requests, saved 1" in capsys.readouterr().out


@pytest.mark.parametrize(
    "args",
    [["--repo", "{owner}/{repo}", "--pr", "1"], ["--repo", "o/r"]],
)
def test_bad_arguments_send_nothing(tmp_path, args):
    github = GitHub()
    with pytest.raises(SystemExit):
        collect.main([*args, "--out", str(tmp_path)], github)
    assert github.queries == []
