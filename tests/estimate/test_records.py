import json
from decimal import Decimal
from pathlib import Path

import pytest

from superclaude.cli.estimate import acquire, records

REPO_ROOT = Path(__file__).resolve().parents[2]
REPO = "IronbellyOrg/IronClaude"
POLICY = json.loads((REPO_ROOT / ".dev" / "estimation" / "policy.json").read_text())


def claim_body(hours="8 hours", complexity="medium"):
    return f"## Claimed\n\n- **Effort estimate:** {hours}\n- **Complexity:** {complexity}\n\n<!-- sc:issue:claim -->"


def issue(
    n,
    created="2026-01-01T00:00:00Z",
    closed="2026-01-02T00:00:00Z",
    reason="completed",
    comments=1,
    typ="Feature",
):
    return {
        "number": n,
        "html_url": f"https://github.com/{REPO}/issues/{n}",
        "created_at": created,
        "closed_at": closed,
        "state_reason": reason,
        "comments": comments,
        "type": {"name": typ},
    }


def claim(cid, at="2026-01-01T10:00:00Z", body=None, updated=None, user="User"):
    return {
        "id": cid,
        "created_at": at,
        "updated_at": updated or at,
        "body": body or claim_body(),
        "user": {"type": user},
    }


def pr(n, merged="2026-01-02T00:00:00Z", ref="x", body=""):
    return {
        "number": n,
        "merged_at": merged,
        "head": {"ref": ref},
        "body": body,
        "html_url": f"https://x/pull/{n}",
    }


def make_raw(
    tmp_path,
    issues,
    comments=None,
    pulls=(),
    commits=None,
    files=None,
    timeline=None,
    closed=None,
    truncated=(),
):
    """Store a synthetic raw folder with acquire.Store (so pages carry their hashes)."""
    root = tmp_path / "estimation"
    store = acquire.Store(root, {REPO: "public"})
    comments, commits, files, timeline = (
        comments or {},
        commits or {},
        files or {},
        timeline or {},
    )
    store.put(REPO, "issues", "issues-p001", issues)
    for n, cs in comments.items():
        store.put(REPO, "comments", f"comments-{n}-p001", cs)
    store.put(REPO, "pulls", "pulls-list-p001", list(pulls))
    for n, ev in timeline.items():
        store.put(REPO, "timeline", f"timeline-{n}-p001", ev)
    expanded = {}
    for p in pulls:
        n = p["number"]
        store.put(
            REPO, "pull_detail", f"pull-{n}", {"number": n, "html_url": p["html_url"]}
        )
        store.put(
            REPO,
            "pull_files",
            f"files-{n}-p001",
            [{"filename": f} for f in files.get(n, ["a.py"])],
        )
        store.put(
            REPO,
            "pull_commits",
            f"commits-{n}-p001",
            [
                {
                    "sha": "s",
                    "commit": {"author": {"date": d}, "committer": {"date": d}},
                }
                for d in commits.get(n, ["2026-01-01T12:00:00Z"])
            ],
        )
        expanded[str(n)] = {"files_truncated": n in truncated}
    claimed = {
        str(n): [c["id"] for c in cs if "sc:issue:claim" in c["body"]]
        for n, cs in comments.items()
        if any("sc:issue:claim" in c["body"] for c in cs)
    }
    index = {
        "closed_issues": closed or sorted(i["number"] for i in issues),
        "claimed_issues": claimed,
        "pull_requests": expanded,
    }
    store.put(REPO, "index", "index", index)
    return store.folder(REPO)


def run(folder, listed, **kw):
    return records.build(REPO, folder, listed, POLICY, **kw)


def simple(tmp_path, **kw):
    """Issue 1: claimed 10:00, one merged PR (#10, branch issue-1), merged and closed on 2026-01-02."""
    return make_raw(
        tmp_path,
        [issue(1)],
        comments={1: [claim(11)]},
        pulls=[pr(10, ref="me/issue-1-x")],
        **kw,
    )


def test_start_is_the_earliest_event_and_a_tie_names_the_listed_first(tmp_path):
    folder = simple(
        tmp_path, commits={10: ["2026-01-01T10:00:00Z"]}
    )  # first commit == claim time
    rec = run(folder, [1])["records"][0]
    assert (
        rec["start_kind"] == "claim_comment"
        and rec["start_at"] == "2026-01-01T10:00:00Z"
    )
    assert "pre-claim" not in rec["quality_flags"]


