"""ongoing (wave 1, and inside `live`): exact issue-number matching of branches and pull requests, and no branch read without a pattern.

Every branch string here is built from the fixture config's pattern (or the fixture identity file's), never typed."""

import iterplan  # noqa: E402
import pytest
from lib import closeout, live, selection, snapshot, state, tables  # noqa: E402

from .snapworld import World, issue, item, make_run, pr  # noqa: E402
from .test_select import card_text  # noqa: E402

PATTERN = (
    "wk{number}"  # a fixture value in the config, the only place a pattern is written
)
OTHER_PATTERN = "task{number}"  # a fixture value in the fixture identity file


def with_pattern(raw):
    raw["branch_issue_pattern"] = PATTERN


@pytest.fixture
def world():
    w = World()
    w.issues["sample-org/web"] = [issue(12, ["lou-sample"]), issue(123), issue(13)]
    w.issues["sample-org/docs"] = [issue(5)]
    w.board = [
        item(12, "sample-org/web", "Iteration 3"),
        item(123, "sample-org/web", "Iteration 3"),
        item(13, "sample-org/web", "Iteration 3"),
        item(5, "sample-org/docs", "Iteration 3"),
    ]
    return w


def run_ongoing(capsys, run):
    for verb in ("pull", "ongoing"):
        code = iterplan.main([verb, "--run", str(run.path), "--session", "s1"])
        out = capsys.readouterr().out
        assert code == 0, out
    return {r["key"]: r for r in tables.read(run.p("ongoing.tsv"))}


def test_issue_12_does_not_match_a_branch_built_for_123_and_matches_one_built_for_12(
    world, tmp_path, monkeypatch, capsys
):
    world.branches["sample-org/web"] = [
        PATTERN.format(number=123) + "-fix",
        PATTERN.format(number=12) + "-fix",
        PATTERN.format(number=13),
    ]
    run = make_run(tmp_path, world, monkeypatch, with_pattern)
    rows = run_ongoing(capsys, run)
    assert (
        rows["WEB-12"]["branches"] == PATTERN.format(number=12) + "-fix"
        and rows["WEB-12"]["picked_up"] == "picked-up"
    )
    assert rows["WEB-123"]["branches"] == PATTERN.format(number=123) + "-fix"
    assert rows["WEB-13"]["branches"] == PATTERN.format(
        number=13
    )  # the end of the name also closes the number
    assert "branch" in rows["WEB-12"]["evidence"]


def test_the_matcher_is_exact_on_the_number_and_needs_a_dash_or_the_end(world):
    m = snapshot.branch_matches
    p = PATTERN
    assert (
        m(p.format(number=12), p, 12)
        and m(p.format(number=12) + "-x", p, 12)
        and m("a/" + p.format(number=12) + "-x", p, 12)
    )
    assert (
        not m(p.format(number=123), p, 12)
        and not m(p.format(number=123) + "-x", p, 12)
        and not m(p.format(number=12) + "x", p, 12)
    )
    assert not m(p.format(number=2), p, 12) and not m(p.format(number=12), p, 2)


def test_with_no_pattern_no_branch_is_read(world, tmp_path, monkeypatch, capsys):
    world.branches["sample-org/web"] = [
        PATTERN.format(number=12),
        PATTERN.format(number=12) + "-fix",
    ]
    run = make_run(tmp_path, world, monkeypatch)
    rows = run_ongoing(capsys, run)
    assert world.branch_calls() == [] and all(
        r["branches"] == "" for r in rows.values()
    )
    assert (
        rows["WEB-12"]["picked_up"] == "picked-up"
        and rows["WEB-12"]["evidence"] == "assignee"
    )  # the assignee alone
    assert rows["WEB-13"]["picked_up"] == "none" and rows["WEB-13"]["evidence"] == ""


def test_the_identity_file_pattern_is_used_instead_of_the_config_one(
    world, tmp_path, monkeypatch, capsys
):
    world.branches["sample-org/web"] = [
        PATTERN.format(number=12),
        OTHER_PATTERN.format(number=13) + "-y",
    ]
    run = make_run(
        tmp_path, world, monkeypatch, with_pattern, identity_pattern=OTHER_PATTERN
    )
    rows = run_ongoing(capsys, run)
    assert (
        rows["WEB-12"]["branches"] == ""
        and rows["WEB-13"]["branches"] == OTHER_PATTERN.format(number=13) + "-y"
    )


