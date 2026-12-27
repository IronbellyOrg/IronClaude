"""Assignment, wave 6: the candidate filter, the seven rules, whole themes, the light profile and the leaving person."""

import iterplan  # noqa: E402
import pytest
from lib import assignment, state, tables  # noqa: E402

from .snapworld import World, issue, item, make_run  # noqa: E402
from .test_select import build, ruling  # noqa: E402


def person(
    pid, status="active", access="write", caps=("billing",), load="normal", share=1
):
    return {
        "id": pid,
        "login": f"{pid}-sample",
        "status": status,
        "access": {"WEB": access},
        "capabilities": list(caps),
        "load": load,
        "share": share,
    }


PLAIN = [
    person("lou", caps=("billing", "ops")),
    person("max"),
    person("gone", status="leaving"),
]
PEOPLE = [*PLAIN[:2], person("sam", load="light"), PLAIN[2]]
AREAS = [
    {"id": "billing", "owner": "max", "meaning": "money", "title_words": ["invoice"]}
]
LIGHT = {
    "sizes": ["XS", "S"],
    "max_share_percent": 50,
    "max_stories": 2,
    "exclude": ["architecture-change", "dependency"],
}


def mk(spec, people=None, same_owner=(), assignees=None, light=None, **sel_extra):
    """spec: key -> card changes (theme, size, needs, area, gate ...). Every key is selected."""
    cfg = {"people": people or PLAIN, "areas": AREAS, "light_profile": light or LIGHT}
    sel = build(spec, cfg=cfg, **sel_extra)
    selected = [{"key": k, "theme": sel.cards[k]["theme"]} for k in spec]
    shared = {k for pair in same_owner for k in pair}
    return assignment.Inputs(
        sel=sel,
        selected=selected,
        same_owner=list(same_owner),
        shared_scope=shared,
        assignees=assignees or {},
    )


def got(inp):
    out = assignment.assign(inp)
    assert not out.no_owner
    return {r["key"]: (r["person"], r["rule"]) for r in out.rows}


def row(inp, key):
    return {r["key"]: r for r in assignment.assign(inp).rows}[key]


# ---------------------------------------------------------------- the candidate filter
def test_candidate_needs_active_write_and_capabilities():
    inp = mk({"WEB-1": {"needs": "ops"}})
    assert [
        p["id"] for p in (q for q in PEOPLE if assignment.is_candidate(inp, q, "WEB-1"))
    ] == ["lou"]  # max lacks ops, gone is leaving, sam lacks ops
    read_only = [person("lou", access="read", caps=("ops",)), person("max")]
    assert got(mk({"WEB-1": {}}, people=read_only)) == {"WEB-1": ("max", "theme-owner")}


def test_a_story_with_no_candidate_is_reported_not_assigned():
    out = assignment.assign(mk({"WEB-1": {"needs": "security"}}))
    assert out.no_owner == ["WEB-1"] and out.rows == []


# ---------------------------------------------------------------- rule 1
def test_rule_1_person_ruling():
    assert got(mk({"WEB-1": {}}, rulings=[ruling("person", "WEB-1", "max")])) == {
        "WEB-1": ("max", "person-ruling")
    }


def test_rule_1_a_ruling_for_a_non_candidate_falls_through():
    for who in (
        "gone",
        "sam",
    ):  # a leaving person, and a light person for a story outside the profile
        inp = mk(
            {"WEB-1": {"size": "L"}},
            people=PEOPLE,
            rulings=[ruling("person", "WEB-1", who)],
        )
        assert got(inp)["WEB-1"][1] == "theme-owner"


# ---------------------------------------------------------------- rule 2
def test_rule_2_picked_up_work_stays():
    og = {
        "WEB-1": {
            "picked_up": "picked-up",
            "assignees": "max-sample",
            "branches": "",
            "pull_requests": "",
        }
    }
    assert got(mk({"WEB-1": {}}, ongoing=og)) == {"WEB-1": ("max", "picked-up")}


# ---------------------------------------------------------------- rule 3
def test_rule_3_area_owner():
    assert got(mk({"WEB-1": {"area": "billing"}})) == {"WEB-1": ("max", "area-owner")}


# ---------------------------------------------------------------- rule 4
def test_rule_4_eligible_github_assignee():
    assert got(mk({"WEB-1": {}}, assignees={"WEB-1": ["lou-sample"]})) == {
        "WEB-1": ("lou", "github-assignee")
    }


# ---------------------------------------------------------------- rule 5
def test_rule_5_same_owner_pair_follows_the_placed_member():
    inp = mk(
        {"WEB-1": {"theme": "A"}, "WEB-2": {"theme": "B"}},
        same_owner=[("WEB-1", "WEB-2")],
        rulings=[ruling("person", "WEB-1", "max")],
    )
    assert got(inp) == {
        "WEB-1": ("max", "person-ruling"),
        "WEB-2": ("max", "same-owner"),
    }
    assert (
        row(inp, "WEB-2")["split_rule"] == "same-owner"
    )  # it left its theme's owner for a rule between 1 and 5


