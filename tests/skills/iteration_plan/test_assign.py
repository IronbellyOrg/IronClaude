"""Assignment, wave 6 (REQ 6): the candidate filter, the seven rules, whole themes, the light profile and the leaving person."""

import iterplan  # noqa: E402
import pytest
from lib import assignment, state, tables  # noqa: E402

from .snapworld import World, install_home, issue, item, make_run  # noqa: E402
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


def test_live_read_binds_when_stricter_and_unknown_counts_from_config():
    inp = mk(
        {"WEB-1": {}}, people=[person("lou")], live_access={"lou": {"WEB": "unknown"}}
    )
    out = assignment.assign(inp)
    assert [(r["person"], r["detail"]) for r in out.rows] == [
        ("lou", "access not verified")
    ]
    assert out.unverified == [("lou", "WEB")]
    out = assignment.assign(
        mk({"WEB-1": {}}, people=[person("lou")], live_access={"lou": {"WEB": "read"}})
    )
    assert out.no_owner == ["WEB-1"]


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


@pytest.mark.parametrize("who", ["gone-sample", "stranger", ""])
def test_rule_2_not_for_a_leaving_or_outside_person(who):
    og = {
        "WEB-1": {
            "picked_up": "picked-up",
            "assignees": who,
            "branches": "",
            "pull_requests": "",
        }
    }
    assert got(mk({"WEB-1": {}}, ongoing=og))["WEB-1"][1] == "theme-owner"


# ---------------------------------------------------------------- rule 3
def test_rule_3_area_owner():
    assert got(mk({"WEB-1": {"area": "billing"}})) == {"WEB-1": ("max", "area-owner")}


def test_rule_3_ineligible_area_owner_falls_to_the_next_rule():
    assert got(mk({"WEB-1": {"area": "billing", "needs": "ops"}})) == {
        "WEB-1": ("lou", "theme-owner")
    }


# ---------------------------------------------------------------- rule 4
def test_rule_4_eligible_github_assignee():
    assert got(mk({"WEB-1": {}}, assignees={"WEB-1": ["lou-sample"]})) == {
        "WEB-1": ("lou", "github-assignee")
    }


@pytest.mark.parametrize("login", ["gone-sample", "stranger"])
def test_rule_4_ignores_a_leaving_or_outside_assignee(login):
    assert (
        got(mk({"WEB-1": {}}, assignees={"WEB-1": [login]}))["WEB-1"][1]
        == "theme-owner"
    )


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


def test_rule_5_does_not_move_two_members_placed_by_rules_1_to_4():
    inp = mk(
        {"WEB-1": {}, "WEB-2": {}},
        same_owner=[("WEB-1", "WEB-2")],
        rulings=[ruling("person", "WEB-1", "max"), ruling("person", "WEB-2", "lou")],
    )
    assert got(inp) == {
        "WEB-1": ("max", "person-ruling"),
        "WEB-2": ("lou", "person-ruling"),
    }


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


def test_rule_6_without_holders_the_lowest_ratio_decides_and_share_weights_it():
    people = [person("lou", share=1), person("max", share=2)]
    spec = {
        "WEB-1": {"theme": "A"},
        "WEB-2": {"theme": "A"},
        "WEB-3": {"theme": "B"},
        "WEB-4": {"theme": "B"},
        "WEB-5": {"theme": "C"},
    }
    out = assignment.assign(mk(spec, people=people))
    owners = {t["theme"]: (t["owner"], t["basis"]) for t in out.themes}
    # A (2 stories) -> lou (tie, config order); B -> max (0 of 2 against lou's 2 of 1); C -> max (2 of 2 against lou's 2 of 1)
    assert owners == {
        "A": ("lou", "lowest-ratio"),
        "B": ("max", "lowest-ratio"),
        "C": ("max", "lowest-ratio"),
    }
    assert not any(r["split_rule"] for r in out.rows)