def test_pull_requests_name_or_close_an_issue_by_exact_number_or_head_branch(
    world, tmp_path, monkeypatch, capsys
):
    world.pulls["sample-org/web"] = [
        pr(40, "Fix", "Closes #12"),
        pr(41, "Mentions #123 only", ""),
        pr(42, "see #13 for context", ""),
        pr(43, "Topic", "no number at all", head=PATTERN.format(number=13) + "-topic"),
        pr(44, "Cross", "fixes sample-org/web#123"),
    ]
    world.branches["sample-org/web"] = []
    run = make_run(tmp_path, world, monkeypatch, with_pattern)
    rows = run_ongoing(capsys, run)
    assert rows["WEB-12"]["pull_requests"] == "closes:40"  # 41 names 123, never 12
    assert rows["WEB-123"]["pull_requests"] == "closes:44,names:41"
    assert rows["WEB-13"]["pull_requests"] == "names:42,names:43"
    assert (
        "pull-request" in rows["WEB-13"]["evidence"]
        and rows["WEB-13"]["picked_up"] == "picked-up"
    )


def test_a_full_issue_url_names_or_closes_an_issue_of_its_own_repository_by_exact_number(
    world, tmp_path, monkeypatch, capsys
):
    world.pulls["sample-org/web"] = [
        pr(45, "Fix", "Fixes https://github.com/sample-org/web/issues/13"),
        pr(46, "Other repository", "Closes https://github.com/other-org/web/issues/12"),
        pr(47, "Context", "see https://github.com/sample-org/web/issues/123 first"),
    ]
    world.branches["sample-org/web"] = []
    run = make_run(tmp_path, world, monkeypatch, with_pattern)
    rows = run_ongoing(capsys, run)
    assert rows["WEB-13"]["pull_requests"] == "closes:45"
    assert rows["WEB-123"]["pull_requests"] == "names:47"  # 47 names 123, never 12
    assert (
        rows["WEB-12"]["pull_requests"] == ""
    )  # another repository's issue 12 is not this one


def test_rows_equal_the_open_in_scope_issues_with_the_fixed_columns(
    world, tmp_path, monkeypatch, capsys
):
    run = make_run(tmp_path, world, monkeypatch)
    rows = run_ongoing(capsys, run)
    assert set(rows) == {"WEB-12", "WEB-123", "WEB-13"}  # DOCS is out of scope
    assert all(
        list(r) == tables.schema("ongoing.tsv")["columns"] for r in rows.values()
    )
    assert state.latest(run, "ongoing", 1)["status"] == "ok"


# ---------------------------------------------------------------- live (wave 10): a read-only look, the projection, drift
import json  # noqa: E402

TRIGGER = "issue-watch:trigger"  # the label of the fixture config's release block


def build_live_box(world, tmp_path, monkeypatch, capsys):
    """The run of `live_box` over any world (a test file with its own world fixture builds its run from here)."""
    run = make_run(tmp_path, world, monkeypatch)
    facts = json.loads(run.p("facts.json").read_text())
    facts["release"] = {"trigger_label": TRIGGER}
    facts["repositories"]["WEB"].update(
        watched=True, watcher_ready=True, approver_rule="yes"
    )
    facts["repositories"]["DOCS"].update(
        watched=False, watcher_ready=False, approver_rule="not-applicable"
    )
    run.p("facts.json").write_text(json.dumps(facts))
    owner = json.loads(run.p("config.lock.json").read_text())["people"][0]["id"]
    for verb in (
        "pull",
        "carryover",
        "ongoing",
    ):  # the wave 1 files the plan was built on
        assert iterplan.main([verb, "--run", str(run.path), "--session", "s1"]) == 0
        capsys.readouterr()
    run.p("plan").mkdir(exist_ok=True)
    cols = {
        "in_out": "in",
        "reason": "ready",
        "detail": "",
        "fit": "ready",
        "size": "S",
        "priority": "Medium",
        "theme": "T",
        "title": "t",
    }
    tables.write(
        run.p("plan", "selection.tsv"),
        [{"key": k, **cols} for k in ("WEB-12", "WEB-13")],
    )
    tables.write(
        run.p("manifest.tsv"),
        [
            {"key": k, "input_file": f"inputs/{k}.md", "batch": "01"}
            for k in ("WEB-12", "WEB-13")
        ],
    )
    tables.write(
        run.p("plan", "themes.tsv"),
        [
            {
                "theme": "T",
                "feature": "other",
                "feature_reason": "none",
                "owner": owner,
                "basis": "most-held",
                "stories": "WEB-12,WEB-13",
            }
        ],
    )
    tables.write(
        run.p("plan", "assignment.tsv"),
        [
            {
                "key": k,
                "person": owner,
                "rule": "theme-owner",
                "theme": "T",
                "split_rule": "",
                "start_check": "no",
                "detail": "",
            }
            for k in ("WEB-12", "WEB-13")
        ],
    )
    return run