# ---------------------------------------------------------------- rule 6, whole themes and splits
def test_rule_6_a_theme_goes_whole_to_the_person_holding_most_of_it():
    inp = mk(
        {"WEB-1": {"theme": "A"}, "WEB-2": {"theme": "A"}, "WEB-3": {"theme": "A"}},
        assignees={"WEB-2": ["max-sample"], "WEB-3": ["max-sample"]},
    )
    out = assignment.assign(inp)
    assert {(r["person"], r["rule"]) for r in out.rows} == {
        ("max", "theme-owner"),
        ("max", "github-assignee"),
    }
    assert {r["person"] for r in out.rows} == {"max"} and not any(
        r["split_rule"] for r in out.rows
    )
    assert (
        out.themes[0]["owner"],
        out.themes[0]["basis"],
        out.themes[0]["stories"],
    ) == ("max", "most-held", "WEB-1,WEB-2,WEB-3")


def test_rule_6_theme_owner_ruling_wins_the_proposal():
    inp = mk({"WEB-1": {"theme": "A"}}, rulings=[ruling("theme-owner", "A", "max")])
    out = assignment.assign(inp)
    assert (out.themes[0]["owner"], out.themes[0]["basis"]) == (
        "max",
        "theme-owner-ruling",
    ) and out.rows[0]["person"] == "max"


# ---------------------------------------------------------------- rule 7 and the light profile
LIGHT_PEOPLE = [person("lou"), person("max"), person("sam", load="light")]


def light_spec(**changes):
    spec = {
        "WEB-1": {"theme": "A", "size": "S"},
        "WEB-2": {"theme": "A", "size": "S"},
        "WEB-3": {"theme": "B", "size": "XS"},
        "WEB-4": {"theme": "B", "size": "XS"},
        "WEB-5": {"theme": "B", "size": "S"},
        "WEB-6": {"theme": "C", "size": "L"},
    }
    for k, v in changes.items():
        spec[k.replace("_", "-")] = {**spec[k.replace("_", "-")], **v}
    return spec


def test_rule_7_light_person_takes_the_smallest_whole_theme_within_the_ceiling():
    out = assignment.assign(mk(light_spec(), people=LIGHT_PEOPLE))
    moved = {r["key"] for r in out.rows if r["rule"] == "light-rule"}
    assert moved == {
        "WEB-1",
        "WEB-2",
    }  # ceiling min(50% of 6 = 3, max_stories 2) = 2; theme A has 2 stories, theme B 3
    assert all(
        r["person"] == "sam" and r["split_rule"] == "light-rule"
        for r in out.rows
        if r["key"] in moved
    )


# ---------------------------------------------------------------- the leaving person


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
    code = iterplan.main(["assign", "--run", str(run.path)])
    lines = [
        ln for ln in capsys.readouterr().out.splitlines() if ln.startswith("ITERPLAN ")
    ]
    assert len(lines) == 1
    return code, lines[0]


def test_assign_refuses_before_wave_5_ends(box, capsys):
    code, line = drive(box, capsys)
    assert (
        code == 1 and "failed" in line and not box.p("plan", "assignment.tsv").exists()
    )


def test_assign_writes_both_tables_and_ends_wave_6(box, capsys, monkeypatch):
    state.end_wave(box, 5)
    inp = mk(
        {"WEB-1": {"theme": "A"}, "WEB-2": {"theme": "A"}},
        assignees={"WEB-1": ["gone-sample"]},
    )
    monkeypatch.setattr(assignment, "load_inputs", lambda run, cfg, facts: inp)
    code, line = drive(box, capsys)
    assert (
        code == 0
        and "stories=2" in line
        and "themes=1" in line
        and "start_checks=1" in line
    )
    rows = tables.read(box.p("plan", "assignment.tsv"))
    assert [(r["key"], r["person"], r["start_check"]) for r in rows] == [
        ("WEB-1", "lou", "yes"),
        ("WEB-2", "lou", "no"),
    ]
    assert tables.read(box.p("plan", "themes.tsv"))[0]["stories"] == "WEB-1,WEB-2"
    assert state.ended(box, 6)


def test_assign_with_a_story_without_candidate_is_exit_1_with_the_code_and_writes_nothing(
    box, capsys, monkeypatch
):
    state.end_wave(box, 5)
    inp = mk({"WEB-1": {"needs": "security"}})
    monkeypatch.setattr(assignment, "load_inputs", lambda run, cfg, facts: inp)
    code, line = drive(box, capsys)
    assert code == 1 and "E-ITER-NO-OWNER" in line and "first=WEB-1" in line
    assert (
        not box.p("plan", "assignment.tsv").exists()
        and not box.p("plan", "themes.tsv").exists()
    )


def test_a_stopped_first_write_of_assign_leaves_its_wave_not_ended(
    box, capsys, monkeypatch
):
    state.end_wave(box, 5)
    state.end_wave(box, 6)
    inp = mk({"WEB-1": {"theme": "A"}})
    monkeypatch.setattr(assignment, "load_inputs", lambda run, cfg, facts: inp)

    def stop(*args, **kwargs):
        raise RuntimeError("stopped")

    monkeypatch.setattr(tables, "write", stop)
    assert drive(box, capsys)[0] == 2
    assert not state.ended(box, 6)
