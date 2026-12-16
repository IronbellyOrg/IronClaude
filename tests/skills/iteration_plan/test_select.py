"""Selection, wave 5 (REQ 5.4): the sixteen rules, the accounting and the refusals of `select`."""

import os

import iterplan  # noqa: E402
import pytest
from lib import selection, state, tables  # noqa: E402

from .snapworld import World, install_home, issue, item, make_run  # noqa: E402

CARD = {
    "theme": "Billing",
    "still-relevant": "yes",
    "size": "S",
    "architecture-change": "none",
    "hard-depends-on": "none",
    "gate": "none",
    "priority-proposal": "Medium",
    "iteration-fit": "ready",
    "needs": "none",
    "open-questions": "none",
}
PEOPLE = [
    {
        "id": "lou",
        "login": "lou-sample",
        "status": "active",
        "access": {"WEB": "write"},
        "capabilities": ["billing"],
    },
    {
        "id": "max",
        "login": "max-sample",
        "status": "left",
        "access": {"WEB": "write"},
        "capabilities": ["billing", "ops"],
    },
]


def build(spec: dict, **extra) -> selection.Inputs:
    """spec: key -> card changes (or {"state": "closed"}); every key is WEB-<n>."""
    rows, cards = [], {}
    for key, changes in spec.items():
        changes = dict(changes)
        rows.append(
            {
                "key": key,
                "title": f"Title of {key}",
                "state": changes.pop("state", "open"),
            }
        )
        cards[key] = {**CARD, **changes}
    base = dict(
        cfg={"people": PEOPLE},
        rows=rows,
        board={},
        issues={},
        children={},
        cards=cards,
        state_of={r["key"]: r["state"] for r in rows},
    )
    base["hard_edges"] = sorted(
        (k, d)
        for k, c in cards.items()
        for d in c["hard-depends-on"].split(",")
        if d.strip() and d != "none"
    )
    base.update(extra)
    return selection.Inputs(**base)


def ruling(kind, key, value="", reason="because"):
    return {
        "id": "r1",
        "time": "",
        "kind": kind,
        "key": key,
        "before": "",
        "value": value,
        "reason": reason,
        "source": "",
        "by": "",
        "supersedes": "",
    }


def one(inp, key="WEB-1"):
    return {r["key"]: r for r in selection.decide(inp)}[key]


def verdict(inp, key="WEB-1"):
    r = one(inp, key)
    return r["in_out"], r["reason"]


def test_rule_1_closed():
    assert verdict(build({"WEB-1": {"state": "closed"}})) == ("out", "closed")


def test_rule_2_exclude_and_move():
    assert verdict(build({"WEB-1": {}}, rulings=[ruling("exclude", "WEB-1")])) == (
        "out",
        "owner-excluded",
    )
    r = one(build({"WEB-1": {}}, rulings=[ruling("move", "WEB-1", "Iteration 9")]))
    assert (r["in_out"], r["reason"], r["detail"]) == ("out", "moved", "Iteration 9")


def test_rule_3_include_comes_before_rule_4():
    inp = build(
        {"WEB-1": {}},
        rulings=[ruling("include", "WEB-1")],
        board={"WEB-1": "Iteration 9"},
        ending="Iteration 2",
        target="Iteration 3",
    )
    assert verdict(inp) == ("in", "owner-added")


def test_rule_4_other_iteration():
    inp = build(
        {"WEB-1": {}},
        board={"WEB-1": "Iteration 9"},
        ending="Iteration 2",
        target="Iteration 3",
    )
    assert verdict(inp) == ("out", "other-iteration")


def test_rule_5_carried_over():
    inp = build(
        {"WEB-1": {"iteration-fit": "stale"}},
        board={"WEB-1": "Iteration 2"},
        ending="Iteration 2",
        target="Iteration 3",
    )
    assert verdict(inp) == ("in", "carried-over")


def test_rule_6_release_milestone():
    assert verdict(build({"WEB-1": {}}, issues={"WEB-1": {"milestone": "v2"}})) == (
        "out",
        "release-milestone",
    )
    inp = build(
        {"WEB-1": {}},
        issues={"WEB-1": {"milestone": "v2"}},
        board={"WEB-1": "Iteration 3"},
        target="Iteration 3",
    )
    assert verdict(inp) == ("in", "ready")