def run_live(run, capsys, *extra):
    code = iterplan.main(["live", "--run", str(run.path), "--session", "s1", *extra])
    lines = [
        ln for ln in capsys.readouterr().out.splitlines() if ln.startswith("ITERPLAN ")
    ]
    assert len(lines) == 1
    return code, lines[0]


def facts_rows(run):
    return {r["key"]: r for r in tables.read(run.p("live", "plan-facts.tsv"))}


def outside_pull_request(world, number):
    """A pull request of someone outside the team that closes issue `number` of the web repository."""
    world.pulls["sample-org/web"] = [
        {
            **pr(40, "Fix", f"Closes #{number}"),
            "user": {"login": "someone-outside"},
        }
    ]
    world.branches["sample-org/web"] = []


def cut_to_the_header_of_an_earlier_build(run):
    """Write live/plan-facts.tsv as the build before the columns pr_authors and branches wrote it."""
    p = run.p("live", "plan-facts.tsv")
    cols = [c for c in live.FACT_COLUMNS if c not in ("pr_authors", "branches")]
    rows = tables.read(p)
    p.write_text(
        "\n".join(["\t".join(cols)] + ["\t".join(r[c] for c in cols) for r in rows])
        + "\n"
    )
    assert p.read_text().splitlines()[0].split("\t") == cols


def test_a_rebuild_over_an_old_projection_file_keeps_the_authors_and_branches_the_snapshot_knew(
    world, tmp_path, monkeypatch, capsys
):
    outside_pull_request(world, 13)
    box = build_live_box(world, tmp_path, monkeypatch, capsys)
    assert run_live(box, capsys)[0] == 0
    rows = tables.read(box.p("ongoing.tsv"))
    for r in rows:
        if r["key"] == "WEB-13":
            r["branches"] = "stranger/wk13-fix"
    tables.write(box.p("ongoing.tsv"), rows)
    cut_to_the_header_of_an_earlier_build(box)
    cfg = iterplan.Ctx(args=None, run=box, session="s1").config()
    inp = selection.load_inputs(box, cfg, {})
    # empty cells of a column the file never had are not "no authors" and "no branches"
    assert inp.authors["WEB-13"] == ["someone-outside"]
    assert inp.ongoing["WEB-13"]["branches"] == "stranger/wk13-fix"


def test_the_first_live_read_over_an_old_projection_file_reports_no_false_drift(
    world, tmp_path, monkeypatch, capsys
):
    outside_pull_request(world, 13)
    box = build_live_box(world, tmp_path, monkeypatch, capsys)
    assert run_live(box, capsys)[0] == 0
    cut_to_the_header_of_an_earlier_build(box)
    code, line = run_live(box, capsys)
    assert code == 0 and "drift=0" in line, line  # no false E-ITER-LIVE-DRIFT
    assert run_live(box, capsys, "--require-fresh")[0] == 0
    assert (
        box.p("live", "plan-facts.tsv").read_text().splitlines()[0].split("\t")
        == live.FACT_COLUMNS
    )  # the read gave the file its full header
    assert facts_rows(box)["WEB-13"]["pr_authors"] == "someone-outside"


def test_a_row_kept_from_an_old_projection_file_gets_the_snapshot_authors_and_not_an_empty_cell(
    world, tmp_path, monkeypatch, capsys
):
    outside_pull_request(world, 12)
    box = build_live_box(world, tmp_path, monkeypatch, capsys)
    assert run_live(box, capsys)[0] == 0
    cut_to_the_header_of_an_earlier_build(box)
    # WEB-12 leaves the plan, so this read does not cover it and the projection keeps its last row
    sel = [
        r for r in tables.read(box.p("plan", "selection.tsv")) if r["key"] != "WEB-12"
    ]
    tables.write(box.p("plan", "selection.tsv"), sel)
    code, line = run_live(box, capsys)
    assert code == 0, line
    assert sorted(facts_rows(box)) == ["WEB-12", "WEB-13"]
    assert facts_rows(box)["WEB-12"]["pr_authors"] == "someone-outside"


