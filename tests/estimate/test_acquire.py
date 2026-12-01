import hashlib
import json
import re
import shutil
import tempfile
from pathlib import Path

import pytest

from superclaude.cli.estimate import acquire, visibility
from tests.estimate.conftest import GhHarness

REPO_ROOT = Path(__file__).resolve().parents[2]
POLICY = REPO_ROOT / ".dev" / "estimation" / "policy.json"
PUB, PRIV, OTHER_PUBLIC = (
    "IronbellyOrg/IronClaude",
    "IronbellyOrg/secret",
    "IronbellyOrg/pubother",
)


def comment(cid, body="hello"):
    return {
        "id": cid,
        "node_id": f"IC_{cid}",
        "body": body,
        "created_at": "2026-01-01T00:00:00Z",
        "updated_at": "2026-01-01T00:00:00Z",
    }


def make_repo(vis="public"):
    return {
        "vis": vis,
        "issues": [
            {"number": 1, "comments": 2},
            {"number": 2, "comments": 0},
            {"number": 50, "comments": 0, "pull_request": {}},
        ],
        "comments": {
            1: [comment(11), comment(12, "<!-- sc:issue:claim -->  \nclaim")],
            2: [],
        },
        "timeline": {
            1: [
                {
                    "event": "cross-referenced",
                    "source": {
                        "issue": {
                            "number": 60,
                            "pull_request": {},
                            "repository": {"full_name": PUB},
                        }
                    },
                },
                {
                    "event": "cross-referenced",  # same number in another repository: ignored
                    "source": {
                        "issue": {
                            "number": 64,
                            "pull_request": {},
                            "repository": {"full_name": "other/repo"},
                        }
                    },
                },
                {
                    "event": "cross-referenced",  # an issue, not a pull request: ignored
                    "source": {
                        "issue": {"number": 2, "repository": {"full_name": PUB}}
                    },
                },
                {
                    "event": "cross-referenced",  # from a non-public repository: must be redacted in a public timeline
                    "created_at": "c1",
                    "id": 7,
                    "source": {
                        "issue": {
                            "number": 9,
                            "title": "PRIVATE-TITLE",
                            "body": "PRIVATE-BODY",
                            "pull_request": {},
                            "repository": {"full_name": PRIV},
                        }
                    },
                },
                {
                    "event": "cross-referenced",  # from another public repository: kept
                    "source": {
                        "issue": {
                            "number": 3,
                            "title": "PUBLIC-TITLE",
                            "repository": {"full_name": OTHER_PUBLIC},
                        }
                    },
                },
                {
                    "event": "cross-referenced",  # no repository name at all: redacted (cannot be shown to be public)
                    "source": {"issue": {"number": 4, "title": "UNKNOWN-ORIGIN"}},
                },
            ]
        },
        "pulls": [
            {
                "number": 60,
                "merged_at": "t",
                "head": {"ref": "feature/x"},
                "body": "no link",
            },
            {
                "number": 61,
                "merged_at": "t",
                "head": {"ref": "me/issue-1-thing"},
                "body": "",
            },
            {
                "number": 62,
                "merged_at": "t",
                "head": {"ref": "other"},
                "body": "Closes #1 and fixes #2",
            },
            {
                "number": 63,
                "merged_at": None,
                "head": {"ref": "issue-1"},
                "body": "Closes #1",
            },
            {
                "number": 64,
                "merged_at": "t",
                "head": {"ref": "issue-10"},
                "body": "Closes other/repo#1",
            },
        ],
        "pr": {
            60: {
                "changed_files": 250,
                "commits": 1,
                "number": 60,
                "user": {"login": "someone"},
                "_links": {"x": 1},
                "head": {"ref": "feature/x", "repo": {"id": 1}},
            },
            61: {"changed_files": 3000, "commits": 2},
            62: {"changed_files": 5, "commits": 1},
            64: {"changed_files": 1, "commits": 1},
        },
        "files": {
            60: 250,
            61: 100,
            62: 3,
            64: 1,
        },  # PR 62 declares 5 but only 3 paths come back
        "edits": {
            "IC_12": [
                {"createdAt": "a", "editedAt": "b", "deletedAt": None, "diff": "d"}
            ]
        },
    }