def test_rule_7_held_outside_team():
    out = {"WEB-1": {"picked_up": "picked-up", "assignees": "stranger"}}
    assert verdict(build({"WEB-1": {}}, ongoing=out)) == ("out", "held-outside-team")
    mine = {"WEB-1": {"picked_up": "picked-up", "assignees": "lou-sample"}}
    assert verdict(build({"WEB-1": {}}, ongoing=mine)) == ("in", "ready")
    with_active = {
        "WEB-1": {"picked_up": "picked-up", "assignees": "lou-sample,stranger"}
    }
    assert verdict(build({"WEB-1": {}}, ongoing=with_active)) == ("in", "ready")
    left_and_outsider = {
        "WEB-1": {"picked_up": "picked-up", "assignees": "max-sample,stranger"}
    }
    assert verdict(build({"WEB-1": {}}, ongoing=left_and_outsider)) == (
        "out",
        "held-outside-team",
    )
    left_only = {
        "WEB-1": {"picked_up": "picked-up", "assignees": "max-sample"}
    }  # no outsider: the rule does not fire
    assert verdict(build({"WEB-1": {}}, ongoing=left_only)) == ("in", "ready")
    assert verdict(
        build(
            {"WEB-1": {}},
            ongoing={"WEB-1": {"picked_up": "none", "assignees": "stranger"}},
        )
    ) == ("in", "ready")


def test_rule_7_reads_pull_request_authors_and_branch_prefixes():
    no_assignee = {
        "WEB-1": {
            "picked_up": "picked-up",
            "assignees": "",
            "branches": "",
            "pull_requests": "names:7",
        }
    }
    assert verdict(
        build({"WEB-1": {}}, ongoing=no_assignee, authors={"WEB-1": ["stranger"]})
    ) == ("out", "held-outside-team")
    assert verdict(
        build({"WEB-1": {}}, ongoing=no_assignee, authors={"WEB-1": ["lou-sample"]})
    ) == ("in", "ready")
    branch = {
        "WEB-1": {
            "picked_up": "picked-up",
            "assignees": "",
            "branches": "stranger/issue-1-x",
            "pull_requests": "",
        }
    }
    assert verdict(build({"WEB-1": {}}, ongoing=branch)) == ("out", "held-outside-team")
    mine = {
        "WEB-1": {
            "picked_up": "picked-up",
            "assignees": "",
            "branches": "lou-sample/issue-1-x",
            "pull_requests": "",
        }
    }
    assert verdict(build({"WEB-1": {}}, ongoing=mine)) == ("in", "ready")
    kind = {
        "WEB-1": {
            "picked_up": "picked-up",
            "assignees": "",
            "branches": "fix/issue-1-x",
            "pull_requests": "",
        }
    }
    assert verdict(build({"WEB-1": {}}, ongoing=kind)) == (
        "in",
        "ready",
    )  # `fix` is a branch kind, not a login
    mixed = {
        "WEB-1": {
            "picked_up": "picked-up",
            "assignees": "lou-sample",
            "branches": "stranger/issue-1-x",
            "pull_requests": "",
        }
    }
    assert verdict(build({"WEB-1": {}}, ongoing=mixed)) == (
        "in",
        "ready",
    )  # an active team login is in the evidence


def test_pull_authors_come_from_the_current_snapshot(box, monkeypatch):
    pulls = {
        "WEB": [
            {"number": 7, "user": {"login": "stranger"}},
            {"number": 8, "user": {"login": "lou-sample"}},
        ]
    }
    monkeypatch.setattr(
        selection.snapshot, "load_current", lambda run: {"pulls.json": pulls}
    )
    ongoing = {
        "WEB-1": {"pull_requests": "closes:7,names:9"},
        "WEB-2": {"pull_requests": ""},
        "WEB-3": {"pull_requests": "names:8"},
    }
    assert selection.pull_authors(box, ongoing) == {
        "WEB-1": ["stranger"],
        "WEB-3": ["lou-sample"],
    }
    monkeypatch.setattr(selection.snapshot, "load_current", lambda run: None)
    assert selection.pull_authors(box, ongoing) == {}


def _fact(key, **kw):
    from lib import live

    row = {c: "" for c in live.FACT_COLUMNS}
    row.update(
        key=key,
        state="open",
        board_value=live.NO_ITERATION,
        blocker_read="ok",
        carry="no",
        picked_up="no",
    )
    return {**row, **kw}