def test_a_projection_file_with_every_column_and_no_authors_still_clears_the_snapshot_authors(
    world, tmp_path, monkeypatch, capsys
):
    outside_pull_request(world, 13)
    box = build_live_box(world, tmp_path, monkeypatch, capsys)
    assert run_live(box, capsys)[0] == 0
    rows = tables.read(box.p("live", "plan-facts.tsv"))
    for r in rows:
        r["pr_authors"] = ""  # a live read that saw no authors
    tables.write(box.p("live", "plan-facts.tsv"), rows)
    cfg = iterplan.Ctx(args=None, run=box, session="s1").config()
    assert "WEB-13" not in selection.load_inputs(box, cfg, {}).authors  # paired control


def status_live_text(run, stamp):
    cfg = iterplan.Ctx(args=None, run=run, session="s1").config()
    facts = json.loads(run.p("facts.json").read_text())
    return closeout.live_text(run, cfg, facts, stamp)


def test_the_status_report_says_no_differences_when_the_plan_stands_on_what_github_holds(
    live_box, capsys
):
    assert run_live(live_box, capsys)[0] == 0
    assert "0 differences" in status_live_text(live_box, "20261217T000000Z")  # control


def test_the_status_report_counts_a_drift_that_nothing_has_answered(
    world, live_box, capsys
):
    world.board[0] = item(12, "sample-org/web", "Iteration 5")
    assert run_live(live_box, capsys)[0] == 1  # the drift is found and recorded
    assert run_live(live_box, capsys, "--require-fresh")[0] == 4
    text = status_live_text(live_box, "20261217T000001Z")
    assert "0 differences" not in text, text  # the plan is not current
    assert "WEB-12" in text and "not yet answered" in text, text


def test_a_live_read_with_nothing_changed_exits_0_and_an_unchanged_re_read_rewrites_nothing(
    live_box, capsys
):
    code, line = run_live(live_box, capsys)
    assert code == 0 and "drift=0" in line and "changed=yes" in line
    assert (
        sorted(facts_rows(live_box)) == ["WEB-12", "WEB-13"]
        and facts_rows(live_box)["WEB-12"]["assignees"] == "lou-sample"
    )
    before = live_box.p("live", "plan-facts.tsv").stat().st_mtime_ns
    code, line = run_live(live_box, capsys)
    assert (
        code == 0
        and "changed=no" in line
        and live_box.p("live", "plan-facts.tsv").stat().st_mtime_ns == before
    )
    assert (
        len(list(live_box.p("live").glob("*.json"))) == 2
    )  # each read keeps its own full read; the projection stays put


def test_a_blocked_by_read_that_fails_is_unknown_and_an_open_blocker_is_recorded(
    world, live_box, capsys
):
    world.blocked[("sample-org/web", 12)] = None
    code, _line = run_live(live_box, capsys)
    assert (
        facts_rows(live_box)["WEB-12"]["blocker_read"] == "unknown"
        and facts_rows(live_box)["WEB-12"]["open_blockers"] == ""
    )
    assert (
        code == 1
    )  # the snapshot read it as fine: a read that is now unknown is a change
    world.blocked[("sample-org/web", 12)] = []
    world.blocked[("sample-org/web", 13)] = [
        {"number": 12, "state": "open", "repository": {"full_name": "sample-org/web"}}
    ]
    code, line = run_live(live_box, capsys)
    assert code == 1 and "E-ITER-LIVE-DRIFT" in line
    assert (
        facts_rows(live_box)["WEB-13"]["open_blockers"] == "WEB-12"
        and facts_rows(live_box)["WEB-12"]["blocker_read"] == "ok"
    )


def test_a_drifted_iteration_a_closed_issue_and_a_new_issue_are_live_drift(
    world, live_box, capsys
):
    world.board[0] = item(12, "sample-org/web", "Iteration 5")
    code, line = run_live(live_box, capsys)
    assert (
        code == 1
        and "E-ITER-LIVE-DRIFT" in line
        and "board_value was Iteration 3 and is Iteration 5" in line
    )
    assert (
        facts_rows(live_box)["WEB-12"]["board_value"] == "Iteration 5"
    )  # the projection moves, so wave 5 and wave 10 go stale
    world.issues["sample-org/web"] = [
        i for i in world.issues["sample-org/web"] if i["number"] != 13
    ] + [issue(14)]
    code, line = run_live(live_box, capsys)
    assert code == 1 and facts_rows(live_box)["WEB-13"]["state"] == "closed"
    assert (
        "WEB-14: opened since the snapshot"
        in json.loads(live.reads_in_order(live_box)[-1].read_text())["drift"]
    )