def page(items, args):
    per = int(next(x[9:] for x in args if x.startswith("per_page=")))
    n = int(next(x[5:] for x in args if x.startswith("page=")))
    return items[(n - 1) * per : n * per]


def fake_github(world, fail=None):
    gh = GhHarness()
    if fail:
        gh.add(lambda a: fail in " ".join(a), 1, "HTTP 502")

    def meta(a):
        name = a[2][len("repos/") :]
        if "--include" in a:  # rate-limit headers, then the body
            return (
                f"HTTP/2.0 200 OK\nx-ratelimit-remaining: {world.get('_remaining', 4000)}\n"
                f"x-ratelimit-reset: {world.get('_reset', 1000)}\n\n{{}}"
            )
        vis = (
            world[name]["vis"]
            if name in world
            else {OTHER_PUBLIC: "public"}.get(name, "private")
        )
        return {"visibility": vis, "archived": False}

    def ctx(a):
        m = re.match(r"repos/([^/]+/[^/]+)/(.*)", a[2])
        return world[m.group(1)], m.group(2)

    def issues(a):
        r, _ = ctx(a)
        return page([{**i, "state": "closed"} for i in r["issues"]], a)

    def comments(a):
        r, rest = ctx(a)
        return page(r["comments"][int(rest.split("/")[1])], a)

    def timeline(a):
        r, rest = ctx(a)
        return page(r["timeline"].get(int(rest.split("/")[1]), []), a)

    def pulls(a):
        r, _ = ctx(a)
        return page(r["pulls"], a)

    def pr_detail(a):
        r, rest = ctx(a)
        return {
            "title": "T",
            "body": "B",
            "user": {"login": "someone"},
            **r["pr"][int(rest.split("/")[1])],
        }

    def pr_files(a):
        r, rest = ctx(a)
        n = int(rest.split("/")[1])
        return page(
            [
                {
                    "filename": f"f{i}.py",
                    "status": "modified",
                    "patch": "@@ -1 +1 @@ SECRET-DIFF",
                    "blob_url": "https://x/blob",
                    "raw_url": "https://x/raw",
                    "contents_url": "https://x/c",
                }
                for i in range(r["files"][n])
            ],
            a,
        )

    def pr_commits(a):
        r, rest = ctx(a)
        n = int(rest.split("/")[1])
        return page(
            [
                {
                    "sha": f"c{i}",
                    "parents": [{"sha": "p", "url": "u"}],
                    "author": {"login": "a"},
                    "commit": {
                        "message": "SECRET-MESSAGE",
                        "author": {"name": "N", "email": "e@x", "date": "d1"},
                        "committer": {"name": "N", "date": "d2"},
                    },
                }
                for i in range(r["pr"][n]["commits"])
            ],
            a,
        )

    def graphql(a):
        q = next(x[6:] for x in a if x.startswith("query="))
        node = re.search(r'node\(id: "([^"]+)"', q).group(1)
        repo = "{}/{}".format(
            *re.search(r'owner: "([^"]+)", name: "([^"]+)"', q).groups()
        )
        nodes = world[repo]["edits"][node]
        return {
            "data": {
                "repository": {"nameWithOwner": repo},
                "node": {
                    "databaseId": 1,
                    "userContentEdits": {
                        "nodes": nodes,
                        "pageInfo": {"hasNextPage": False, "endCursor": None},
                    },
                },
            }
        }

    def rest(pattern, fn):
        gh.add(
            lambda a: bool(re.fullmatch(pattern, a[2] if len(a) > 2 else "")),
            payload=fn,
        )

    rest(r"repos/[^/]+/[^/]+", meta)
    rest(r"repos/[^/]+/[^/]+/issues", issues)
    rest(r"repos/[^/]+/[^/]+/issues/\d+/comments", comments)
    rest(r"repos/[^/]+/[^/]+/issues/\d+/timeline", timeline)
    rest(r"repos/[^/]+/[^/]+/pulls", pulls)
    rest(r"repos/[^/]+/[^/]+/pulls/\d+", pr_detail)
    rest(r"repos/[^/]+/[^/]+/pulls/\d+/files", pr_files)
    rest(r"repos/[^/]+/[^/]+/pulls/\d+/commits", pr_commits)
    gh.add(lambda a: a[2] == "graphql", payload=graphql)
    return gh