def test_rule_6_theme_owner_ruling_wins_the_proposal():
    inp = mk({"WEB-1": {"theme": "A"}}, rulings=[ruling("theme-owner", "A", "max")])
    out = assignment.assign(inp)
    assert (out.themes[0]["owner"], out.themes[0]["basis"]) == (
        "max",
        "theme-owner-ruling",
    ) and out.rows[0]["person"] == "max"


def test_a_theme_part_is_one_theme_for_assignment():
    inp = mk({"WEB-1": {"theme": "A/1"}, "WEB-2": {"theme": "A/2"}})
    out = assignment.assign(inp)
    assert (
        len(out.themes) == 1
        and {r["person"] for r in out.rows} == {"lou"}
        and {r["theme"] for r in out.rows} == {"A"}
    )


def test_a_split_names_its_rule_when_the_owner_lacks_capability_or_access():
    inp = mk(
        {"WEB-1": {"theme": "A"}, "WEB-2": {"theme": "A", "needs": "ops"}},
        rulings=[ruling("theme-owner", "A", "max")],
    )
    assert (row(inp, "WEB-2")["person"], row(inp, "WEB-2")["split_rule"]) == (
        "lou",
        "no-capability",
    ) and row(inp, "WEB-1")["split_rule"] == ""
    people = [person("lou"), person("max", access="read")]
    inp = mk(
        {"WEB-1": {"theme": "A"}},
        people=people,
        rulings=[ruling("theme-owner", "A", "max")],
    )
    assert (row(inp, "WEB-1")["person"], row(inp, "WEB-1")["split_rule"]) == (
        "lou",
        "no-access",
    )


def test_a_theme_stays_with_one_person_unless_a_split_rule_fires():
    spec = {f"WEB-{i}": {"theme": "A"} for i in range(1, 5)}
    out = assignment.assign(mk(spec))
    assert len({r["person"] for r in out.rows}) == 1 and not any(
        r["split_rule"] for r in out.rows
    )
    out = assignment.assign(mk(spec, rulings=[ruling("person", "WEB-1", "max")]))
    assert {r["person"] for r in out.rows} == {"max"} and not any(
        r["split_rule"] for r in out.rows
    )  # the ruling made max the theme owner
    out = assignment.assign(
        mk(
            spec,
            rulings=[
                ruling("person", "WEB-1", "max"),
                ruling("theme-owner", "A", "lou"),
            ],
        )
    )
    assert {r["key"]: r["split_rule"] for r in out.rows if r["split_rule"]} == {
        "WEB-1": "person-ruling"
    }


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


def test_rule_7_never_pads_and_never_splits_a_unit_to_reach_the_ceiling():
    light = {**LIGHT, "max_stories": 2}
    spec = {
        "WEB-1": {"theme": "B", "size": "S"},
        "WEB-2": {"theme": "B", "size": "S"},
        "WEB-3": {"theme": "B", "size": "S"},
    }
    out = assignment.assign(mk(spec, people=LIGHT_PEOPLE, light=light))
    assert not [r for r in out.rows if r["rule"] == "light-rule"]


def test_rule_7_ceiling_is_the_lower_of_percent_and_max_stories_and_zero_gives_nothing():
    wide = {**LIGHT, "max_share_percent": 100, "max_stories": 10}
    assert {
        r["key"]
        for r in assignment.assign(
            mk(light_spec(), people=LIGHT_PEOPLE, light=wide)
        ).rows
        if r["rule"] == "light-rule"
    } == {
        "WEB-1",
        "WEB-2",
        "WEB-3",
        "WEB-4",
        "WEB-5",
    }  # the large story is outside the profile
    tiny = {
        **LIGHT,
        "max_share_percent": 10,
        "max_stories": 10,
    }  # 10% of 6, rounded down, is 0
    assert not [
        r
        for r in assignment.assign(
            mk(light_spec(), people=LIGHT_PEOPLE, light=tiny)
        ).rows
        if r["rule"] == "light-rule"
    ]


