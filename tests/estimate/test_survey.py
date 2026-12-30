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
    assert doc["in_scope"] == [IC]  # the public file names public repositories only
    assert doc["out_of_scope"] == [
        {"repository": "IronbellyOrg/empty", "claim_issues": 0}
    ]
    assert doc["non_public"] == {
        "claim_issues": 1,
        "claim_issues_closed": 1,
        "closed_issues": 1,
        "typed_closed_issues": 1,
        "complexity_field_filled": 1,
        "cap_reached": False,
        "unreadable": 0,
    }
    ic = entry(doc, IC)
    assert (
        ic["claim_issues"],
        ic["claim_issues_closed"],
        ic["closed_issues"],
        ic["typed_closed_issues"],
    ) == (3, 2, 3, 2)
    assert ic["complexity_field_filled"] == 2 and ic["cap_reached"] is False
    assert ic["claim_issue_numbers"] == [700, 721]  # closed claimed issues only (N-3)
    assert not [e for e in doc["repositories"] if e["repository"].endswith("/priv")]
    committed = (root / "dataset" / "pending" / "survey.json").read_text()
    assert "priv" not in committed
    assert (
        '"read_time": "2026-11-30T12:00:00Z"' in committed
        and committed.count("read_time") == 1
    )
    local = json.loads((root / "local" / "pending" / "survey-local.json").read_text())
    assert local["in_scope"] == ["IronbellyOrg/priv"]
    assert local["repositories"] == [
        {"repository": "IronbellyOrg/priv", "claim_issue_numbers": [9]}
    ]
    [row] = local["entries"]
    assert row["repository"] == "IronbellyOrg/priv" and row["claim_issues_closed"] == 1
    assert local["read_time"] == "2026-11-30T12:00:00Z"
    assert committed.endswith("}\n")


def test_every_repository_is_listed_with_all_fields(tmp_path):
    doc, *_ = run_survey(make_world(), tmp_path)
    public = sorted(r for r in make_world() if not r.endswith("/priv"))
    assert [e["repository"] for e in doc["repositories"]] == public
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
    assert doc["non_public"]["cap_reached"] is False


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
    assert "priv" not in public_text  # no non-public repository is named at all
    assert doc["non_public"]["unreadable"] == 1
    assert doc["non_public"]["claim_issues"] == 1  # counts of the readable ones only
    assert doc["unreadable"] == [] and doc["out_of_scope"] == [
        {"repository": "IronbellyOrg/empty", "claim_issues": 0}
    ]
    local = json.loads((root / "local" / "pending" / "survey-local.json").read_text())
    rows = local["entries"]
    assert sorted(r["repository"] for r in rows) == [
        "IronbellyOrg/priv",
        "IronbellyOrg/secret-broken",
        "IronbellyOrg/secret-quiet",
    ]
    assert any("HTTP 502" in r.get("error", "") for r in rows)


def test_scope_of_joins_the_public_and_the_local_survey(tmp_path):
    doc, root, *_ = run_survey(make_world(), tmp_path)
    local_path = root / "local" / "pending" / "survey-local.json"
    in_scope, vis_of = survey.scope_of(doc, local_path)
    assert in_scope == [IC, "IronbellyOrg/priv"]
    assert vis_of[IC] == "public" and vis_of["IronbellyOrg/priv"] == "non_public"
    # without the local file only the public repositories are in scope
    assert survey.scope_of(doc, tmp_path / "absent.json")[0] == [IC]
    # an older local file without `in_scope` falls back to the rows of `repositories`
    old = tmp_path / "old.json"
    old.write_text(json.dumps({"repositories": [{"repository": "IronbellyOrg/x"}]}))
    assert survey.scope_of(doc, old)[0] == [IC, "IronbellyOrg/x"]


def test_non_public_totals_add_the_readable_rows_and_count_the_unreadable():
    rows = [
        {
            "claim_issues": 2,
            "claim_issues_closed": 1,
            "closed_issues": 5,
            "typed_closed_issues": 3,
            "complexity_field_filled": None,
            "cap_reached": False,
        },
        {
            "claim_issues": 1,
            "claim_issues_closed": 1,
            "closed_issues": 2,
            "typed_closed_issues": 1,
            "complexity_field_filled": 2,
            "cap_reached": True,
        },
        {"error": "HTTP 502"},
    ]
    assert survey.non_public_totals(rows) == {
        "claim_issues": 3,
        "claim_issues_closed": 2,
        "closed_issues": 7,
        "typed_closed_issues": 4,
        "complexity_field_filled": 2,
        "cap_reached": True,
        "unreadable": 1,
    }
    assert survey.non_public_totals([])["complexity_field_filled"] is None


