"""Selection, wave 5 (REQ 5.4): the sixteen rules, the accounting and the refusals of `select`."""

import iterplan  # noqa: E402
import pytest
from lib import live, selection, state, tables  # noqa: E402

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


def fact(key, state="open", board_value="Iteration 3"):
    """One row of live/plan-facts.tsv (the projection `live` keeps)."""
    return {
        **dict.fromkeys(live.FACT_COLUMNS, ""),
        "key": key,
        "state": state,
        "board_value": board_value,
        "blocker_read": "ok",
        "carry": "no",
        "picked_up": "no",
    }


def facts_world(box, facts_rows=None, milestones=None):
    """WEB-1 and WEB-2, both on the board in the target iteration (first snapshot); returns {key: (in_out, reason)} of a rebuild."""
    box.p("plan").mkdir(exist_ok=True)
    krow = lambda k, n: {  # noqa: E731
        "key": k,
        "repo": "sample-org/web",
        "repo_node_id": "R1",
        "number": str(n),
        "issue_node_id": f"I{n}",
        "state": "open",
        "title": f"T {k}",
        "assignees": "",
        "board_item_id": "",
        "iteration": "",
    }
    tables.write(box.p("keys.tsv"), [krow("WEB-1", 1), krow("WEB-2", 2)])
    tables.write(
        box.p("board.tsv"),
        [
            {
                "key": k,
                "item_id": f"PVTI_{k}",
                "iteration": "Iteration 3",
                "status": "",
                "size": "",
            }
            for k in ("WEB-1", "WEB-2")
        ],
    )
    tables.write(
        box.p("manifest.tsv"),
        [
            {"key": k, "input_file": f"inputs/{k}.md", "batch": "01"}
            for k in ("WEB-1", "WEB-2")
        ],
    )
    box.p("cards").mkdir(exist_ok=True)
    box.p("cards", "batch-01.md").write_text(
        "Status: complete\n\n" + card_text("WEB-1") + card_text("WEB-2"),
        encoding="utf-8",
    )
    if milestones is not None:  # the first snapshot's milestone of each key
        tables.write(
            box.p("issues.tsv"),
            [
                {
                    **dict.fromkeys(tables.schema("issues.tsv")["columns"], ""),
                    "key": k,
                    "title": f"T {k}",
                    "state": "open",
                    "milestone": milestones.get(k, ""),
                }
                for k in ("WEB-1", "WEB-2")
            ],
        )
    if facts_rows is not None:
        box.p("live").mkdir(exist_ok=True)
        tables.write(box.p("live", "plan-facts.tsv"), facts_rows)
    inp = selection.load_inputs(
        box,
        iterplan_config(box),
        {
            "iteration": {"title": "Iteration 3"},
            "ending_iteration": {"title": "Iteration 2"},
        },
    )
    return {r["key"]: (r["in_out"], r["reason"]) for r in selection.decide(inp)}


def test_a_rebuild_without_a_live_read_selects_as_the_first_snapshot_did(box):
    assert facts_world(box)["WEB-1"][0] == "in"


def test_a_rebuild_reads_the_live_board_value_and_drops_an_issue_that_moved(box):
    rows = facts_world(box, [fact("WEB-1", board_value="Iteration 9")])
    assert rows["WEB-1"] == ("out", "other-iteration")
    assert rows["WEB-2"][0] == "in"  # no plan-facts row: the first snapshot stands


def test_a_rebuild_reads_the_live_state_and_drops_a_closed_issue(box):
    rows = facts_world(box, [fact("WEB-1", state="closed")])
    assert rows["WEB-1"] == ("out", "closed")


def test_a_live_row_means_no_iteration_when_the_item_has_none_or_is_off_the_board(box):
    for value in (live.NO_ITERATION, live.NOT_ON_BOARD):
        rows = facts_world(box, [fact("WEB-1", board_value=value)])
        assert rows["WEB-1"][0] == "in", value


