import json
import re
import shutil
from pathlib import Path

import pytest

from superclaude.cli.estimate import survey
from tests.estimate.conftest import GhHarness

REPO_ROOT = Path(__file__).resolve().parents[2]
POLICY = REPO_ROOT / ".dev" / "estimation" / "policy.json"
IC = "IronbellyOrg/IronClaude"


def make_world(extra=None):
    """A small recorded GitHub: one public repo with claims, one private, one public without claims."""
    world = {
        IC: {
            "vis": "public",
            "claims": [(721, "closed"), (722, "open"), (700, "closed")],
            "closed": {721: True, 700: False, 5: True},
            "typed": {721, 5},
            "fields": {721: True, 700: False, 5: True},
        },
        "IronbellyOrg/priv": {
            "vis": "private",
            "claims": [(9, "closed")],
            "closed": {9: True},
            "typed": {9},
            "fields": {9: True},
        },
        "IronbellyOrg/empty": {
            "vis": "public",
            "claims": [],
            "closed": {1: False},
            "typed": set(),
            "fields": {},
        },
    }
    world.update(extra or {})
    return world


def build_harness(world, fail=(), fields_fail=False):
    gh = GhHarness()

    def repo_list(args):
        return [{"nameWithOwner": r} for r in world]

    def repo_meta(args):
        repo = args[2][len("repos/") :]
        return {"visibility": world[repo]["vis"], "archived": False}

    def search(args):
        repo = args[args.index("--repo") + 1]
        limit = int(args[args.index("--limit") + 1])
        return [{"number": n, "state": s} for n, s in world[repo]["claims"][:limit]]

    def graphql(args):
        q = next(x[6:] for x in args if x.startswith("query="))
        repo = "{}/{}".format(
            *re.search(r'owner: "([^"]+)", name: "([^"]+)"', q).groups()
        )
        after = re.search(r'after: "(\d+)"', q)
        start = int(after.group(1)) if after else 0
        nums = list(world[repo]["closed"])
        chunk = nums[start : start + 100]
        nodes = [
            {
                "number": n,
                "issueType": {"name": "Task"} if n in world[repo]["typed"] else None,
            }
            for n in chunk
        ]
        more = start + 100 < len(nums)
        return {
            "data": {
                "repository": {
                    "issues": {
                        "nodes": nodes,
                        "pageInfo": {
                            "hasNextPage": more,
                            "endCursor": str(start + 100),
                        },
                    }
                }
            }
        }

    def fields(args):
        m = re.match(r"repos/([^/]+/[^/]+)/issues/(\d+)/issue-field-values", args[2])
        repo, n = m.group(1), int(m.group(2))
        return (
            [{"issue_field_name": "Complexity"}]
            if world[repo]["fields"].get(n)
            else [{"issue_field_name": "Priority"}]
        )

    for repo in fail:
        gh.add(
            lambda a, r=repo: (
                a[1:3] == ["search", "issues"] and a[a.index("--repo") + 1] == r
            ),
            1,
            "HTTP 502",
        )
    if fields_fail:
        gh.add("issue-field-values", 1, "HTTP 404")
    gh.add("repo list", payload=repo_list)
    gh.add(lambda a: a[1:3] == ["search", "issues"], payload=search)
    gh.add(lambda a: a[2] == "graphql", payload=graphql)
    gh.add("issue-field-values", payload=fields)
    gh.add(lambda a: re.fullmatch(r"repos/[^/]+/[^/]+", a[2] or ""), payload=repo_meta)
    return gh


def run_survey(world, tmp_path, **kw):
    root = tmp_path / "estimation"
    root.mkdir(exist_ok=True)
    shutil.copy(POLICY, root / "policy.json")
    gh = build_harness(
        world, **{k: v for k, v in kw.items() if k in ("fail", "fields_fail")}
    )
    sleeps = []
    doc = survey.run(
        runner=gh,
        sleeper=sleeps.append,
        now=lambda: "2026-11-30T12:00:00Z",
        root=root,
        bound=kw.get("bound"),
    )
    return doc, root, gh, sleeps


def drive_survey():
    """Used by test_gh_calls: run the whole survey through a validating harness and return it."""
    import tempfile

    world = make_world()
    gh = build_harness(world)
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        shutil.copy(POLICY, root / "policy.json")
        survey.run(runner=gh, sleeper=lambda s: None, now=lambda: "t", root=root)
    return gh


def entry(doc, repo):
    return next(e for e in doc["repositories"] if e["repository"] == repo)