def test_the_summary_line_counts_public_and_non_public_unreadable():
    doc = {
        "in_scope": ["a"],
        "out_of_scope": [],
        "unreadable": [{"repository": "b"}],
        "non_public": {"unreadable": 2},
        "recall_check": "found",
        "complexity_endpoint": "VERIFIED",
    }
    assert "unreadable: 1 public and 2 non-public" in survey.summary_line(doc)
    del doc["non_public"]
    assert "unreadable: 1 public and 0 non-public" in survey.summary_line(doc)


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


@pytest.mark.parametrize(("remaining", "made"), [(5000, 3), (202, 2)])
def test_the_field_reads_of_one_repository_are_bounded(monkeypatch, remaining, made):
    """C-0509: a fixed limit, and the floor of remaining calls, both mark the count."""
    monkeypatch.setattr(survey, "FIELD_CALL_LIMIT", 3)
    monkeypatch.setattr(survey, "BUDGET_FLOOR", 2 if remaining == 5000 else 200)
    if remaining == 202:
        monkeypatch.setattr(survey, "FIELD_CALL_LIMIT", 1000)
    harness = GhHarness().add(
        "--include", payload=f"x-ratelimit-remaining: {remaining}\n\n{{}}"
    )
    gh = survey.Gh(harness, lambda s: None, 1)
    wanted = 5 if remaining == 5000 else 300
    assert survey.field_call_allowance(gh, "IronbellyOrg/x", wanted) == made


def test_a_field_reply_that_is_not_a_list_is_that_repositorys_error():
    harness = GhHarness().add("issue-field-values", payload={"message": "no"})
    gh = survey.Gh(harness, lambda s: None, 1)
    with pytest.raises(survey.SurveyError, match="not a list"):
        survey.field_values(gh, "IronbellyOrg/x", 1)


def test_a_capped_count_is_marked_in_the_entry(monkeypatch):
    monkeypatch.setattr(
        survey,
        "search_claims",
        lambda gh, repo: ([{"number": 1, "state": "closed"}], False),
    )
    monkeypatch.setattr(survey, "closed_issue_counts", lambda gh, repo: ([1, 2, 3], 0))
    monkeypatch.setattr(survey, "FIELD_CALL_LIMIT", 2)
    harness = GhHarness().add("issue-field-values", payload=[])
    gh = survey.Gh(harness, lambda s: None, 1)
    entry, _, _ = survey.survey_repository(
        gh, "IronbellyOrg/x", "public", True, lambda: "now"
    )
    assert entry["complexity_field_capped"] is True
    assert len(harness.calls) == 2


def test_a_non_list_reply_is_recorded_on_the_entry_and_the_cap_reaches_the_total(
    monkeypatch,
):
    monkeypatch.setattr(
        survey,
        "search_claims",
        lambda gh, repo: ([{"number": 1, "state": "closed"}], False),
    )
    monkeypatch.setattr(survey, "closed_issue_counts", lambda gh, repo: ([1, 2, 3], 0))
    bad = survey.Gh(
        GhHarness().add("issue-field-values", payload={"m": 1}), lambda s: None, 1
    )
    entry, _, _ = survey.survey_repository(
        bad, "IronbellyOrg/x", "public", True, lambda: "now"
    )
    assert "not a list" in entry["error"]
    monkeypatch.setattr(survey, "FIELD_CALL_LIMIT", 2)
    good = survey.Gh(
        GhHarness().add("issue-field-values", payload=[]), lambda s: None, 1
    )
    entry, _, _ = survey.survey_repository(
        good, "IronbellyOrg/x", "private", True, lambda: "now"
    )
    assert survey.non_public_totals([entry])["complexity_field_capped"] is True


def test_reads_of_earlier_repositories_count_toward_the_budget_check(monkeypatch):
    monkeypatch.setattr(survey, "BUDGET_FLOOR", 200)
    harness = GhHarness().add("--include", payload="x-ratelimit-remaining: 250\n\n{}")
    gh = survey.Gh(harness, lambda s: None, 1)
    assert survey.field_call_allowance(gh, "IronbellyOrg/a", 150) == 150
    assert harness.calls == []
    gh.field_reads = 150
    assert survey.field_call_allowance(gh, "IronbellyOrg/b", 150) == 50


@pytest.mark.parametrize("probe", [(1, ""), (0, "HTTP/2.0 200 OK\n")])
def test_an_unknown_quota_keeps_reads_within_the_unprobed_share(probe) -> None:
    gh = survey.Gh(lambda argv: probe, lambda s: None, 1)
    assert survey.field_call_allowance(gh, "IronbellyOrg/x", 500) == 200
    gh.field_reads = 150
    assert survey.field_call_allowance(gh, "IronbellyOrg/x", 500) == 50
    gh.field_reads = 900
    assert survey.field_call_allowance(gh, "IronbellyOrg/x", 500) == 0