def test_a_rebuild_reads_the_live_pull_request_authors_and_drops_an_issue_with_outside_work(
    box,
):
    # no assignee: the only evidence is a pull request that the first snapshot did not hold, written by someone outside the team
    taken = {
        **fact("WEB-1", board_value=live.NO_ITERATION),
        "pull_requests": "closes:5",
        "pr_authors": "someone-outside",
        "picked_up": "yes",
        "evidence": "pull-request",
    }
    rows = facts_world(box, [taken])
    assert rows["WEB-1"] == ("out", "held-outside-team")
    assert rows["WEB-2"][0] == "in"  # no plan-facts row: the first snapshot stands
    # the same pull request written by a person of the team does not hold the issue
    inside = {**taken, "pr_authors": iterplan_config(box)["people"][0]["login"]}
    assert facts_world(box, [inside])["WEB-1"][0] == "in"


def test_a_rebuild_reads_the_live_branch_names_and_drops_an_issue_with_a_branch_of_someone_outside(
    box,
):
    # no assignee and no pull request: the only evidence is a branch that the first snapshot did not hold, named for someone outside the team
    taken = {
        **fact("WEB-1", board_value=live.NO_ITERATION),
        "branches": "stranger/wk1-fix",
        "picked_up": "yes",
        "evidence": "branch",
    }
    rows = facts_world(box, [taken])
    assert rows["WEB-1"] == ("out", "held-outside-team")
    assert rows["WEB-2"][0] == "in"  # no plan-facts row: the first snapshot stands
    # the same branch named for a person of the team does not hold the issue
    login = iterplan_config(box)["people"][0]["login"]
    inside = {**taken, "branches": f"{login}/wk1-fix"}
    assert facts_world(box, [inside])["WEB-1"][0] == "in"


def test_the_projection_keeps_the_branch_names_of_an_ongoing_row():
    og = {"WEB-1": {"branches": "stranger/wk1-fix,fix/web-1", "evidence": "branch"}}
    rows = live.projection(["WEB-1", "WEB-2"], {}, {}, [], og, set())
    assert [r["branches"] for r in rows] == ["stranger/wk1-fix,fix/web-1", ""]


def test_a_file_that_has_the_column_pr_authors_and_not_branches_is_still_read(box):
    facts_world(box)
    cols = tables.schema("plan-facts.tsv")["columns"]
    old = [
        c for c in cols if c != "branches"
    ]  # the header of the build that added pr_authors
    row = fact("WEB-1", board_value="Iteration 9")
    box.p("live").mkdir(exist_ok=True)
    box.p("live", "plan-facts.tsv").write_text(
        "\t".join(old) + "\n" + "\t".join(row[c] for c in old) + "\n"
    )
    read = tables.read(box.p("live", "plan-facts.tsv"))
    assert read[0]["board_value"] == "Iteration 9" and read[0]["branches"] == ""


def test_a_rebuild_takes_the_hard_blockers_of_a_key_from_the_last_live_read(box):
    facts_world(box, [])
    tables.write(
        box.p("blocked-by.tsv"),
        [
            {"key": "WEB-1", "blocker": "WEB-3", "blocker_state": "open"},
            {"key": "WEB-2", "blocker": "WEB-3", "blocker_state": "open"},
        ],
    )
    assert selection.open_blocker_pairs(box) == [("WEB-1", "WEB-3"), ("WEB-2", "WEB-3")]
    box.p("live").mkdir(exist_ok=True)
    gained = {**fact("WEB-1"), "open_blockers": "WEB-2"}
    unread = {**fact("WEB-2"), "blocker_read": "unknown"}
    tables.write(box.p("live", "plan-facts.tsv"), [gained, unread])
    # WEB-1: the live read replaces the snapshot's blockers; WEB-2: its blockers were not read live, so the snapshot's stay
    assert selection.open_blocker_pairs(box) == [("WEB-2", "WEB-3"), ("WEB-1", "WEB-2")]
    tables.write(box.p("live", "plan-facts.tsv"), [fact("WEB-1")])
    assert selection.open_blocker_pairs(box) == [("WEB-2", "WEB-3")]  # none left open