def test_a_rebuild_reads_the_live_projection_over_the_snapshot(box):
    from lib import live

    box.p("live").mkdir(exist_ok=True)
    tables.write(
        box.p("live", "plan-facts.tsv"),
        [
            _fact("WEB-1", board_value="Iteration 99"),
            _fact("WEB-2", state="closed", board_value="Iteration 4"),
            _fact("WEB-3", board_value=live.NOT_ON_BOARD, milestone="v2"),
            _fact("WEB-4", board_value=live.NO_ITERATION),
        ],
        "plan-facts.tsv",
    )
    board = {k: "Iteration 4" for k in ("WEB-1", "WEB-2", "WEB-3", "WEB-4", "WEB-5")}
    state_of = {k: "open" for k in board}
    issues = {"WEB-3": {"key": "WEB-3", "milestone": ""}}
    rows = [{"key": k, "title": "t", "state": "open"} for k in board]
    out = selection._overlay_live(box, rows, board, state_of, issues)
    # moved to another iteration, closed, taken off the board, no iteration left: each as GitHub says now
    assert board == {
        "WEB-1": "Iteration 99",
        "WEB-2": "Iteration 4",
        "WEB-5": "Iteration 4",
    }
    assert state_of["WEB-2"] == "closed" and state_of["WEB-1"] == "open"
    assert [r["state"] for r in out] == ["open", "closed", "open", "open", "open"]
    assert issues["WEB-3"]["milestone"] == "v2"
    # the rules then select on the live values: rule 4 and rule 1
    inp = build(
        {"WEB-1": {}, "WEB-2": {}},
        board=board,
        ending="Iteration 3",
        target="Iteration 4",
    )
    inp.rows = [r for r in out if r["key"] in ("WEB-1", "WEB-2")]
    assert verdict(inp, "WEB-1")[:2] == ("out", "other-iteration")
    assert verdict(inp, "WEB-2")[:2] == ("out", "closed")


def test_the_live_delta_is_what_the_projection_changes_in_the_selection_inputs(box):
    from lib import live

    assert selection.live_delta(box) == []  # no projection file
    tables.write(
        box.p("keys.tsv"),
        [
            {
                "key": "WEB-12",
                "repo": "sample-org/web",
                "repo_node_id": "R_1",
                "number": "12",
                "issue_node_id": "I_12",
                "state": "open",
                "title": "Fix the invoice total",
                "assignees": "lou-sample",
                "board_item_id": "",
                "iteration": "Iteration 3",
            }
        ],
        "keys.tsv",
    )
    tables.write(
        box.p("issues.tsv"),
        [
            {
                "key": "WEB-12",
                "title": "Fix the invoice total",
                "state": "open",
                "labels": "",
                "assignees": "lou-sample",
                "issue_type": "",
                "milestone": "",
                "parent": "",
                "created_at": "2026-12-01T00:00:00Z",
                "updated_at": "2026-12-01T00:00:00Z",
            }
        ],
        "issues.tsv",
    )

    def projection(**kw):
        tables.write(
            box.p("live", "plan-facts.tsv"),
            [_fact("WEB-12", board_value="Iteration 3", **kw)],
            "plan-facts.tsv",
        )

    box.p("live").mkdir(exist_ok=True)
    projection()  # the first read agrees with the snapshot
    assert selection.live_delta(box) == []
    projection(assignees="max-sample")  # a column the selection does not read
    assert selection.live_delta(box) == []
    projection(state="closed")
    assert selection.live_delta(box) == [["WEB-12", "Iteration 3", "closed", ""]]
    tables.write(
        box.p("live", "plan-facts.tsv"),
        [_fact("WEB-12", board_value=live.NOT_ON_BOARD)],
        "plan-facts.tsv",
    )
    assert selection.live_delta(box) == [["WEB-12", "", "open", ""]]