def test_counts_scope_and_privacy_split(tmp_path):
    doc, root, gh, _ = run_survey(make_world(), tmp_path)
    assert doc["recall_check"] == "found" and doc["complexity_endpoint"] == "VERIFIED"
    assert doc["in_scope"] == [IC, "IronbellyOrg/priv"]
    assert doc["out_of_scope"] == [
        {"repository": "IronbellyOrg/empty", "claim_issues": 0}
    ]
    ic = entry(doc, IC)
    assert (
        ic["claim_issues"],
        ic["claim_issues_closed"],
        ic["closed_issues"],
        ic["typed_closed_issues"],
    ) == (3, 2, 3, 2)
    assert ic["complexity_field_filled"] == 2 and ic["cap_reached"] is False
    assert ic["claim_issue_numbers"] == [700, 721]  # closed claimed issues only (N-3)
    priv = entry(doc, "IronbellyOrg/priv")
    assert "claim_issue_numbers" not in priv and priv["claim_issues_closed"] == 1
    committed = (root / "dataset" / "pending" / "survey.json").read_text()
    assert (
        '"read_time": "2026-11-30T12:00:00Z"' in committed
        and committed.count("read_time") == 1
    )
    local = json.loads((root / "local" / "pending" / "survey-local.json").read_text())
    assert local["repositories"] == [
        {"repository": "IronbellyOrg/priv", "claim_issue_numbers": [9]}
    ]
    assert local["read_time"] == "2026-11-30T12:00:00Z"
    assert committed.endswith("}\n")


def test_every_repository_is_listed_with_all_fields(tmp_path):
    doc, *_ = run_survey(make_world(), tmp_path)
    assert [e["repository"] for e in doc["repositories"]] == sorted(make_world())
    for e in doc["repositories"]:
        for key in (
            "claim_issues",
            "claim_issues_closed",
            "closed_issues",
            "typed_closed_issues",
            "complexity_field_filled",
            "cap_reached",
            "visibility",
        ):
            assert key in e


def test_repository_without_claims_is_out_of_scope_with_zero(tmp_path):
    doc, *_ = run_survey(make_world(), tmp_path)
    e = entry(doc, "IronbellyOrg/empty")
    assert e["claim_issues"] == 0 and e["complexity_field_filled"] is None
    assert e["claim_issue_numbers"] == []


def test_search_cap_is_flagged(tmp_path):
    big = [(721, "closed")] + [
        (n, "closed") for n in range(1, 1500)
    ]  # the CLI returns only the first 1000
    world = make_world(
        {
            IC: {
                "vis": "public",
                "claims": big,
                "closed": {1: False},
                "typed": set(),
                "fields": {},
            }
        }
    )
    doc, _, gh, sleeps = run_survey(world, tmp_path)
    e = entry(doc, IC)
    assert e["cap_reached"] is True and e["claim_issues"] == 1000
    assert survey.SEARCH_PAUSE_SECONDS in sleeps  # throttled before each search
    assert entry(doc, "IronbellyOrg/priv")["cap_reached"] is False


def test_the_repository_list_cap_is_recorded_and_not_reached_for_a_short_list(tmp_path):
    doc, *_ = run_survey(make_world(), tmp_path)
    assert doc["repository_list_cap"] == {"limit": 200, "reached": False}
    assert survey.cap_warning(doc) is None


def test_a_full_repository_list_is_recorded_as_cut_and_warned_about():
    full = [f"IronbellyOrg/r{i}" for i in range(survey.REPO_LIST_LIMIT)]
    cap = survey.repository_list_cap(full)
    assert cap == {"limit": 200, "reached": True}
    assert survey.repository_list_cap(full[:-1])["reached"] is False
    line = survey.cap_warning({"repository_list_cap": cap})
    assert "limit of 200" in line and "may be incomplete" in line


def test_the_survey_command_prints_the_cap_warning(monkeypatch):
    from click.testing import CliRunner

    from superclaude.cli.main import main

    doc = {
        "in_scope": ["a"],
        "out_of_scope": [],
        "unreadable": [],
        "recall_check": "found",
        "complexity_endpoint": "VERIFIED",
        "repository_list_cap": {"limit": 200, "reached": True},
    }
    monkeypatch.setattr(survey, "run", lambda: doc)
    result = CliRunner().invoke(main, ["estimate", "survey"])
    assert result.exit_code == 0, result.output
    assert "reached its limit of 200" in result.output
    doc["repository_list_cap"]["reached"] = False
    quiet = CliRunner().invoke(main, ["estimate", "survey"])
    assert "limit of" not in quiet.output