def test_a_rebuild_reads_the_live_assignees_and_drops_an_issue_taken_up_outside_the_team(
    box,
):
    taken = {
        **fact("WEB-1", board_value=live.NO_ITERATION),
        "assignees": "someone-outside",
        "picked_up": "yes",
    }
    rows = facts_world(box, [taken])
    assert rows["WEB-1"] == ("out", "held-outside-team")
    assert rows["WEB-2"][0] == "in"  # no plan-facts row: the first snapshot stands
    # a live read that shows nobody holding it keeps the issue in
    free = {**taken, "assignees": "", "picked_up": "no"}
    assert facts_world(box, [free])["WEB-1"][0] == "in"


def test_a_rebuild_reads_the_live_milestone_and_drops_an_issue_that_gained_a_release(
    box,
):
    gained = {**fact("WEB-1", board_value=live.NO_ITERATION), "milestone": "v2"}
    rows = facts_world(box, [gained], milestones={})
    assert rows["WEB-1"] == ("out", "release-milestone")
    assert rows["WEB-2"][0] == "in"  # no plan-facts row: the first snapshot stands
    # the live read also lets an issue that lost its milestone back in
    lost = {**fact("WEB-1", board_value=live.NO_ITERATION), "milestone": ""}
    assert facts_world(box, [lost], milestones={"WEB-1": "v2"})["WEB-1"][0] == "in"


def test_a_run_folder_made_before_a_projection_column_was_added_resumes_and_is_rewritten(
    box,
):
    facts_world(box)  # the run files a rebuild reads
    cols = tables.schema("plan-facts.tsv")["columns"]
    old = [
        c for c in cols if c != "pr_authors"
    ]  # the header of a run of an earlier build
    row = {**fact("WEB-1", board_value="Iteration 9")}
    box.p("live").mkdir(exist_ok=True)
    box.p("live", "plan-facts.tsv").write_text(
        "\t".join(old) + "\n" + "\t".join(row[c] for c in old) + "\n"
    )
    facts = {
        "iteration": {"title": "Iteration 3"},
        "ending_iteration": {"title": "Iteration 2"},
    }
    inp = selection.load_inputs(box, iterplan_config(box), facts)
    assert inp.board["WEB-1"] == "Iteration 9"  # the live row was read
    assert selection.open_blocker_pairs(box) == []
    result = {
        "detail": [],
        "rows": [fact("WEB-2")],
        "owner_counts": {},
        "new_issues": [],
    }
    live.write(box, result, "20261215T000000Z", "2026-12-15T00:00:00Z", [])
    text = box.p("live", "plan-facts.tsv").read_text().splitlines()
    assert text[0].split("\t") == cols  # the next write gives the file the full header
    assert {r["key"] for r in tables.read(box.p("live", "plan-facts.tsv"))} == {
        "WEB-1",
        "WEB-2",
    }


def test_the_live_write_keeps_the_projection_row_of_a_key_that_left_the_plan(box):
    box.p("live").mkdir(exist_ok=True)
    tables.write(
        box.p("live", "plan-facts.tsv"),
        [fact("WEB-1", board_value="Iteration 9"), fact("WEB-2")],
    )
    result = {
        "detail": [],
        "rows": [fact("WEB-2")],
        "owner_counts": {},
        "new_issues": [],
    }
    live.write(box, result, "20261215T000000Z", "2026-12-15T00:00:00Z", [])
    kept = {r["key"]: r for r in tables.read(box.p("live", "plan-facts.tsv"))}
    assert kept["WEB-1"]["board_value"] == "Iteration 9" and "WEB-2" in kept
    assert facts_world(box)["WEB-1"] == ("out", "other-iteration")