def test_pre_claim_and_first_commit_start_flags(tmp_path):
    folder = simple(
        tmp_path, commits={10: ["2026-01-01T08:00:00Z", "2026-01-01T09:00:00Z"]}
    )
    rec = run(folder, [1])["records"][0]
    assert (
        rec["start_kind"] == "first_commit_of_linked_pull_request"
        and rec["start_at"] == "2026-01-01T08:00:00Z"
    )
    assert {"pre-claim", "start=first-commit"} <= set(rec["quality_flags"])
    assert rec["elapsed_hours"] == Decimal("16.000000")  # 08:00 to 00:00 next day
    assert rec["claim_created_at"] == "2026-01-01T10:00:00Z"


def test_claim_comment_with_a_changed_updated_at_is_flagged(tmp_path):
    folder = make_raw(
        tmp_path, [issue(1)], comments={1: [claim(11, updated="2026-01-01T11:00:00Z")]}
    )
    rec = run(folder, [1])["records"][0]
    assert (
        "claim-comment-edited" in rec["quality_flags"]
        and rec["claim_updated_at"] == "2026-01-01T11:00:00Z"
    )


def test_three_link_channels(tmp_path):
    issues = [issue(1), issue(2), issue(3, closed="2026-01-03T00:00:00Z")]
    comments = {n: [claim(10 + n)] for n in (1, 2, 3)}
    pulls = [
        pr(20, ref="issue-1"),  # branch
        pr(21, body="This PR fixes #2 and more"),  # closing keyword
        pr(
            22, merged="2026-01-02T23:59:30Z", ref="plain"
        ),  # closing reference: 30 s before the close
        pr(23, ref="unrelated", body="mentions #3 only"),
    ]  # no channel
    timeline = {
        3: [
            {
                "event": "cross-referenced",
                "source": {"issue": {"number": 22, "pull_request": {}}},
            }
        ]
    }
    out = run(
        make_raw(tmp_path, issues, comments, pulls, timeline=timeline), [1, 2, 3]
    )["records"]
    by = {r["issue_number"]: r["merged_prs"] for r in out}
    assert [(p["number"], p["link_channel"]) for p in by[1]] == [(20, ["branch"])]
    assert [(p["number"], p["link_channel"]) for p in by[2]] == [
        (21, ["closing_keyword"])
    ]
    assert [(p["number"], p["link_channel"]) for p in by[3]] == [
        (22, ["closing_reference"])
    ]


def test_closing_reference_needs_the_timeline_and_the_close_time(tmp_path):
    pulls = [
        pr(22, merged="2026-01-01T20:00:00Z", ref="plain")
    ]  # merged 4 h before the close
    timeline = {
        1: [
            {
                "event": "cross-referenced",
                "source": {"issue": {"number": 22, "pull_request": {}}},
            }
        ]
    }
    rec = run(
        make_raw(tmp_path, [issue(1)], {1: [claim(11)]}, pulls, timeline=timeline), [1]
    )["records"][0]
    assert rec["merged_prs"] == [] and "close-only" in rec["quality_flags"]


@pytest.mark.parametrize(
    "source, linked",
    [
        ({"repository": {"full_name": "Other/repo"}}, False),
        ({"repository_url": "https://api.github.com/repos/Other/repo"}, False),
        ({"repository": {"full_name": REPO.lower()}}, True),
        ({}, True),  # names no repository: counts as this one
    ],
)
def test_closing_reference_ignores_a_cross_reference_of_another_repository(
    tmp_path, source, linked
):
    # pull request 22 of THIS repository merged 30 s before the close and has no other
    # link; the timeline's number 22 comes from the repository named in `source`
    pulls = [pr(22, merged="2026-01-01T23:59:30Z", ref="plain")]
    event = {
        "event": "cross-referenced",
        "source": {"issue": {"number": 22, "pull_request": {}, **source}},
    }
    folder = make_raw(
        tmp_path, [issue(1)], {1: [claim(11)]}, pulls, timeline={1: [event]}
    )
    rec = run(folder, [1])["records"][0]
    assert [p["number"] for p in rec["merged_prs"]] == ([22] if linked else [])