def setup(tmp_path, repos):
    root = tmp_path / "estimation"
    root.mkdir(exist_ok=True)
    shutil.copy(POLICY, root / "policy.json")
    survey = root / "dataset" / "pending" / "survey.json"
    survey.parent.mkdir(parents=True)
    survey.write_text(
        json.dumps({"in_scope": [r for r in repos if not r.startswith("_")]})
    )
    return root


def go(world, tmp_path, **kw):
    root = setup(tmp_path, world)
    gh = fake_github(world, kw.pop("fail", None))
    summary = acquire.run(
        runner=gh, sleeper=lambda s: None, root=root, bound=kw.pop("bound", 3)
    )
    return summary, root, gh


def drive_acquire():
    """Used by test_gh_calls: run the whole acquisition through a validating harness."""
    with tempfile.TemporaryDirectory() as tmp:
        world = {PUB: make_repo()}
        root = setup(Path(tmp), world)
        gh = fake_github(world)
        acquire.run(runner=gh, sleeper=lambda s: None, root=root, bound=3)
    return gh


def raw(root, repo, vis="public"):
    base = "dataset" if vis == "public" else "local"
    return root / base / "pending" / "raw" / repo.replace("/", "__")


def test_pull_request_with_250_files_yields_all_250_paths(tmp_path):
    _, root, _ = go({PUB: make_repo()}, tmp_path)
    files = acquire.load_pages(raw(root, PUB), "pull_files", "files-60-")
    assert len(files) == 250
    index = acquire.load_pages(raw(root, PUB), "index")[0]
    assert index["pull_requests"]["60"] == {
        "changed_files": 250,
        "paths_acquired": 250,
        "files_truncated": False,
        "commits_acquired": 1,
    }


def test_unused_fields_are_not_stored_but_paths_counts_and_commit_times_are(tmp_path):
    _, root, _ = go({PUB: make_repo()}, tmp_path)
    folder = raw(root, PUB)
    files = acquire.load_pages(folder, "pull_files", "files-62-")
    assert [f["filename"] for f in files] == ["f0.py", "f1.py", "f2.py"] and files[0][
        "status"
    ] == "modified"
    assert all(
        not ({"patch", "blob_url", "raw_url", "contents_url"} & set(f)) for f in files
    )
    commit = acquire.load_pages(folder, "pull_commits", "commits-60-")[0]
    assert commit == {
        "sha": "c0",
        "parents": [{"sha": "p"}],
        "commit": {"author": {"date": "d1"}, "committer": {"date": "d2"}},
    }
    detail = acquire.load_pages(folder, "pull_detail", "pull-60")[0]
    assert (
        detail["changed_files"] == 250
        and detail["head"] == {"ref": "feature/x"}
        and "user" not in detail
    )
    stored = "".join(
        p.read_text()
        for kind in ("pull_files", "pull_commits", "pull_detail")
        for p in (folder / kind).glob("*.json")
    )
    assert (
        "SECRET-DIFF" not in stored
        and "SECRET-MESSAGE" not in stored
        and "e@x" not in stored
    )
    reduced = acquire.load_pages(folder, "index")[0]["reduced_fields"]
    assert set(reduced) == {"pulls", "pull_detail", "pull_files", "pull_commits"}