def test_unreadable_repository_is_listed_with_its_error(tmp_path):
    doc, _, gh, sleeps = run_survey(
        make_world(), tmp_path, fail=["IronbellyOrg/empty"], bound=3
    )
    e = entry(doc, "IronbellyOrg/empty")
    assert "HTTP 502" in e["error"] and "claim_issues" not in e
    assert doc["unreadable"] == [
        {"repository": "IronbellyOrg/empty", "error": e["error"]}
    ]
    assert "IronbellyOrg/empty" not in doc["in_scope"]
    attempts = [
        c
        for c in gh.calls
        if c[1:3] == ["search", "issues"] and "IronbellyOrg/empty" in c
    ]
    assert len(attempts) == 3  # the retry bound


def test_a_non_public_repository_without_claims_or_unreadable_is_not_named_publicly(
    tmp_path,
):
    world = make_world(
        {
            "IronbellyOrg/secret-quiet": {
                "vis": "private",
                "claims": [],
                "closed": {1: False},
                "typed": set(),
                "fields": {},
            },
            "IronbellyOrg/secret-broken": {
                "vis": "private",
                "claims": [(3, "closed")],
                "closed": {3: True},
                "typed": {3},
                "fields": {3: True},
            },
        }
    )
    doc, root, *_ = run_survey(
        world, tmp_path, fail=["IronbellyOrg/secret-broken"], bound=1
    )
    public_text = (root / "dataset" / "pending" / "survey.json").read_text()
    assert "secret-quiet" not in public_text and "secret-broken" not in public_text
    assert "HTTP 502" not in public_text  # no error text of a non-public repository
    assert doc["non_public_not_listed"] == {"without_claims": 1, "unreadable": 1}
    assert doc["unreadable"] == [] and doc["out_of_scope"] == [
        {"repository": "IronbellyOrg/empty", "claim_issues": 0}
    ]
    # a non-public repository that holds claims stays, with counts only (no issue numbers)
    priv = entry(doc, "IronbellyOrg/priv")
    assert priv["claim_issues"] == 1 and "claim_issue_numbers" not in priv
    local = json.loads((root / "local" / "pending" / "survey-local.json").read_text())
    rows = local["not_listed_in_public"]
    assert sorted(r["repository"] for r in rows) == [
        "IronbellyOrg/secret-broken",
        "IronbellyOrg/secret-quiet",
    ]
    assert any("HTTP 502" in r.get("error", "") for r in rows)


def test_retry_bound_comes_from_policy(tmp_path):
    root = tmp_path / "e"
    root.mkdir()
    policy = json.loads(POLICY.read_text())
    policy["acquisition_retry_bound"]["illustration"] = 2
    (root / "policy.json").write_text(json.dumps(policy))
    assert survey.retry_bound(root) == 2


def test_recall_check_not_found_stops_and_writes_nothing(tmp_path):
    world = make_world()
    world[IC]["claims"] = [(700, "closed")]
    with pytest.raises(survey.RecallCheckFailed):
        run_survey(world, tmp_path)
    assert not (tmp_path / "estimation" / "dataset").exists()


def test_recall_check_failure_to_run_is_the_same_named_error(tmp_path):
    with pytest.raises(survey.RecallCheckFailed):
        run_survey(make_world(), tmp_path, fail=[IC], bound=1)


def test_no_in_scope_repository_stops(tmp_path):
    world = {
        "IronbellyOrg/empty": make_world()["IronbellyOrg/empty"],
        IC: make_world()[IC],
    }
    gh_world = dict(world)
    # recall passes (IronClaude has 721) but the repository list leaves IronClaude out
    gh = build_harness(gh_world)
    gh.routes.insert(0, ("repo list", 0, [{"nameWithOwner": "IronbellyOrg/empty"}]))
    root = tmp_path / "e"
    root.mkdir()
    shutil.copy(POLICY, root / "policy.json")
    with pytest.raises(survey.NoInScopeRepositories):
        survey.run(runner=gh, sleeper=lambda s: None, now=lambda: "t", root=root)


def test_unverified_complexity_endpoint_leaves_counts_null(tmp_path):
    doc, *_ = run_survey(make_world(), tmp_path, fields_fail=True, bound=1)
    assert doc["complexity_endpoint"] == "UNVERIFIED"
    assert entry(doc, IC)["complexity_field_filled"] is None


def test_closed_issues_are_paginated_in_full(tmp_path):
    world = make_world()
    world[IC]["closed"] = {n: False for n in range(1, 250)}
    world[IC]["closed"][721] = True
    doc, *_ = run_survey(world, tmp_path)
    assert entry(doc, IC)["closed_issues"] == 250