def test_close_only_issue_is_its_own_population(tmp_path):
    rec = run(make_raw(tmp_path, [issue(1)], {1: [claim(11)]}), [1])["records"][0]
    assert (
        rec["end_kind"] == "close"
        and rec["end_at"] == rec["closed_at"]
        and "close-only" in rec["quality_flags"]
    )
    assert rec["elapsed_hours"] == Decimal("14.000000")


def test_end_is_the_last_linked_merge_and_paths_are_kept(tmp_path):
    pulls = [
        pr(10, merged="2026-01-01T20:00:00Z", ref="issue-1"),
        pr(11, merged="2026-01-01T22:00:00Z", ref="issue-1-b"),
    ]
    rec = run(
        make_raw(
            tmp_path, [issue(1)], {1: [claim(11)]}, pulls, files={10: ["b.py", "a.py"]}
        ),
        [1],
    )["records"][0]
    assert (
        rec["end_at"] == "2026-01-01T22:00:00Z"
        and rec["end_kind"] == "last-linked-pr-merge"
    )
    assert rec["merged_prs"][0]["changed_paths"] == ["a.py", "b.py"]
    assert rec["elapsed_hours"] == Decimal("12.000000")


def test_ambiguous_link_gives_a_null_authoritative_end(tmp_path):
    issues = [issue(1), issue(2)]
    pulls = [
        pr(10, ref="issue-1", body="Closes #1 and closes #2")
    ]  # one pull request closes two issues
    out = run(
        make_raw(tmp_path, issues, {1: [claim(11)], 2: [claim(12)]}, pulls), [1, 2]
    )["records"]
    assert all(
        r["end_at"] is None
        and r["end_kind"] == "ambiguous-link"
        and r["elapsed_hours"] is None
        for r in out
    )
    assert all("ambiguous-link" in r["quality_flags"] for r in out)


def test_estimate_longer_than_the_claim_to_close_wall_clock_is_flagged(tmp_path):
    body = claim_body("40 hours")  # claim 10:00, close next day 00:00 = 14 h
    rec = run(make_raw(tmp_path, [issue(1)], {1: [claim(11, body=body)]}), [1])[
        "records"
    ][0]
    assert "estimate-exceeds-wallclock" in rec["quality_flags"] and rec[
        "claim_estimate_hours"
    ] == Decimal("40")


def test_claim_without_parseable_hours_is_rejected_with_a_reason_not_dropped(tmp_path):
    comments = {1: [claim(11, body=claim_body("a few days"))]}
    out = run(make_raw(tmp_path, [issue(1)], comments), [1])
    assert out["records"] == []
    assert [(e["kind"], e["reason"], e["record_key"]) for e in out["ledger"]] == [
        ("rejected", "claim-estimate-unparseable", f"{REPO}#1".lower())
    ]
    assert "comments/comments-1-p*.json#11" == out["ledger"][0]["locator"]


def test_an_estimate_range_is_kept_with_a_flag_and_no_single_hours_value(tmp_path):
    comments = {1: [claim(11, body=claim_body("3-5 hours (research)"))]}
    rec = run(make_raw(tmp_path, [issue(1)], comments), [1])["records"][0]
    assert (
        rec["claim_estimate_hours"] is None and "estimate-range" in rec["quality_flags"]
    )
    assert rec["claim_estimate_source"].endswith("range 3-5 hours")


def test_exclusions_each_get_one_policy_reason_and_the_sum_holds(tmp_path):
    issues = [
        issue(1),
        issue(2, reason="not_planned"),
        issue(3, reason="duplicate"),
        issue(4),
    ]
    comments = {
        1: [claim(11)],
        4: [
            {
                "id": 14,
                "created_at": "2026-01-01T01:00:00Z",
                "updated_at": "x",
                "body": "plain",
                "user": {"type": "User"},
            }
        ],
    }
    out = run(make_raw(tmp_path, issues, comments), [1])
    assert (
        len(out["records"]) + len(out["ledger"]) == 4 == out["report"]["closed_issues"]
    )
    assert sorted((e["reason"]) for e in out["ledger"]) == [
        "duplicate",
        "no-claim-comment",
        "not-planned",
    ]
    assert all(e["reason"] in POLICY["exclusion_reasons"] for e in out["ledger"])
    assert {e["record_key"] for e in out["ledger"]} == {
        f"{REPO}#{n}".lower() for n in (2, 3, 4)
    }