def test_a_drift_nobody_answered_is_reported_again_by_the_next_live_and_refuses_a_fresh_check(
    world, live_box, capsys
):
    world.board[0] = item(12, "sample-org/web", "Iteration 5")
    assert run_live(live_box, capsys)[0] == 1
    # nothing moved since the read that saw the drift, but the map was built on the old data and no ruling answered it
    code, line = run_live(live_box, capsys)
    assert code == 1 and "E-ITER-LIVE-DRIFT" in line and "changed=no" in line, line
    recorded = json.loads(live.reads_in_order(live_box)[-1].read_text())["drift"]
    assert (
        recorded
        and recorded[0].startswith("WEB-12: board_value was Iteration 3")
        and all(d.startswith("WEB-12") and "not yet answered" in d for d in recorded)
    )
    code, line = run_live(live_box, capsys, "--require-fresh")
    assert code == 4 and "E-ITER-LIVE-STALE" in line and "WEB-12" in line, (
        line
    )  # the later verbs refuse it too
    assert (
        run_live(live_box, capsys)[0] == 1
    )  # a third read still carries it: the chain goes on
    # a rebuilt map answers it: the next live is judged against the rewritten projection
    live_box.p("plan", "map.json").write_text("{}\n")
    code, line = run_live(live_box, capsys)
    assert code == 0 and "drift=0" in line, line
    assert run_live(live_box, capsys, "--require-fresh")[0] == 0


def test_a_ruling_answers_a_drift_that_was_reported_before(world, live_box, capsys):
    world.board[0] = item(12, "sample-org/web", "Iteration 5")
    assert run_live(live_box, capsys)[0] == 1
    assert run_live(live_box, capsys)[0] == 1
    tables.append(
        live_box.p("rulings.tsv"),
        {
            "id": "R1",
            "time": "t",
            "kind": "note",
            "key": "WEB-12",
            "before": "",
            "value": "x",
            "reason": "r",
            "source": "s",
            "by": "kim",
            "supersedes": "",
        },
    )
    assert run_live(live_box, capsys, "--require-fresh")[0] == 4  # the read is older
    code, line = run_live(live_box, capsys)
    assert code == 0 and "drift=0" in line, line


def _note_ruling(box, rid, key):
    tables.append(
        box.p("rulings.tsv"),
        {
            "id": rid,
            "time": "t",
            "kind": "note",
            "key": key,
            "before": "",
            "value": "x",
            "reason": "r",
            "source": "s",
            "by": "kim",
            "supersedes": "",
        },
    )


def test_a_ruling_for_another_story_does_not_answer_the_drift_of_this_one(
    world, live_box, capsys
):
    world.board[0] = item(12, "sample-org/web", "Iteration 5")
    assert run_live(live_box, capsys)[0] == 1
    _note_ruling(live_box, "R1", "WEB-13")  # a ruling, but about another story
    code, line = run_live(live_box, capsys)
    assert code == 1 and "E-ITER-LIVE-DRIFT" in line, line
    recorded = json.loads(live.reads_in_order(live_box)[-1].read_text())["drift"]
    assert recorded and all(
        d.startswith("WEB-12") and "not yet answered" in d for d in recorded
    ), recorded
    # the ruling that names the story answers it, also when it is a card ruling of one of its fields
    _note_ruling(live_box, "R2", "WEB-12:size")
    code, line = run_live(live_box, capsys)
    assert code == 0 and "drift=0" in line, line


def test_the_refusal_of_an_unanswered_drift_says_what_answers_it(
    world, live_box, capsys
):
    world.board[0] = item(12, "sample-org/web", "Iteration 5")
    assert run_live(live_box, capsys)[0] == 1
    code, line = run_live(live_box, capsys, "--require-fresh")
    assert code == 4 and "E-ITER-LIVE-STALE" in line, line
    assert "a rebuild of the map that changes the file" in line, line
    assert "a ruling for a story of the drift" in line, line


def test_a_second_drift_of_another_story_does_not_hide_the_first_one(
    world, live_box, capsys
):
    world.board[0] = item(12, "sample-org/web", "Iteration 5")
    assert run_live(live_box, capsys)[0] == 1
    world.board[2] = item(13, "sample-org/web", "Iteration 6")
    code, line = run_live(live_box, capsys)
    assert code == 1 and "E-ITER-LIVE-DRIFT" in line, line
    recorded = json.loads(live.reads_in_order(live_box)[-1].read_text())["drift"]
    stories = [d.split(":")[0] for d in recorded]
    assert stories[0] == "WEB-13" and stories[-1] == "WEB-12", recorded
    assert stories.count("WEB-12") == 2  # the two earlier lines are carried once each
    assert "not yet answered" in recorded[-1] and "not yet answered" not in recorded[0]