def test_the_blocker_links_come_from_the_live_rows_that_could_read_them(box):
    def snapshot(*pairs):
        tables.write(
            box.p("blocked-by.tsv"),
            [{"key": k, "blocker": b, "blocker_state": s} for k, b, s in pairs],
            "blocked-by.tsv",
        )

    def projection(*rows):
        box.p("live").mkdir(exist_ok=True)
        tables.write(box.p("live", "plan-facts.tsv"), list(rows), "plan-facts.tsv")

    snapshot(
        ("WEB-1", "WEB-2", "open"),
        ("WEB-3", "WEB-4", "open"),
        ("WEB-5", "WEB-6", "closed"),
    )
    assert selection.blocker_pairs(box) == [("WEB-1", "WEB-2"), ("WEB-3", "WEB-4")]
    assert selection.blocker_delta(box) == []  # no projection file
    # WEB-1 was read and is free now; WEB-2 gained a blocker in another repository; WEB-3's read failed; WEB-4 agrees
    projection(
        _fact("WEB-1"),
        _fact("WEB-2", open_blockers="WEB-4,other-org/lib#7"),
        _fact("WEB-3", blocker_read="unknown"),
    )
    assert selection.blocker_pairs(box) == [
        ("WEB-3", "WEB-4"),
        ("WEB-2", "WEB-4"),
        ("WEB-2", "other-org/lib#7"),
    ]
    assert selection.blocker_delta(box) == [
        ["WEB-2", "WEB-4", "added"],
        ["WEB-2", "other-org/lib#7", "added"],
        ["WEB-1", "WEB-2", "removed"],
    ]
    projection(
        _fact("WEB-1", open_blockers="WEB-2"), _fact("WEB-3", open_blockers="WEB-4")
    )
    assert (
        selection.blocker_delta(box) == []
    )  # a read that agrees with the snapshot changes nothing
    # a pull since the last live read: the older projection is not read and the snapshot's links stand
    projection(_fact("WEB-1"), _fact("WEB-3"))
    assert selection.blocker_pairs(box) == []  # the newer projection frees both
    newer = box.p("live", "plan-facts.tsv").stat().st_mtime_ns + 10**9
    os.utime(box.p("blocked-by.tsv"), ns=(newer, newer))
    assert selection.blocker_pairs(box) == [("WEB-1", "WEB-2"), ("WEB-3", "WEB-4")]
    assert selection.blocker_delta(box) == []


def test_a_rebuild_without_a_live_projection_changes_nothing(box):
    board, state_of = {"WEB-1": "Iteration 4"}, {"WEB-1": "open"}
    rows = [{"key": "WEB-1", "title": "t", "state": "open"}]
    assert selection._overlay_live(box, rows, board, state_of, {}) is rows
    assert board == {"WEB-1": "Iteration 4"} and state_of == {"WEB-1": "open"}


def test_rule_8_umbrella_unless_ruled_real_work():
    assert verdict(build({"WEB-1": {}}, children={"WEB-1": ["WEB-2"]})) == (
        "out",
        "umbrella",
    )
    inp = build(
        {"WEB-1": {}},
        children={"WEB-1": ["WEB-2"]},
        rulings=[ruling("umbrella-real-work", "WEB-1")],
    )
    assert verdict(inp) == ("in", "ready")


@pytest.mark.parametrize(
    "changes,reason",
    [
        ({"iteration-fit": "close-candidate"}, "close-candidate"),
        ({"still-relevant": "already-done"}, "close-candidate"),
        ({"iteration-fit": "stale"}, "stale"),
        ({"still-relevant": "stale"}, "stale"),
    ],
)
def test_rule_9_close_and_stale_are_proposals(changes, reason):
    assert verdict(build({"WEB-1": changes})) == ("out", reason)


def test_rule_10_hold():
    assert verdict(build({"WEB-1": {"gate": "hold: owner waits for legal"}})) == (
        "out",
        "hold",
    )
    assert verdict(build({"WEB-1": {"gate": "spend: a paid plan"}})) == ("in", "ready")


def test_rule_11_too_large():
    assert verdict(build({"WEB-1": {"architecture-change": "large"}})) == (
        "out",
        "too-large",
    )
    assert verdict(build({"WEB-1": {"iteration-fit": "too-large"}})) == (
        "out",
        "too-large",
    )


def test_rule_12_not_now():
    q = "- Ship the export too? | scope | not-now"
    assert verdict(build({"WEB-1": {"open-questions": q}})) == ("out", "not-now")


def test_rule_13_question_too_large():
    q = "- Which format? | design | issue-owner-decides"
    assert verdict(build({"WEB-1": {"open-questions": q, "size": "XL"}})) == (
        "out",
        "question-too-large",
    )
    assert verdict(build({"WEB-1": {"open-questions": q, "size": "M"}})) == (
        "in",
        "ready",
    )
    recommended = "- Which format? | design | use csv"
    assert verdict(build({"WEB-1": {"open-questions": recommended, "size": "XL"}})) == (
        "in",
        "ready",
    )