def test_re_claim_and_multiple_assignees_are_flagged_not_dropped(tmp_path):
    comments = {1: [claim(11), claim(12, at="2026-01-01T12:00:00Z")]}
    timeline = {
        1: [
            {"event": "assigned", "assignee": {"login": "a"}},
            {"event": "assigned", "assignee": {"login": "b"}},
        ]
    }
    rec = run(make_raw(tmp_path, [issue(1)], comments, timeline=timeline), [1])[
        "records"
    ][0]
    assert {"re-claim", "multiple-assignees"} <= set(rec["quality_flags"])
    assert rec["claim_created_at"] == "2026-01-01T10:00:00Z"  # the first claim comment


def test_files_truncated_pull_request_flags_the_record(tmp_path):
    rec = run(simple(tmp_path, truncated=(10,)), [1])["records"][0]
    assert "files_truncated" in rec["quality_flags"]


def test_summary_file_cross_check(tmp_path):
    summaries = tmp_path / "issues"
    (summaries / "1").mkdir(parents=True)
    (summaries / "1" / "issue-summary.md").write_text("- Effort estimate: 6 hours\n")
    rec = run(simple(tmp_path), [1], summary_dir=summaries)["records"][0]
    assert "summary-differs" in rec["quality_flags"]  # the claim comment says 8
    assert [s["kind"] for s in rec["sources"]][-1] == "issue_summary_file"
    (summaries / "1" / "issue-summary.md").write_text("- Effort estimate: 8 hours\n")
    assert (
        "summary-differs"
        not in run(simple(tmp_path / "again"), [1], summary_dir=summaries)["records"][
            0
        ]["quality_flags"]
    )


def two_page_comments(tmp_path, claim_text=None):
    """Issue 1 with its discussion on page 1 and the claim comment on page 2."""
    folder = simple(tmp_path)
    store = acquire.Store(tmp_path / "estimation", {REPO: "public"})
    store.put(REPO, "comments", "comments-1-p001", [claim(5, body="just chatting")])
    store.put(
        REPO,
        "comments",
        "comments-1-p002",
        [claim(11, body=claim_text) if claim_text else claim(11)],
    )
    return folder


def test_the_claim_source_hashes_the_page_that_holds_the_claim_comment(tmp_path):
    folder = two_page_comments(tmp_path)
    rec = run(folder, [1])["records"][0]
    source = next(s for s in rec["sources"] if s["kind"] == "claim_comment")
    page2 = (folder / "comments" / "comments-1-p002.json.sha256").read_text().strip()
    page1 = (folder / "comments" / "comments-1-p001.json.sha256").read_text().strip()
    assert source["content_hash"] == page2 and source["content_hash"] != page1
    assert source["locator"] == "comments/comments-1-p*.json#11"


def test_editing_the_claim_page_changes_the_claim_source_hash(tmp_path):
    def claim_source(path, text=None):
        rec = run(two_page_comments(path, text), [1])["records"][0]
        return next(s for s in rec["sources"] if s["kind"] == "claim_comment")

    before = claim_source(tmp_path / "a")
    after = claim_source(tmp_path / "b", claim_body() + "\nA later edit.")
    assert before["content_hash"] != after["content_hash"]


def test_every_source_carries_a_content_hash(tmp_path):
    rec = run(simple(tmp_path), [1])["records"][0]
    assert rec["sources"] and all(len(s["content_hash"]) == 64 for s in rec["sources"])


# ---- population guard ----


def test_guard_fails_on_an_empty_population(tmp_path):
    with pytest.raises(records.PopulationGuardError):
        run(make_raw(tmp_path, [], {}, closed=[]), [])