def test_a_new_drift_line_hides_an_earlier_unanswered_line_only_of_the_same_story_and_field():
    earlier = [
        "WEB-12: board_value was Iteration 3 and is Iteration 5",
        "WEB-12: assignees was lou and is empty",
        "WEB-12: not in the earlier read",
    ]
    new = ["WEB-12: assignees was empty and is kim"]

    def field(ln):
        return ln.removesuffix(live.UNANSWERED).partition(": ")[2].partition(" was ")[0]

    got = live.with_unanswered(new, earlier)
    assert got[0] == new[0]
    # the earlier assignees line is replaced by the new one; the other two fields of the story are still carried
    assert [field(ln) for ln in got[1:]] == [
        "board_value",
        "not in the earlier read",
    ]
    assert all("not yet answered" in ln for ln in got[1:])
    # a line that was carried once and is marked already still matches the new line of its own field
    marked = live.with_unanswered(["WEB-12: not in the earlier read"], got[1:])
    assert [field(ln) for ln in marked] == [
        "not in the earlier read",
        "board_value",
    ]


def test_the_watcher_fields_the_trigger_time_the_approved_value_and_each_owners_trigger_count(
    world, live_box, capsys
):
    labelled = world.issues["sample-org/web"]
    for i in labelled:
        if i["number"] in (12, 13):
            i["labels"] = [{"name": TRIGGER}]
    world.events[("sample-org/web", 12)] = [
        {
            "event": "labeled",
            "label": {"name": TRIGGER},
            "created_at": "2026-12-10T10:00:00Z",
        },
        {
            "event": "labeled",
            "label": {"name": "other"},
            "created_at": "2026-12-11T10:00:00Z",
        },
        {
            "event": "labeled",
            "label": {"name": TRIGGER},
            "created_at": "2026-12-11T09:00:00Z",
        },
    ]
    world.events[("sample-org/web", 13)] = None
    for i in labelled:  # the watcher's shape: issue_field_values on the issue payload
        if i["number"] == 12:
            i["issue_field_values"] = [
                {
                    "issue_field_name": "Approved",
                    "single_select_option": {"name": "Yes"},
                }
            ]
        if i["number"] == 13:
            i["issue_field_values"] = [
                {"issue_field_name": "Other", "single_select_option": {"name": "x"}}
            ]
    code, line = run_live(live_box, capsys)
    assert code == 0 and "watchers=2" in line
    stamp_file = [
        f for f in live_box.p("live").glob("*.tsv") if f.name != "plan-facts.tsv"
    ][0]
    full = {r["key"]: r for r in tables.read(stamp_file, "live-read.tsv")}
    assert (
        full["WEB-12"]["trigger_labeled_at"] == "2026-12-11T09:00:00Z"
        and full["WEB-12"]["approved"] == "Yes"
        and full["WEB-12"]["watcher"] == "yes"
    )
    assert (
        full["WEB-13"]["trigger_labeled_at"] == "unknown"
        and full["WEB-13"]["approved"] == ""
    )  # a list without the field: not approved
    assert full["WEB-12"]["approver_rule"] == "yes"
    counts = json.loads(stamp_file.with_suffix(".json").read_text())[
        "owner_trigger_counts"
    ]
    assert (
        counts["lou"] == 1 and sum(counts.values()) == 1
    )  # only issue 12 is assigned to a configured person


def test_a_story_on_the_manual_route_or_in_an_unwatched_repository_is_not_a_watcher_story(
    world, live_box, capsys
):
    owner = json.loads(live_box.p("config.lock.json").read_text())["people"][0]["id"]
    tables.append(
        live_box.p("rulings.tsv"),
        {
            "id": "R1",
            "time": "t",
            "kind": "launch",
            "key": "WEB-13",
            "before": "",
            "value": "manual",
            "reason": "r",
            "source": "s",
            "by": owner,
            "supersedes": "",
        },
    )
    run_live(live_box, capsys)
    stamp_file = [
        f for f in live_box.p("live").glob("*.tsv") if f.name != "plan-facts.tsv"
    ][0]
    full = {r["key"]: r for r in tables.read(stamp_file, "live-read.tsv")}
    assert full["WEB-13"]["watcher"] == "no" and full["WEB-12"]["watcher"] == "yes"