def test_files_truncated_flag_on_cap_and_on_short_path_count(tmp_path):
    summary, root, _ = go({PUB: make_repo()}, tmp_path)
    index = acquire.load_pages(raw(root, PUB), "index")[0]
    assert (
        index["pull_requests"]["61"]["files_truncated"] is True
    )  # changed_files is 3000
    assert index["pull_requests"]["62"]["files_truncated"] is True  # 3 of 5 paths
    assert index["pull_requests"]["62"]["paths_acquired"] == 3
    assert summary["repositories"][0]["items"]["files_truncated"] == 2


def test_every_merged_pull_request_is_expanded_not_only_linked_ones(tmp_path):
    summary, root, _ = go({PUB: make_repo()}, tmp_path)
    index = acquire.load_pages(raw(root, PUB), "index")[0]
    assert sorted(index["pull_requests"], key=int) == [
        "60",
        "61",
        "62",
        "64",
    ]  # 63 is not merged
    for n in (60, 61, 62, 64):
        assert acquire.load_pages(raw(root, PUB), "pull_commits", f"commits-{n}-")
        assert acquire.load_pages(raw(root, PUB), "pull_files", f"files-{n}-")
    items = summary["repositories"][0]["items"]
    assert items["merged_pull_requests"] == items["pull_requests_expanded"] == 4


def test_summary_counts_files_per_kind_as_stored(tmp_path):
    summary, root, _ = go({PUB: make_repo()}, tmp_path)
    entry = summary["repositories"][0]
    for kind, count in entry["files"].items():
        on_disk = [p for p in (raw(root, PUB) / kind).glob("*.json")]
        assert count == len(on_disk), kind
    assert (
        entry["items"]["issues"] == 3 and entry["items"]["closed_issues"] == 2
    )  # issues counts the pull request entry


def test_link_candidates_by_timeline_branch_and_keyword(tmp_path):
    _, root, _ = go({PUB: make_repo()}, tmp_path)
    index = acquire.load_pages(raw(root, PUB), "index")[0]
    # 60: timeline; 61: branch me/issue-1-thing; 62: closing keyword; 63 is not merged; 64 names another repo/issue
    assert index["candidates"] == {"1": [60, 61, 62]}
    assert index["claimed_issues"] == {"1": [12]}
    assert index["closed_issues"] == [1, 2]  # the pull request entry is not an issue


def test_truncated_comment_enumeration_fails_with_a_named_error(tmp_path):
    world = {PUB: make_repo()}
    world[PUB]["issues"][0]["comments"] = 150  # declared, but only 2 come back
    with pytest.raises(acquire.TruncatedEnumeration):
        go(world, tmp_path)


def test_retry_bound_is_read_from_policy_and_enforced(tmp_path):
    root = setup(tmp_path, {PUB: make_repo()})
    policy = json.loads(POLICY.read_text())
    policy["acquisition_retry_bound"]["illustration"] = 2
    (root / "policy.json").write_text(json.dumps(policy))
    gh = fake_github({PUB: make_repo()}, fail="/comments")
    with pytest.raises(acquire.RetriesExhausted):
        acquire.run(
            runner=gh, sleeper=lambda s: None, root=root
        )  # bound comes from the file
    attempts = [c for c in gh.calls if c[2].endswith("/comments")]
    assert len(attempts) == 2


def test_stored_pages_hash_newline_whitespace_and_size(tmp_path):
    _, root, _ = go({PUB: make_repo()}, tmp_path)
    pages = list(raw(root, PUB).rglob("*.json"))
    assert pages
    for p in pages:
        data = p.read_bytes()
        assert data.endswith(b"\n") and not data.endswith(b"\n\n")
        assert all(not line.endswith((b" ", b"\t")) for line in data.split(b"\n"))
        assert len(data) < 1000 * 1024
        assert (
            p.with_name(p.name + ".sha256").read_text()
            == hashlib.sha256(data).hexdigest() + "\n"
        )
    # the trailing spaces of the claim comment body are inside a JSON string, not at a line end
    assert "claim" in (raw(root, PUB) / "comments" / "comments-1-p001.json").read_text()