@pytest.mark.parametrize(
    "fit,reason",
    [
        ("ready", "ready"),
        ("needs-dependency", "after-dependency"),
        ("needs-decision", "answered-in-work"),
    ],
)
def test_rule_14_in_by_fit(fit, reason):
    assert verdict(build({"WEB-1": {"iteration-fit": fit}})) == ("in", reason)


def test_rule_15_no_writer_names_why():
    r = one(build({"WEB-1": {"needs": "ops"}}))
    assert (r["in_out"], r["reason"]) == ("out", "no-writer")
    assert "lou: lacks ops" in r["detail"] and "max: not active (left)" in r["detail"]


def test_rule_15_read_only_access_is_no_writer():
    cfg = {"people": [{**PEOPLE[0], "access": {"WEB": "read"}}]}
    assert verdict(build({"WEB-1": {}}, cfg=cfg)) == ("out", "no-writer")


def test_rule_15_live_access_binds_when_stricter():
    inp = build({"WEB-1": {}}, live_access={"lou": {"WEB": "read"}})
    assert verdict(inp) == ("out", "no-writer")
    assert verdict(build({"WEB-1": {}}, live_access={"lou": {"WEB": "unknown"}})) == (
        "in",
        "ready",
    )


def test_rule_15_person_ruling_leaves_one_candidate():
    assert verdict(
        build({"WEB-1": {"needs": "ops"}}, rulings=[ruling("person", "WEB-1", "lou")])
    ) == ("out", "no-writer")


def test_rule_16_behind_left_out_names_the_prerequisite():
    inp = build(
        {
            "WEB-1": {"hard-depends-on": "WEB-2"},
            "WEB-2": {"iteration-fit": "hold", "gate": "hold: wait"},
        }
    )
    r = one(inp)
    assert (r["in_out"], r["reason"], r["detail"]) == (
        "out",
        "behind-left-out",
        "WEB-2",
    )


def test_rule_16_cascades_to_a_fixpoint():
    inp = build(
        {
            "WEB-1": {"hard-depends-on": "WEB-2"},
            "WEB-2": {"hard-depends-on": "WEB-3"},
            "WEB-3": {"architecture-change": "large"},
        }
    )
    got = {r["key"]: (r["reason"], r["detail"]) for r in selection.decide(inp)}
    assert got["WEB-2"] == ("behind-left-out", "WEB-3") and got["WEB-1"] == (
        "behind-left-out",
        "WEB-2",
    )


def test_rule_16_closed_prerequisite_is_not_a_reason():
    inp = build({"WEB-1": {"hard-depends-on": "WEB-2"}, "WEB-2": {"state": "closed"}})
    assert verdict(inp) == ("in", "ready")


def test_rule_16_carried_over_story_gets_an_after_line_not_removal():
    inp = build(
        {
            "WEB-1": {"hard-depends-on": "WEB-2"},
            "WEB-2": {"architecture-change": "large"},
        },
        board={"WEB-1": "Iteration 2"},
        ending="Iteration 2",
        target="Iteration 3",
    )
    r = one(inp)
    assert (r["in_out"], r["reason"], r["detail"]) == (
        "in",
        "carried-over",
        "after WEB-2",
    )


def test_rule_16_owner_added_story_gets_an_after_line():
    inp = build(
        {
            "WEB-1": {"hard-depends-on": "WEB-2"},
            "WEB-2": {"architecture-change": "large"},
        },
        rulings=[ruling("include", "WEB-1")],
    )
    assert (one(inp)["reason"], one(inp)["detail"]) == ("owner-added", "after WEB-2")


def test_umbrella_is_never_selected_without_a_ruling():
    inp = build({"WEB-1": {}, "WEB-2": {}}, children={"WEB-1": ["WEB-2"]})
    assert {r["key"]: r["in_out"] for r in selection.decide(inp)} == {
        "WEB-1": "out",
        "WEB-2": "in",
    }