def test_guard_fails_on_a_listed_number_that_was_not_acquired_even_if_another_claim_was_acquired_unlisted(
    tmp_path,
):
    folder = make_raw(tmp_path, [issue(1), issue(2)], {1: [claim(11)], 2: [claim(12)]})
    with pytest.raises(records.PopulationGuardError, match="not acquired"):
        run(folder, [1, 99])  # 99 is listed but absent; 2 is acquired but unlisted


def test_an_acquired_claimed_issue_missing_from_the_list_is_reported_not_an_error(
    tmp_path,
):
    folder = make_raw(tmp_path, [issue(1), issue(2)], {1: [claim(11)], 2: [claim(12)]})
    out = run(folder, [1])
    assert (
        out["report"]["claimed_acquired_not_listed"] == [2] and len(out["records"]) == 2
    )


def test_missing_list_is_a_named_error(tmp_path):
    with pytest.raises(records.PopulationGuardError, match="missing"):
        run(simple(tmp_path), None)


def test_list_is_read_from_survey_json_for_public_and_survey_local_json_for_non_public(
    tmp_path,
):
    public = tmp_path / "survey.json"
    local = tmp_path / "survey-local.json"
    public.write_text(
        json.dumps(
            {"repositories": [{"repository": REPO, "claim_issue_numbers": [1, 2]}]}
        )
    )
    local.write_text(
        json.dumps(
            {
                "repositories": [
                    {"repository": "IronbellyOrg/priv", "claim_issue_numbers": [9]}
                ]
            }
        )
    )
    assert records.read_survey_numbers(REPO, "public", public, local) == [1, 2]
    assert records.read_survey_numbers(
        "IronbellyOrg/priv", "non_public", public, local
    ) == [9]
    with pytest.raises(records.PopulationGuardError, match="no claimed-issue list"):
        records.read_survey_numbers("IronbellyOrg/other", "non_public", public, local)
    with pytest.raises(records.PopulationGuardError, match="survey file missing"):
        records.read_survey_numbers(REPO, "public", tmp_path / "none.json", local)


# ---- schema ----


def good(tmp_path):
    return run(simple(tmp_path), [1])["records"][0]


def test_schema_accepts_a_built_record_with_every_field_in_order(tmp_path):
    rec = good(tmp_path)
    assert tuple(rec) == records.FIELDS
    assert records.validate_dataset([rec]) == 1


def test_schema_fails_on_a_missing_field(tmp_path):
    rec = good(tmp_path)
    del rec["start_kind"]
    with pytest.raises(records.SchemaError, match="missing"):
        records.validate_record(rec)


def test_schema_fails_on_an_unknown_field_and_an_unknown_version(tmp_path):
    rec = good(tmp_path)
    with pytest.raises(records.SchemaError, match="unknown"):
        records.validate_record({**rec, "extra": 1})
    with pytest.raises(records.SchemaError, match="schema_version"):
        records.validate_record({**rec, "schema_version": "2"})


def test_schema_fails_on_a_duplicate_record_key(tmp_path):
    rec = good(tmp_path)
    with pytest.raises(records.SchemaError, match="duplicate"):
        records.validate_dataset([rec, dict(rec)])


def test_a_reason_outside_policy_is_refused():
    with pytest.raises(records.RecordsError):
        records.reject([], REPO, 1, "excluded", "made-up-reason", "x", "y", POLICY)


# ---- create-time complexity field (the value counts only when the timeline proves it) ----

FLAG = "complexity-field-not-proven-at-create"


def with_field(i, name="Medium", extra_fields=("Priority",)):
    values = [
        {"issue_field_name": f, "single_select_option": {"name": "High"}}
        for f in extra_fields
    ]
    values.append(
        {"issue_field_name": "Complexity", "single_select_option": {"name": name}}
    )
    return {**i, "issue_field_values": values}


def field_event(kind="issue_field_added", at="2026-01-01T00:00:05Z"):
    return {"event": kind, "created_at": at}


def field_record(tmp_path, events, **kw):
    folder = make_raw(
        tmp_path, [with_field(issue(1), **kw)], {1: [claim(11)]}, timeline={1: events}
    )
    return run(folder, [1])["records"][0]


def test_field_values_added_within_a_minute_of_creation_are_the_create_time_value(
    tmp_path,
):
    rec = field_record(
        tmp_path,
        [
            field_event(at="2026-01-01T00:00:02Z"),
            field_event(at="2026-01-01T00:00:06Z"),
        ],
    )
    assert (
        rec["create_time_complexity"] == "medium" and FLAG not in rec["quality_flags"]
    )