def test_oversize_page_is_split_and_reassembled(tmp_path, monkeypatch):
    monkeypatch.setattr(acquire, "RAW_LIMIT", 3000)
    world = {PUB: make_repo()}
    world[PUB]["comments"][1] = [
        comment(11, "x" * 1800),
        comment(12, "<!-- sc:issue:claim --> " + "y" * 1800),
    ]
    _, root, _ = go(world, tmp_path)
    parts = sorted((raw(root, PUB) / "comments").glob("comments-1-p001*.json"))
    assert len(parts) >= 2 and all("-s" in p.name for p in parts)
    assert all(len(p.read_bytes()) <= 3000 for p in parts)
    assert [
        c["id"] for c in acquire.load_pages(raw(root, PUB), "comments", "comments-1-")
    ] == [11, 12]


def test_single_item_over_the_limit_is_an_error(monkeypatch):
    monkeypatch.setattr(acquire, "RAW_LIMIT", 50)
    with pytest.raises(acquire.AcquireError):
        acquire.split_items([{"a": "x" * 500}], 50)


def test_load_pages_detects_a_changed_page(tmp_path):
    _, root, _ = go({PUB: make_repo()}, tmp_path)
    p = raw(root, PUB) / "comments" / "comments-1-p001.json"
    p.write_text(p.read_text().replace("hello", "HELLO"))
    with pytest.raises(acquire.AcquireError):
        acquire.load_pages(raw(root, PUB), "comments", "comments-1-")


def test_non_public_repository_goes_local_and_summary_holds_counts_only(tmp_path):
    world = {PUB: make_repo(), PRIV: make_repo("private")}
    summary, root, _ = go(world, tmp_path)
    assert raw(root, PRIV, "non_public").exists() and not raw(root, PRIV).exists()
    assert raw(root, PUB).exists()
    text = (root / "dataset" / "pending" / "acquire-summary.json").read_text()
    assert all(
        isinstance(v, int)
        for e in summary["repositories"]
        for part in ("files", "items")
        for v in e[part].values()
    )
    assert "hello" not in text and "sc:issue:claim" not in text  # no comment text
    committed_queries = json.loads(
        (root / "dataset" / "pending" / "queries.json").read_text()
    )
    assert list(committed_queries) == [PUB]
    assert PRIV in json.loads(
        (root / "local" / "pending" / "queries-local.json").read_text()
    )


def test_claim_edit_history_is_stored_for_claim_comments_only(tmp_path):
    _, root, _ = go({PUB: make_repo()}, tmp_path)
    edits = list((raw(root, PUB) / "claim_edits").glob("*.json"))
    assert [p.name for p in edits] == ["edits-12-p001.json"]


def test_query_text_is_recorded_per_kind(tmp_path):
    _, root, _ = go({PUB: make_repo()}, tmp_path)
    q = json.loads((root / "dataset" / "pending" / "queries.json").read_text())[PUB]
    assert {
        "issues",
        "comments",
        "pulls",
        "timeline",
        "pull_detail",
        "pull_files",
        "pull_commits",
        "claim_edits",
    } <= set(q)
    assert (
        "gh api repos/<repo>/issues/<n>/comments --method GET -f per_page=100 -f page=<p>"
        in q["comments"]
    )
    assert 'node(id: "<id>")' in q["claim_edits"][0]


def test_no_call_writes_to_github(tmp_path):
    _, _, gh = go({PUB: make_repo()}, tmp_path)
    assert gh.calls
    assert all(
        c[0] == "gh" and (c[2] == "graphql" or "GET" in c)
        for c in gh.calls
        if c[1] == "api"
    )