def test_every_issue_is_in_or_out_and_a_second_pass_changes_nothing():
    inp = build(
        {
            "WEB-1": {},
            "WEB-2": {"iteration-fit": "stale"},
            "WEB-3": {"hard-depends-on": "WEB-2"},
            "WEB-4": {"state": "closed"},
        }
    )
    rows = selection.decide(inp)
    assert sorted(r["key"] for r in rows) == ["WEB-1", "WEB-2", "WEB-3", "WEB-4"]
    assert selection.check(inp, rows) == []
    assert not [r for r in rows if r["key"] == "WEB-4" and r["in_out"] == "in"]


def test_check_refuses_a_missing_row_a_closed_issue_in_and_a_bad_reason():
    inp = build({"WEB-1": {}, "WEB-2": {"state": "closed"}})
    rows = selection.decide(inp)
    assert any("every open" in p for p in selection.check(inp, rows[:1]))
    bad = [dict(r) for r in rows]
    bad[1].update(in_out="in", reason="ready")
    assert any("closed issue is in" in p for p in selection.check(inp, bad))
    worse = [dict(rows[0], reason="because")] + rows[1:]
    assert any("not a closed in reason" in p for p in selection.check(inp, worse))


def test_check_refuses_when_a_second_pass_would_change_the_selection():
    inp = build(
        {
            "WEB-1": {"hard-depends-on": "WEB-2"},
            "WEB-2": {"architecture-change": "large"},
        }
    )
    rows = selection.decide(inp)
    rows[0].update(
        in_out="in", reason="ready", detail=""
    )  # the fixpoint was not applied
    assert any("second pass" in p for p in selection.check(inp, rows))


def test_empty_selection_is_valid():
    inp = build({"WEB-1": {"iteration-fit": "stale"}})
    rows = selection.decide(inp)
    assert [r["in_out"] for r in rows] == ["out"] and selection.check(inp, rows) == []
    assert selection.check(build({}), []) == []


def test_card_and_gate_rulings_replace_card_fields():
    cards = {"WEB-1": dict(CARD, gate="hold: wait"), "WEB-2": dict(CARD)}
    selection.apply_card_rulings(
        cards, [ruling("gate", "WEB-1", "none"), ruling("card", "WEB-2:size", "XL")]
    )
    assert cards["WEB-1"]["gate"] == "none" and cards["WEB-2"]["size"] == "XL"


# ---------------------------------------------------------------- the verb
@pytest.fixture
def box(tmp_path, monkeypatch):
    w = World()
    w.issues["sample-org/web"] = [
        issue(12, ["lou-sample"], title="Fix the invoice total")
    ]
    w.issues["sample-org/docs"] = []
    w.board = [item(12, "sample-org/web", "Iteration 3")]
    run = make_run(tmp_path, w, monkeypatch)
    install_home(tmp_path, monkeypatch)
    return run


def drive(run, capsys):
    code = iterplan.main(["select", "--run", str(run.path), "--session", "s1"])
    lines = [
        ln for ln in capsys.readouterr().out.splitlines() if ln.startswith("ITERPLAN ")
    ]
    assert len(lines) == 1
    return code, lines[0]


def test_select_refuses_before_wave_4_ends(box, capsys):
    code, line = drive(box, capsys)
    assert (
        code == 1 and "failed" in line and not box.p("plan", "selection.tsv").exists()
    )


def test_select_writes_the_table_and_ends_wave_5(box, capsys, monkeypatch):
    monkeypatch.setattr(state, "ends_4", lambda run: True)
    inp = build({"WEB-1": {}, "WEB-2": {"iteration-fit": "stale"}})
    monkeypatch.setattr(selection, "load_inputs", lambda run, cfg, facts: inp)
    code, line = drive(box, capsys)
    assert code == 0 and "total=2" in line and "in=1" in line
    rows = tables.read(box.p("plan", "selection.tsv"))
    assert [(r["key"], r["in_out"], r["reason"]) for r in rows] == [
        ("WEB-1", "in", "ready"),
        ("WEB-2", "out", "stale"),
    ]
    assert state.ends_5(box)


def test_select_refuses_and_writes_nothing_when_accounting_fails(
    box, capsys, monkeypatch
):
    monkeypatch.setattr(state, "ends_4", lambda run: True)
    inp = build({"WEB-1": {}, "WEB-2": {}})
    monkeypatch.setattr(selection, "load_inputs", lambda run, cfg, facts: inp)
    monkeypatch.setattr(selection, "decide", lambda i: [])
    code, line = drive(box, capsys)
    assert (
        code == 1
        and "problems=" in line
        and not box.p("plan", "selection.tsv").exists()
    )