def test_the_hard_prerequisites_of_a_story_are_read_with_their_state(
    world, live_box, capsys
):
    tables.write(
        live_box.p("plan", "link-dependencies.tsv"),
        [
            {
                "from_key": "WEB-13",
                "to_key": "WEB-12",
                "kind": "hard",
                "scope": "",
                "condition": "",
                "evidence": "e",
            },
            {
                "from_key": "WEB-13",
                "to_key": "WEB-99",
                "kind": "hard",
                "scope": "",
                "condition": "",
                "evidence": "e",
            },
        ],
    )
    run_live(live_box, capsys)
    stamp_file = [
        f for f in live_box.p("live").glob("*.tsv") if f.name != "plan-facts.tsv"
    ][0]
    assert {r["key"]: r for r in tables.read(stamp_file, "live-read.tsv")}["WEB-13"][
        "hard_prereqs"
    ] == "WEB-12:open,WEB-99:closed"


def test_live_only_reads(world, live_box, capsys):
    world.calls.clear()
    run_live(live_box, capsys)
    assert world.calls
    for args in world.calls:
        text = " ".join(args)
        assert not {"-X", "--method", "--input"} & set(args) and "mutation" not in text
        if "graphql" not in args:
            assert not {"-f", "-F", "--field", "--raw-field"} & set(args)


def test_a_stale_read_is_e_iter_live_stale_and_exit_4(live_box, capsys):
    code, line = run_live(live_box, capsys, "--require-fresh")
    assert code == 4 and "E-ITER-LIVE-STALE" in line  # no read yet
    assert run_live(live_box, capsys)[0] == 0
    assert run_live(live_box, capsys, "--require-fresh")[0] == 0
    live_box.p("plan", "map.json").write_text("{}", encoding="utf-8")  # a later build
    code, line = run_live(live_box, capsys, "--require-fresh")
    assert code == 4 and "map changed" in line
    assert run_live(live_box, capsys)[0] in (0, 1)
    assert run_live(live_box, capsys, "--require-fresh")[0] == 0


def test_an_issue_payload_without_field_values_reads_approved_as_unknown(
    world, live_box, capsys
):
    world.issues["sample-org/web"][0]["labels"] = [
        {"name": TRIGGER}
    ]  # no issue_field_values key at all: the endpoint did not serve it
    run_live(live_box, capsys)
    stamp_file = [
        f for f in live_box.p("live").glob("*.tsv") if f.name != "plan-facts.tsv"
    ][0]
    assert {r["key"]: r for r in tables.read(stamp_file, "live-read.tsv")}["WEB-12"][
        "approved"
    ] == "unknown"


def test_a_watched_repository_that_is_not_watcher_ready_has_no_watcher_stories(
    world, live_box, capsys
):
    facts = json.loads(live_box.p("facts.json").read_text())
    facts["repositories"]["WEB"]["watcher_ready"] = False
    live_box.p("facts.json").write_text(json.dumps(facts))
    code, line = run_live(live_box, capsys)
    assert code == 0 and "watchers=0" in line
    stamp_file = [
        f for f in live_box.p("live").glob("*.tsv") if f.name != "plan-facts.tsv"
    ][0]
    assert {r["watcher"] for r in tables.read(stamp_file, "live-read.tsv")} == {"no"}


def test_board_membership_is_part_of_the_projection(world, live_box, capsys):
    world.board[0] = item(
        12, "sample-org/web", ""
    )  # on the board with no Iteration value
    world.board[0]["fieldValues"]["nodes"] = []
    code, line = run_live(live_box, capsys)
    assert (
        code == 1
        and "board_value was Iteration 3 and is (no iteration)" in line
        and facts_rows(live_box)["WEB-12"]["board_value"] == "(no iteration)"
    )
    world.board = [
        b for b in world.board if b["content"]["number"] != 12
    ]  # off the board altogether
    code, line = run_live(live_box, capsys)
    assert (
        code == 1
        and facts_rows(live_box)["WEB-12"]["board_value"] == "(not on the board)"
    )


