"""Selection, wave 5: the sixteen rules, the accounting and the refusals of `select`."""

import iterplan  # noqa: E402
import pytest
from lib import selection, state, tables  # noqa: E402

from .snapworld import World, issue, item, make_run  # noqa: E402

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


def test_rule_15_no_writer_names_why():
    r = one(build({"WEB-1": {"needs": "ops"}}))
    assert (r["in_out"], r["reason"]) == ("out", "no-writer")
    assert "lou: lacks ops" in r["detail"] and "max: not active (left)" in r["detail"]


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


def test_empty_selection_is_valid():
    inp = build({"WEB-1": {"iteration-fit": "stale"}})
    rows = selection.decide(inp)
    assert [r["in_out"] for r in rows] == ["out"] and selection.check(inp, rows) == []
    assert selection.check(build({}), []) == []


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
    return run


def drive(run, capsys):
    code = iterplan.main(["select", "--run", str(run.path)])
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
    state.end_wave(box, 4)
    inp = build({"WEB-1": {}, "WEB-2": {"iteration-fit": "stale"}})
    monkeypatch.setattr(selection, "load_inputs", lambda run, cfg, facts: inp)
    code, line = drive(box, capsys)
    assert code == 0 and "total=2" in line and "in=1" in line
    rows = tables.read(box.p("plan", "selection.tsv"))
    assert [(r["key"], r["in_out"], r["reason"]) for r in rows] == [
        ("WEB-1", "in", "ready"),
        ("WEB-2", "out", "stale"),
    ]
    assert state.ended(box, 5)


def card_text(key, **changes):
    fields = {**CARD, **changes}
    return f"## {key}\n" + "".join(f"{k}: {v}\n" for k, v in fields.items())


def test_a_stopped_first_write_of_select_leaves_its_wave_not_ended(
    box, capsys, monkeypatch
):
    state.end_wave(box, 4)
    state.end_wave(box, 5)
    inp = build({"WEB-1": {}})
    monkeypatch.setattr(selection, "load_inputs", lambda run, cfg, facts: inp)

    def stop(*args, **kwargs):
        raise RuntimeError("stopped")

    monkeypatch.setattr(tables, "write", stop)
    assert drive(box, capsys)[0] == 2
    assert not state.ended(box, 5)