def test_select_refuses_an_issue_without_a_card(box, capsys, monkeypatch):
    monkeypatch.setattr(state, "ends_4", lambda run: True)
    inp = build({"WEB-1": {}})
    inp.cards.clear()
    monkeypatch.setattr(selection, "load_inputs", lambda run, cfg, facts: inp)
    code, line = drive(box, capsys)
    assert code == 1 and "no card for WEB-1" in line


def card_text(key, **changes):
    fields = {**CARD, **changes}
    return f"## {key}\n" + "".join(f"{k}: {v}\n" for k, v in fields.items())


def test_load_inputs_reads_the_run_files(box):
    box.p("plan").mkdir(exist_ok=True)
    krow = lambda k, n, st="open", it="": {  # noqa: E731
        "key": k,
        "repo": "sample-org/web",
        "repo_node_id": "R1",
        "number": str(n),
        "issue_node_id": f"I{n}",
        "state": st,
        "title": f"T {k}",
        "assignees": "",
        "board_item_id": "",
        "iteration": it,
    }
    tables.write(
        box.p("keys.tsv"),
        [
            krow("WEB-1", 1),
            krow("WEB-2", 2),
            krow("WEB-3", 3),
            krow("WEB-4", 4, it="Iteration 9"),
        ],
    )
    tables.write(
        box.p("manifest.tsv"),
        [
            {"key": k, "input_file": f"inputs/{k}.md", "batch": "01"}
            for k in ("WEB-1", "WEB-2", "WEB-3", "WEB-4")
        ],
    )
    (box.p("cards")).mkdir(exist_ok=True)
    box.p("cards", "batch-01.md").write_text(
        "Status: complete\n\n"
        + card_text("WEB-1", **{"hard-depends-on": "WEB-2"})
        + card_text("WEB-2")
        + card_text("WEB-3")
        + card_text("WEB-4"),
        encoding="utf-8",
    )
    tables.write(box.p("parents.tsv"), [{"child": "WEB-3", "parent": "WEB-2"}])
    tables.write(
        box.p("plan", "link-dependencies.tsv"),
        [
            {
                "from_key": "WEB-3",
                "to_key": "WEB-1",
                "kind": "hard",
                "scope": "",
                "condition": "",
                "evidence": "e",
            },
            {
                "from_key": "WEB-4",
                "to_key": "WEB-1",
                "kind": "partial",
                "scope": "part",
                "condition": "",
                "evidence": "e",
            },
        ],
    )
    box.p("plan", "buckets.md").write_text(
        "## Features\n\n## Themes\n\n### Theme: Money\nfeature: other\nfeature_reason: none\nevidence: x\n- WEB-1 | 1 | first\n- WEB-2 | 2 | next\n\n"
        "## Dependencies\n- WEB-2 -> WEB-1 | hard | - | - | the card says so\n",
        encoding="utf-8",
    )
    inp = selection.load_inputs(
        box,
        iterplan_config(box),
        {
            "iteration": {"title": "Iteration 3"},
            "ending_iteration": {"title": "Iteration 2"},
        },
    )
    assert [r["key"] for r in inp.rows] == ["WEB-1", "WEB-2", "WEB-3", "WEB-4"]
    assert inp.children == {"WEB-2": ["WEB-3"]}
    assert inp.theme_of == {"WEB-1": "Money", "WEB-2": "Money"}
    assert inp.hard_edges == [
        ("WEB-1", "WEB-2"),
        ("WEB-2", "WEB-1"),
        ("WEB-3", "WEB-1"),
    ]  # partial edges are not selection edges
    assert (
        inp.board["WEB-4"] == "Iteration 9"
        and inp.ending == "Iteration 2"
        and inp.target == "Iteration 3"
    )
    rows = {r["key"]: (r["in_out"], r["reason"]) for r in selection.decide(inp)}
    assert rows["WEB-2"] == ("out", "umbrella") and rows["WEB-4"] == (
        "out",
        "other-iteration",
    )
    assert rows["WEB-1"] == (
        "out",
        "behind-left-out",
    )  # WEB-1 needs WEB-2, which is an umbrella left out
    assert rows["WEB-3"] == (
        "out",
        "behind-left-out",
    )  # WEB-3 needs WEB-1, which went out in the same fixpoint


def iterplan_config(box):
    return iterplan.Ctx(args=None, run=box, session="s1").config()