def test_rule_7_only_moves_stories_rule_6_placed():
    inp = mk(
        light_spec(),
        people=LIGHT_PEOPLE,
        assignees={"WEB-1": ["lou-sample"], "WEB-2": ["lou-sample"]},
    )
    out = {r["key"]: (r["person"], r["rule"]) for r in assignment.assign(inp).rows}
    assert out["WEB-1"] == ("lou", "github-assignee") and out["WEB-2"] == (
        "lou",
        "github-assignee",
    )


@pytest.mark.parametrize(
    "changes",
    [
        {"architecture-change": "moderate"},
        {"gate": "permission: ask the owner"},
        {"hard-depends-on": "WEB-9"},
        {"needs": "security"},
        {"area": "billing"},
    ],
)
def test_the_light_profile_keeps_excluded_stories_from_a_light_person(changes):
    light = {
        **LIGHT,
        "max_stories": 10,
        "max_share_percent": 100,
        "exclude": [*LIGHT["exclude"], "permission", "owned-by-other", "security"],
    }
    people = [
        person("lou", caps=("billing", "security")),
        person("max"),
        person("sam", load="light"),
    ]
    inp = mk(
        {"WEB-1": {"theme": "A", "size": "S", **changes}},
        people=people,
        light=light,
        state_of={"WEB-9": "open"},
    )
    assert not assignment.is_candidate(inp, people[2], "WEB-1")


def test_a_gate_of_any_kind_is_never_given_to_a_light_person_whatever_exclude_holds():
    light = {**LIGHT, "exclude": []}
    for gate in ("hold: x", "spend: y", "removal: z", "permission: w"):
        inp = mk(
            {"WEB-1": {"size": "S", "gate": gate}}, people=LIGHT_PEOPLE, light=light
        )
        assert not assignment.is_candidate(inp, LIGHT_PEOPLE[2], "WEB-1")
    assert assignment.is_candidate(
        mk({"WEB-1": {"size": "S"}}, people=LIGHT_PEOPLE, light=light),
        LIGHT_PEOPLE[2],
        "WEB-1",
    )


def test_shared_scope_excludes_a_story_from_a_light_person():
    light = {**LIGHT, "exclude": ["shared-scope"]}
    inp = mk(
        {"WEB-1": {"size": "S"}, "WEB-2": {"size": "S"}},
        people=LIGHT_PEOPLE,
        light=light,
        same_owner=[("WEB-1", "WEB-2")],
    )
    assert not assignment.is_candidate(inp, LIGHT_PEOPLE[2], "WEB-1")


def test_every_light_exclude_tag_of_the_vocabulary_is_handled():
    inp = mk({"WEB-1": {"size": "S"}}, people=LIGHT_PEOPLE)
    for tag in assignment.LIGHT_TAGS:
        assert assignment.excluded_by(inp, LIGHT_PEOPLE[2], "WEB-1", tag) is False


def test_a_light_person_is_proposed_for_a_theme_only_when_every_story_fits():
    wide = {**LIGHT, "max_share_percent": 100}
    people = [person("sam", load="light"), person("lou")]
    ok = mk({"WEB-1": {"theme": "A", "size": "S"}}, people=people, light=wide)
    assert assignment.assign(ok).themes[0]["owner"] == "sam"
    mixed = mk(
        {"WEB-1": {"theme": "A", "size": "S"}, "WEB-2": {"theme": "A", "size": "L"}},
        people=people,
        light=wide,
    )
    assert assignment.assign(mixed).themes[0]["owner"] == "lou"


def test_rule_6_never_gives_a_light_person_more_than_the_ceiling():
    people = [person("sam", load="light"), person("lou")]
    big = {
        f"WEB-{i}": {"theme": "A", "size": "S"} for i in range(1, 5)
    }  # 4 stories; ceiling min(50% of 4, 2) = 2
    out = assignment.assign(mk(big, people=people))
    assert {r["person"] for r in out.rows} == {"lou"} and out.themes[0][
        "owner"
    ] == "lou"
    small = {
        "WEB-1": {"theme": "A", "size": "S"},
        "WEB-2": {"theme": "A", "size": "S"},
        "WEB-3": {"theme": "B", "size": "L"},
        "WEB-4": {"theme": "B", "size": "L"},
    }
    out = assignment.assign(
        mk(small, people=people)
    )  # theme A has 2 stories = the ceiling, so sam may own it
    assert {t["theme"]: t["owner"] for t in out.themes}["A"] == "sam"
    assert sum(1 for r in out.rows if r["person"] == "sam") <= assignment.light_ceiling(
        mk(small, people=people)
    )