def test_a_field_first_set_a_month_later_is_not_a_create_time_value(
    tmp_path,
):  # the issue 289 shape
    rec = field_record(
        tmp_path,
        [
            field_event(at="2026-01-31T00:00:00Z"),
            field_event(at="2026-01-31T00:00:00Z"),
        ],
    )
    assert rec["create_time_complexity"] is None and FLAG in rec["quality_flags"]


def test_a_later_change_remove_or_second_add_defeats_the_proof(
    tmp_path,
):  # the issue 517 shape
    at_creation = [
        field_event(at="2026-01-01T00:00:02Z"),
        field_event(at="2026-01-01T00:00:03Z"),
    ]
    for later in (
        field_event("issue_field_changed", "2026-01-05T00:00:00Z"),
        field_event("issue_field_removed", "2026-01-05T00:00:00Z"),
        field_event("issue_field_added", "2026-01-05T00:00:01Z"),
    ):
        rec = field_record(
            tmp_path / later["event"] / later["created_at"][-9:-1].replace(":", ""),
            at_creation + [later],
        )
        assert rec["create_time_complexity"] is None and FLAG in rec["quality_flags"], (
            later
        )


def test_a_change_inside_the_first_minute_is_still_not_an_add(tmp_path):
    rec = field_record(
        tmp_path,
        [field_event(at="2026-01-01T00:00:02Z"), field_event("issue_field_changed")],
    )
    assert rec["create_time_complexity"] is None and FLAG in rec["quality_flags"]


def test_fewer_adds_than_current_fields_is_not_proven(
    tmp_path,
):  # the issue 326 shape: one field came later
    rec = field_record(tmp_path, [field_event(at="2026-01-01T00:00:01Z")])
    assert rec["create_time_complexity"] is None and FLAG in rec["quality_flags"]


def test_a_value_with_no_field_events_at_all_is_not_proven(tmp_path):
    rec = field_record(tmp_path, [])
    assert rec["create_time_complexity"] is None and FLAG in rec["quality_flags"]


def test_an_event_before_creation_is_not_a_create_time_event(tmp_path):
    rec = field_record(
        tmp_path,
        [
            field_event(at="2025-12-31T23:59:59Z"),
            field_event(at="2026-01-01T00:00:02Z"),
        ],
    )
    assert rec["create_time_complexity"] is None and FLAG in rec["quality_flags"]


def test_no_complexity_field_leaves_it_null_without_a_flag(tmp_path):
    rec = run(make_raw(tmp_path, [issue(1)], {1: [claim(11)]}), [1])["records"][0]
    assert rec["create_time_complexity"] is None
    assert not [f for f in rec["quality_flags"] if f.startswith("complexity-field")]


_RAW = sorted(
    (REPO_ROOT / ".dev" / "estimation" / "dataset").glob(
        "*/raw/IronbellyOrg__IronClaude"
    )
)
STORED = (
    _RAW[0] if _RAW else Path("/nonexistent")
)  # the pending folder or the finalized snapshot folder


@pytest.mark.skipif(
    not (STORED / "index").is_dir(), reason="the stored raw data is not present"
)
def test_stored_issue_289_is_not_proven_at_create():
    issue_289 = next(
        i for i in acquire.load_pages(STORED, "issues") if i.get("number") == 289
    )
    timeline = acquire.load_pages(STORED, "timeline", "timeline-289-")
    assert records.create_time_complexity(issue_289, timeline) == (None, FLAG)


def test_source_pages_of_a_pull_request_are_not_mixed_with_one_that_shares_its_number_prefix(
    tmp_path,
):
    pulls = [pr(9, ref="issue-1"), pr(90, ref="unrelated")]
    rec = run(make_raw(tmp_path, [issue(1)], {1: [claim(11)]}, pulls), [1])["records"][
        0
    ]
    detail = [s["locator"] for s in rec["sources"] if s["kind"] == "pull_detail"]
    assert detail == ["pull_detail/pull-9.json"]
    assert [p["number"] for p in rec["merged_prs"]] == [9]