def test_hard_prerequisites_come_from_the_same_sources_as_the_plan(
    world, live_box, capsys
):
    live_box.p("plan", "buckets.md").write_text(
        "## Features\n\n## Themes\n\n## Dependencies\n- WEB-13 -> WEB-12 | hard | - | - | the card says so\n",
        encoding="utf-8",
    )
    owner = json.loads(live_box.p("config.lock.json").read_text())["people"][0]["id"]
    tables.append(
        live_box.p("rulings.tsv"),
        {
            "id": "R1",
            "time": "t",
            "kind": "dependency",
            "key": "WEB-13",
            "before": "",
            "value": "WEB-99",
            "reason": "r",
            "source": "s",
            "by": owner,
            "supersedes": "",
        },
    )
    run_live(live_box, capsys)
    stamp_file = [
        f for f in live_box.p("live").glob("*.tsv") if f.name != "plan-facts.tsv"
    ][0]
    assert {r["key"]: r for r in tables.read(stamp_file, "live-read.tsv")}["WEB-13"][
        "hard_prereqs"
    ] == "WEB-12:open,WEB-99:closed"


def write_cards(run, card13):
    run.p("cards").mkdir(exist_ok=True)
    run.p("cards", "batch-01.md").write_text(
        "Status: complete\n\n"
        + card_text("WEB-12", **{"hard-depends-on": "none"})
        + card_text("WEB-13", **{"hard-depends-on": card13}),
        encoding="utf-8",
    )


def rule_card(run, value):
    owner = json.loads(run.p("config.lock.json").read_text())["people"][0]["id"]
    tables.append(
        run.p("rulings.tsv"),
        {
            "id": "R7",
            "time": "t",
            "kind": "card",
            "key": "WEB-13:hard-depends-on",
            "before": "",
            "value": value,
            "reason": "r",
            "source": "s",
            "by": owner,
            "supersedes": "",
        },
    )


def hard_prereqs(run, capsys):
    run_live(run, capsys)
    stamp_file = [f for f in run.p("live").glob("*.tsv") if f.name != "plan-facts.tsv"][
        0
    ]
    return {r["key"]: r for r in tables.read(stamp_file, "live-read.tsv")}["WEB-13"][
        "hard_prereqs"
    ]


def test_a_card_ruling_that_turns_a_hard_prerequisite_on_reaches_live(
    world, live_box, capsys
):
    write_cards(live_box, "none")
    rule_card(live_box, "WEB-12")
    assert hard_prereqs(live_box, capsys) == "WEB-12:open"


def test_a_card_ruling_that_turns_a_hard_prerequisite_off_reaches_live(
    world, live_box, capsys
):
    write_cards(live_box, "WEB-12")
    rule_card(live_box, "none")
    assert hard_prereqs(live_box, capsys) == ""


def test_the_card_alone_gives_the_prerequisite_and_live_refuses_a_run_without_the_plan_files(
    world, live_box, capsys
):
    write_cards(live_box, "WEB-12")
    assert hard_prereqs(live_box, capsys) == "WEB-12:open"
    live_box.p("plan", "themes.tsv").unlink()
    code, line = run_live(live_box, capsys)
    assert code == 1 and "plan/themes.tsv is missing" in line


def move_ruling(run, value, rid="R7", key="WEB-123"):
    tables.append(
        run.p("rulings.tsv"),
        {
            "id": rid,
            "time": "t",
            "kind": "move",
            "key": key,
            "before": "",
            "value": value,
            "reason": "r",
            "source": "s",
            "by": "kim",
            "supersedes": "",
        },
    )


def test_a_move_ruling_to_an_iteration_puts_its_key_in_the_live_read_and_one_to_a_person_does_not(
    live_box, capsys
):
    run_live(live_box, capsys)
    assert sorted(facts_rows(live_box)) == ["WEB-12", "WEB-13"]  # no ruling yet
    owner = json.loads(live_box.p("config.lock.json").read_text())["people"][0]["id"]
    move_ruling(live_box, owner)  # a person id: not an iteration move
    run_live(live_box, capsys)
    assert sorted(facts_rows(live_box)) == ["WEB-12", "WEB-13"]
    move_ruling(live_box, "Iteration 5", "R8")
    run_live(live_box, capsys)
    rows = facts_rows(live_box)
    assert sorted(rows) == ["WEB-12", "WEB-123", "WEB-13"]
    assert rows["WEB-123"]["board_value"] == "Iteration 3"
    # the newest read: the glob order of a folder is the file system's, not the time's
    newest = live.reads_in_order(live_box)[-1]
    stamp_file = newest.with_suffix(".tsv")
    full = {r["key"]: r for r in tables.read(stamp_file, "live-read.tsv")}
    assert (
        full["WEB-123"]["watcher"] == "no"
    )  # its route is by hand: no trigger events are read