def test_a_zero_ceiling_gives_the_light_person_nothing_through_rules_6_and_7():
    people = [person("sam", load="light"), person("lou")]
    tiny = {**LIGHT, "max_share_percent": 10}
    out = assignment.assign(
        mk({"WEB-1": {"theme": "A", "size": "S"}}, people=people, light=tiny)
    )
    assert [r["person"] for r in out.rows] == ["lou"]


def test_the_overflow_pick_skips_a_light_person_at_the_ceiling_but_never_leaves_a_story_ownerless():
    people = [
        person("sam", load="light"),
        person("lou", caps=("billing", "ops")),
        person("max", access="read"),
    ]
    wide = {**LIGHT, "max_share_percent": 100, "max_stories": 1}
    spec = {"WEB-1": {"theme": "A", "size": "S"}, "WEB-2": {"theme": "A", "size": "S"}}
    out = assignment.assign(
        mk(spec, people=people, light=wide, rulings=[ruling("theme-owner", "A", "max")])
    )  # max has no write access
    assert sorted(r["person"] for r in out.rows) == ["lou", "sam"] and all(
        r["split_rule"] == "no-access" for r in out.rows
    )
    only_light = [person("sam", load="light")]
    out = assignment.assign(mk(spec, people=only_light, light=wide))
    assert not out.no_owner and {r["person"] for r in out.rows} == {"sam"}


# ---------------------------------------------------------------- the leaving person
def test_a_leaving_person_receives_no_story_and_their_assignment_is_ignored():
    inp = mk(
        {"WEB-1": {"theme": "A"}, "WEB-2": {"theme": "A"}},
        assignees={"WEB-1": ["gone-sample"], "WEB-2": ["gone-sample"]},
    )
    out = assignment.assign(inp)
    assert "gone" not in {r["person"] for r in out.rows} and all(
        r["rule"] != "github-assignee" for r in out.rows
    )


def test_a_story_that_still_has_a_leaving_login_gets_the_start_check_and_the_ruling_note():
    inp = mk(
        {"WEB-1": {}, "WEB-2": {}}, assignees={"WEB-1": ["gone-sample", "stranger"]}
    )
    r1, r2 = row(inp, "WEB-1"), row(inp, "WEB-2")
    assert (
        r1["start_check"] == "yes"
        and "gone-sample" in r1["detail"]
        and "ruling assignee-remove would clear it" in r1["detail"]
    )
    assert r2["start_check"] == "no" and r2["detail"] == ""


def test_a_left_person_login_is_flagged_the_same_way():
    people = [person("lou"), person("old", status="left")]
    assert (
        row(
            mk({"WEB-1": {}}, people=people, assignees={"WEB-1": ["old-sample"]}),
            "WEB-1",
        )["start_check"]
        == "yes"
    )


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
    code = iterplan.main(["assign", "--run", str(run.path), "--session", "s1"])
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
    monkeypatch.setattr(state, "ends_5", lambda run: True)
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
    assert state.ends_6(box)


def test_assign_with_a_story_without_candidate_is_exit_1_with_the_code_and_writes_nothing(
    box, capsys, monkeypatch
):
    monkeypatch.setattr(state, "ends_5", lambda run: True)
    inp = mk({"WEB-1": {"needs": "security"}})
    monkeypatch.setattr(assignment, "load_inputs", lambda run, cfg, facts: inp)
    code, line = drive(box, capsys)
    assert code == 1 and "E-ITER-NO-OWNER" in line and "first=WEB-1" in line
    assert (
        not box.p("plan", "assignment.tsv").exists()
        and not box.p("plan", "themes.tsv").exists()
    )