def test_visibility_router_is_used_for_every_write(tmp_path):
    world = {PRIV: make_repo("private")}
    _, root, _ = go(world, tmp_path)
    assert not (root / "dataset" / "pending" / "raw").exists()
    assert visibility.pending_root("non_public", root).joinpath("raw").exists()


def test_public_timeline_redacts_cross_references_from_non_public_repositories(
    tmp_path,
):
    world = {PUB: make_repo(), PRIV: make_repo("private")}
    _, root, _ = go(world, tmp_path)
    committed = "".join(
        p.read_text() for p in (raw(root, PUB) / "timeline").glob("*.json")
    )
    assert (
        "PRIVATE-TITLE" not in committed
        and "PRIVATE-BODY" not in committed
        and "UNKNOWN-ORIGIN" not in committed
    )
    assert PRIV not in committed
    assert "PUBLIC-TITLE" in committed  # a public repository's cross reference is kept
    events = acquire.load_pages(raw(root, PUB), "timeline", "timeline-1-")
    redacted = [e for e in events if "redacted" in e.get("source", {})]
    # non-public IronbellyOrg repository, a repository outside the organisation (never queried), unknown origin
    assert len(redacted) == 3
    assert next(e for e in redacted if e["id"] == 7)["created_at"] == "c1"
    # the same events stay whole in the non-public repository's own local copy (it is not committed)
    local = "".join(
        p.read_text()
        for p in (raw(root, PRIV, "non_public") / "timeline").glob("*.json")
    )
    assert "PRIVATE-TITLE" in local
    assert "PRIVATE-TITLE" not in "".join(
        p.read_text() for p in (root / "dataset").rglob("*") if p.is_file()
    )


def test_linking_still_uses_same_repository_references_after_redaction(tmp_path):
    _, root, _ = go({PUB: make_repo(), PRIV: make_repo("private")}, tmp_path)
    assert acquire.load_pages(raw(root, PUB), "index")[0]["candidates"] == {
        "1": [60, 61, 62]
    }


def test_waits_for_the_hourly_reset_when_few_calls_remain(tmp_path, monkeypatch):
    monkeypatch.setattr(acquire, "BUDGET_CHECK_EVERY", 5)
    waits = []
    world = {PUB: make_repo(), "_remaining": 50, "_reset": 1500}
    root = setup(tmp_path, world)
    gh = fake_github(world)
    acquire.run(runner=gh, sleeper=waits.append, root=root, bound=3, clock=lambda: 1000)
    assert 505 in waits  # reset 1500 - now 1000, plus 5 seconds
    includes = [c for c in gh.calls if "--include" in c]
    assert includes and all(
        c[2] == f"repos/{PUB}" for c in includes
    )  # the budget check names its repository


def test_does_not_wait_when_plenty_remain(tmp_path, monkeypatch):
    monkeypatch.setattr(acquire, "BUDGET_CHECK_EVERY", 5)
    waits = []
    world = {PUB: make_repo(), "_remaining": 4000, "_reset": 1500}
    root = setup(tmp_path, world)
    acquire.run(
        runner=fake_github(world),
        sleeper=waits.append,
        root=root,
        bound=3,
        clock=lambda: 1000,
    )
    assert not [w for w in waits if w >= 5]


def test_rerun_clears_stale_pages_of_the_repository(tmp_path):
    _, root, _ = go({PUB: make_repo()}, tmp_path)
    stale = raw(root, PUB) / "comments" / "comments-1-p001-s01.json"
    stale.write_text("[]\n")
    stale.with_name(stale.name + ".sha256").write_text(
        hashlib.sha256(b"[]\n").hexdigest() + "\n"
    )
    world = {PUB: make_repo()}
    acquire.run(runner=fake_github(world), sleeper=lambda s: None, root=root, bound=3)
    assert not stale.exists()
    assert [
        c["id"] for c in acquire.load_pages(raw(root, PUB), "comments", "comments-1-")
    ] == [11, 12]
