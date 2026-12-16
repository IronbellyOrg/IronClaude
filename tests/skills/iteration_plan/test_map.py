"""The work map, wave 7 (REQ 5.5, design 7.2): lanes, start lines, tasks and merges, write intents, `PLAN.md` and the overviews."""

import copy
import json
import re

import iterplan  # noqa: E402
import pytest
from lib import keys as keymod  # noqa: E402
from lib import (  # noqa: E402
    links,
    mapcheck,
    planrecord,
    render,
    state,
    tables,
    workmap,
)

from .snapworld import World, install_home, issue, item, make_run  # noqa: E402
from .test_select import build, card_text, ruling  # noqa: E402

CARDX = {
    "kind": "bug-fix",
    "priority-change": "same",
    "priority-evidence": "none",
    "area": "none",
}


def person(pid, access="write", role="member"):
    return {
        "id": pid,
        "name": f"{pid.title()} Sample",
        "login": f"{pid}-sample",
        "role": role,
        "status": "active",
        "access": {"WEB": access},
        "capabilities": ["billing"],
        "load": "normal",
        "share": 1,
    }


def mkmap(
    spec,
    edges=(),
    merge_scope=(),
    rulings=(),
    min_stories=0,
    assignees=None,
    theme_feature=None,
    people=None,
    out=(),
    overlaps=(),
):
    """spec: key -> {"owner", "theme", ...card changes}. edges: (from, to, kind): `from` needs `to`."""
    cfg = {
        "people": people or [person("lou"), person("max")],
        "areas": [],
        "light_profile": None,
        "tasks": {"min_stories": min_stories},
        "time_zone": "Europe/Lisbon",
        "repositories": [
            {
                "key": "WEB",
                "repo": "sample-org/web",
                "in_scope": True,
                "handoff_home": True,
            }
        ],
        "features": [
            {"id": "billing", "name": "Billing", "meaning": "money", "themes": []},
            {"id": "web", "name": "Web pages", "meaning": "pages", "themes": []},
        ],
    }
    cards = {
        k: {**CARDX, **{c: v for c, v in s.items() if c != "owner"}}
        for k, s in spec.items()
    }
    sel = build(cards, cfg=cfg, rulings=list(rulings))
    assignment = {
        k: {
            "key": k,
            "person": s["owner"],
            "rule": "theme-owner",
            "theme": s.get("theme", "Billing"),
            "split_rule": "",
            "start_check": "no",
            "detail": "",
        }
        for k, s in spec.items()
    }
    by_theme: dict = {}
    for k, s in spec.items():
        by_theme.setdefault(s.get("theme", "Billing"), []).append(k)
    tf = theme_feature or {}
    theme_rows = [
        {
            "theme": t,
            "feature": tf.get(t, ("billing", "listed"))[0],
            "feature_reason": tf.get(t, ("billing", "listed"))[1],
            "owner": spec[ks[0]]["owner"],
            "basis": "most-held",
            "stories": ",".join(ks),
        }
        for t, ks in sorted(by_theme.items())
    ]
    keys = {
        k: {"key": k, "title": f"Title of {k}", "number": str(keymod.parse_key(k)[1])}
        for k in list(spec) + list(out)
    }
    selection_rows = [
        {"key": k, "in_out": "in", "reason": "ready", "detail": ""} for k in spec
    ] + [{"key": k, "in_out": "out", "reason": "stale", "detail": "old"} for k in out]
    facts = {
        "writer": {"person": "lou"},
        "iteration": {"title": "Iteration 3"},
        "repositories": {"WEB": {"roles": {}}},
        "people_access": {},
        "project_write": "unknown",
    }
    elist = [
        {
            "from": a,
            "to": b,
            "kind": kind,
            "scope": "the form" if kind == "partial" else "",
            "condition": "",
            "evidence": "card",
            "resolver": "",
        }
        for a, b, kind in edges
    ]
    return workmap.Inputs(
        cfg=cfg,
        facts=facts,
        sel=sel,
        selection_rows=selection_rows,
        assignment=assignment,
        theme_rows=theme_rows,
        keys=keys,
        assignees=assignees or {},
        edges=elist,
        merge_scope=list(merge_scope),
        overlaps=list(overlaps),
    )


def story(owner, theme="Billing", **card):
    return {"owner": owner, "theme": theme, **card}


# ---------------------------------------------------------------- lanes
def test_lanes_are_topological_per_owner_and_never_hold_two_owners():
    spec = {
        "WEB-1": story("lou"),
        "WEB-2": story("lou"),
        "WEB-3": story("lou"),
        "WEB-4": story("max"),
    }
    data = workmap.build(
        mkmap(spec, edges=[("WEB-1", "WEB-2", "hard"), ("WEB-4", "WEB-1", "hard")])
    )
    assert [lane["stories"] for lane in data["lanes"]["lou"]] == [
        ["WEB-2", "WEB-1"],
        ["WEB-3"],
    ]
    assert data["lanes"]["max"][0]["stories"] == ["WEB-4"]
    st = data["stories"]
    assert (
        st["WEB-2"]["start"]["now"]
        and st["WEB-1"]["start"]["after"] == ["WEB-2"]
        and not st["WEB-1"]["start"]["now"]
    )
    assert {
        st[k]["owner"] for lane in data["lanes"]["lou"] for k in lane["stories"]
    } == {"lou"}


def test_a_prerequisite_is_never_placed_after_its_dependent():
    spec = {
        f"WEB-{i}": story("lou", **{"priority-proposal": "Low" if i % 2 else "Urgent"})
        for i in range(1, 7)
    }
    edges = [
        ("WEB-1", "WEB-2", "hard"),
        ("WEB-2", "WEB-3", "partial"),
        ("WEB-3", "WEB-4", "planned-order"),
        ("WEB-6", "WEB-5", "hard"),
    ]
    data = workmap.build(mkmap(spec, edges=edges))
    pos = {k: (s["lane"], s["position"]) for k, s in data["stories"].items()}
    for a, b, _k in edges:
        assert pos[b][0] == pos[a][0] and pos[b][1] < pos[a][1]


def test_a_cross_owner_edge_is_a_between_people_start_check_not_a_shared_lane():
    spec = {"WEB-1": story("lou"), "WEB-2": story("max")}
    data = workmap.build(mkmap(spec, edges=[("WEB-2", "WEB-1", "hard")]))
    s = data["stories"]["WEB-2"]["start"]
    assert (
        s["between_people"]
        == [{"story": "WEB-1", "owner": "lou", "kind": "hard", "scope": ""}]
        and not s["now"]
    )
    assert data["stories"]["WEB-1"]["lane"] != data["stories"]["WEB-2"]["lane"]


def test_a_partial_edge_keeps_the_story_in_the_lane_after_the_story_before_it_and_notes_only_the_part_that_waits():
    data = workmap.build(
        mkmap(
            {"WEB-1": story("lou"), "WEB-2": story("lou")},
            edges=[("WEB-2", "WEB-1", "partial")],
        )
    )
    s2 = data["stories"]["WEB-2"]
    assert s2["lane"] == data["stories"]["WEB-1"]["lane"] and s2["position"] == 2
    assert s2["start"]["after"] == ["WEB-1"] and s2["start"]["notes"] == [
        "Only the form waits for WEB-1"
    ]  # the lane runs in sequence


def test_merge_scope_partners_share_a_lane_ordered_by_the_sort_key_and_a_cycle_is_skipped():
    spec = {
        "WEB-1": story("lou", **{"priority-proposal": "Low"}),
        "WEB-2": story("lou", **{"priority-proposal": "Urgent"}),
    }
    data = workmap.build(mkmap(spec, merge_scope=[("WEB-1", "WEB-2")]))
    assert data["lanes"]["lou"][0]["stories"] == ["WEB-2", "WEB-1"]
    cyc = workmap.build(
        mkmap(
            spec, edges=[("WEB-2", "WEB-1", "hard")], merge_scope=[("WEB-1", "WEB-2")]
        )
    )
    assert (
        cyc["lanes"]["lou"][0]["stories"] == ["WEB-1", "WEB-2"] and not cyc["problems"]
    )  # the hard edge wins


def test_a_prerequisite_comes_before_its_dependent_in_every_list_whatever_their_priority():
    spec = {
        "WEB-1": story("lou", **{"priority-proposal": "Urgent"}),
        "WEB-2": story("lou", **{"priority-proposal": "Low"}),
        "WEB-3": story("lou", **{"priority-proposal": "High"}),
    }
    inp = mkmap(
        spec, edges=[("WEB-1", "WEB-2", "hard")]
    )  # the Urgent story needs the Low one
    data = workmap.build(inp)
    assert data["tasks"][0]["themes"][0]["stories"] == [
        "WEB-2",
        "WEB-1",
        "WEB-3",
    ]  # the lane follows its best story (Urgent), the prerequisite first
    assert data["stories"]["WEB-2"]["rank"] < data["stories"]["WEB-1"]["rank"]
    tpl = open(
        workmap.SKILL_BASE / "templates" / "build" / "overview.md", encoding="utf-8"
    ).read()
    text = planrecord.overview_text(inp, data, "lou", tpl, "run-1")
    assert text.index("#2 (") < text.index("#1 (")
    plan = planrecord.finish(inp, planrecord.sections(inp, data)["SECTION_2"])
    assert plan.index("#2 (") < plan.index("#1 (")


def test_a_cross_owner_merge_scope_pair_makes_only_the_later_story_wait():
    data = workmap.build(
        mkmap(
            {"WEB-1": story("lou"), "WEB-2": story("max")},
            merge_scope=[("WEB-1", "WEB-2")],
        )
    )
    one, two = data["stories"]["WEB-1"]["start"], data["stories"]["WEB-2"]["start"]
    assert (
        one["now"]
        and one["between_people"] == []
        and not two["now"]
        and two["between_people"][0]["kind"] == "merge-scope"
    )


def test_a_cross_owner_merge_scope_pair_never_turns_round_a_prerequisite_order():
    # WEB-1 sorts first (Urgent) but needs WEB-2 of the other owner: only WEB-1 waits, WEB-2 can start now
    spec = {
        "WEB-1": story("lou", **{"priority-proposal": "Urgent"}),
        "WEB-2": story("max"),
    }
    inp = mkmap(
        spec, edges=[("WEB-1", "WEB-2", "hard")], merge_scope=[("WEB-1", "WEB-2")]
    )
    assert (
        workmap.merge_waits(
            inp, {"WEB-1": "lou", "WEB-2": "max"}, {"WEB-1": 0, "WEB-2": 1}
        )
        == []
    )
    data = workmap.build(inp)
    one, two = data["stories"]["WEB-1"]["start"], data["stories"]["WEB-2"]["start"]
    assert data["problems"] == [] and two["now"] and not one["now"]
    assert [b["kind"] for b in one["between_people"]] == ["hard"]
    # the pair still orders two stories that no edge orders, and a transitive prerequisite counts too
    three = {**spec, "WEB-3": story("lou")}
    inp = mkmap(
        three,
        edges=[("WEB-1", "WEB-3", "hard"), ("WEB-3", "WEB-2", "hard")],
        merge_scope=[("WEB-1", "WEB-2")],
    )
    sorts = {"WEB-1": 0, "WEB-2": 1, "WEB-3": 2}
    owners = {"WEB-1": "lou", "WEB-2": "max", "WEB-3": "lou"}
    assert workmap.merge_waits(inp, owners, sorts) == []
    inp = mkmap(spec, merge_scope=[("WEB-1", "WEB-2")])
    assert workmap.merge_waits(
        inp, {"WEB-1": "lou", "WEB-2": "max"}, {"WEB-1": 0, "WEB-2": 1}
    ) == [("WEB-2", "WEB-1")]


def test_a_same_owner_merge_scope_pair_is_not_ordered_against_a_path_through_another_owner():
    # Lou's WEB-1 needs Max's WEB-2, which needs Lou's WEB-3: WEB-3 must come first whatever the sort key says
    spec = {
        "WEB-1": story("lou", **{"priority-proposal": "Urgent"}),
        "WEB-2": story("max"),
        "WEB-3": story("lou"),
    }
    inp = mkmap(
        spec,
        edges=[("WEB-1", "WEB-2", "hard"), ("WEB-2", "WEB-3", "hard")],
        merge_scope=[("WEB-1", "WEB-3")],
    )
    data = workmap.build(inp)
    assert data["problems"] == []
    assert data["stories"]["WEB-3"]["start"]["now"]
    # no pair order is made for them: the stories stay in lanes of their own
    assert [lane["stories"] for lane in data["lanes"]["lou"]] == [["WEB-1"], ["WEB-3"]]


def test_a_same_owner_merge_scope_partner_is_a_wait_even_when_the_story_has_another_prerequisite():
    spec = {"WEB-1": story("lou"), "WEB-2": story("lou"), "WEB-3": story("lou")}
    inp = mkmap(
        spec,
        edges=[("WEB-2", "WEB-1", "hard"), ("WEB-3", "WEB-1", "hard")],
        merge_scope=[("WEB-2", "WEB-3")],
    )
    data = workmap.build(inp)
    assert data["problems"] == []
    two, three = data["stories"]["WEB-2"]["start"], data["stories"]["WEB-3"]["start"]
    assert two["after"] == ["WEB-1"] and three["after"] == ["WEB-1", "WEB-2"]


def test_the_order_of_a_lane_counts_in_the_cross_owner_cycle_check():
    # WEB-4 needs WEB-1 and WEB-3, so they share a lane: WEB-1 (urgent) first, then WEB-3, which waits for the story before it.
    # WEB-1 needs Max's WEB-2 and WEB-2 needs WEB-3: nobody can start
    spec = {
        "WEB-1": story("lou", **{"priority-proposal": "Urgent"}),
        "WEB-2": story("max"),
        "WEB-3": story("lou"),
        "WEB-4": story("lou"),
    }
    inp = mkmap(
        spec,
        edges=[
            ("WEB-1", "WEB-2", "hard"),
            ("WEB-2", "WEB-3", "hard"),
            ("WEB-4", "WEB-1", "hard"),
            ("WEB-4", "WEB-3", "hard"),
        ],
    )
    got = workmap.build(inp)["problems"]
    assert len(got) == 1 and "lou, max: a cycle among WEB-1, WEB-2, WEB-3" in got[0]


def test_a_cycle_among_hard_edges_is_reported_as_a_problem():
    data = workmap.build(
        mkmap(
            {"WEB-1": story("lou"), "WEB-2": story("lou")},
            edges=[("WEB-1", "WEB-2", "hard"), ("WEB-2", "WEB-1", "hard")],
        )
    )
    assert data["problems"] and "cycle" in data["problems"][0]


def test_a_cycle_through_two_owners_is_reported_whatever_made_the_edges():
    def problems(spec, edges):
        return workmap.build(mkmap(spec, edges=edges))["problems"]

    two = {"WEB-1": story("lou"), "WEB-2": story("max")}
    got = problems(two, [("WEB-1", "WEB-2", "hard"), ("WEB-2", "WEB-1", "hard")])
    assert got == ["lou, max: a cycle among WEB-1, WEB-2"], got
    three = {"WEB-1": story("lou"), "WEB-2": story("max"), "WEB-3": story("lou")}
    got = problems(
        three,
        [
            ("WEB-1", "WEB-2", "hard"),
            ("WEB-2", "WEB-3", "partial"),
            ("WEB-3", "WEB-1", "planned-order"),
        ],
    )
    assert len(got) == 1 and "lou, max: a cycle among WEB-1, WEB-2, WEB-3" in got[0]
    # a one-way edge between owners, and a cycle made of edges that hold no start, plan fine
    assert problems(two, [("WEB-2", "WEB-1", "hard")]) == []
    assert (
        problems(
            two, [("WEB-1", "WEB-2", "completion"), ("WEB-2", "WEB-1", "completion")]
        )
        == []
    )
    # a cycle inside one lane is reported once, by the lane
    same = {"WEB-1": story("lou"), "WEB-2": story("lou")}
    got = problems(same, [("WEB-1", "WEB-2", "hard"), ("WEB-2", "WEB-1", "hard")])
    assert len(got) == 1 and got[0].startswith("lou: a cycle among")


def test_a_closed_prerequisite_does_not_hold_the_start_and_an_open_outside_one_does():
    inp = mkmap({"WEB-1": story("lou")}, edges=[("WEB-1", "WEB-8", "hard")])
    inp.sel.state_of["WEB-8"] = "closed"
    assert workmap.build(inp)["stories"]["WEB-1"]["start"]["now"]
    inp = mkmap({"WEB-1": story("lou")}, edges=[("WEB-1", "WEB-8", "hard")])
    s = workmap.build(inp)["stories"]["WEB-1"]["start"]
    assert s["external"] == ["WEB-8"] and not s["now"]


def test_the_sort_key_orders_priority_then_kind_then_unblocked_then_size_then_key():
    spec = {
        "WEB-1": story("lou", **{"priority-proposal": "Low"}),
        "WEB-2": story("lou", **{"priority-proposal": "Urgent", "size": "M"}),
        "WEB-3": story("lou", **{"priority-proposal": "Urgent", "size": "S"}),
        "WEB-4": story("lou", **{"priority-proposal": "High", "kind": "enhancement"}),
        "WEB-5": story(
            "lou", **{"priority-proposal": "Urgent", "size": "S", "kind": "gap-closer"}
        ),
    }
    data = workmap.build(mkmap(spec))
    assert data["tasks"][0]["themes"][0]["stories"] == [
        "WEB-5",
        "WEB-3",
        "WEB-2",
        "WEB-4",
        "WEB-1",
    ]
    spec = {"WEB-1": story("lou"), "WEB-2": story("lou"), "WEB-3": story("lou")}
    data = workmap.build(
        mkmap(spec, edges=[("WEB-1", "WEB-3", "hard"), ("WEB-2", "WEB-3", "hard")])
    )  # WEB-3 unblocks two stories
    assert data["tasks"][0]["themes"][0]["stories"][0] == "WEB-3"


# ---------------------------------------------------------------- features and tasks
def test_two_pairs_that_join_to_one_task_id_never_overwrite_each_other():
    """Feature `a-b` with person `c` and feature `a` with person `b-c` both give `a-b-c`. The config loader refuses that pair
    of pairs; if one ever reached the map, the first keeps its task, the second is not stored, and the build reports both."""
    spec = {"WEB-1": story("c", "T1"), "WEB-2": story("b-c", "T2")}
    tf = {"T1": ("a-b", "listed"), "T2": ("a", "listed")}
    data = workmap.build(
        mkmap(
            spec, theme_feature=tf, people=[person("c"), person("b-c"), person("lou")]
        )
    )
    assert [(t["id"], t["feature"], t["person"]) for t in data["tasks"]] == [
        ("a-b-c", "a-b", "c")
    ]
    (problem,) = [p for p in data["problems"] if "a-b-c" in p]
    assert "(a-b, c)" in problem and "(a, b-c)" in problem
    assert (
        "problems" in data and data["problems"]
    )  # `build map` fails on a non-empty list


def test_one_task_per_person_and_feature_with_a_story_and_its_id_is_feature_dash_person():
    spec = {
        "WEB-1": story("lou", "A"),
        "WEB-2": story("lou", "A"),
        "WEB-3": story("lou", "B"),
        "WEB-4": story("max", "C"),
    }
    tf = {
        "A": ("billing", "listed"),
        "B": ("web", "meaning"),
        "C": ("billing", "listed"),
    }
    data = workmap.build(mkmap(spec, theme_feature=tf))
    assert [(t["id"], t["stories"]) for t in data["tasks"]] == [
        ("billing-lou", 2),
        ("web-lou", 1),
        ("billing-max", 1),
    ]
    assert {s["task"] for s in data["stories"].values()} == {
        "billing-lou",
        "web-lou",
        "billing-max",
    }
    assert [(f["id"], f["tasks"]) for f in data["features"]] == [
        ("billing", ["billing-lou", "billing-max"]),
        ("web", ["web-lou"]),
    ]


def test_a_theme_stays_in_one_feature_and_a_feature_ruling_moves_it_with_the_approver_reason():
    spec = {"WEB-1": story("lou", "A")}
    data = workmap.build(
        mkmap(
            spec,
            theme_feature={"A": ("billing", "listed")},
            rulings=[ruling("feature", "A", "web")],
        )
    )
    assert (
        data["themes"][0]["feature"] == "web"
        and data["themes"][0]["reason"] == "approver-choice"
        and data["stories"]["WEB-1"]["feature"] == "web"
    )


def tiny_spec():
    spec = {
        "WEB-1": story("lou", "A"),
        "WEB-2": story("lou", "A"),
        "WEB-3": story("lou", "A"),
        "WEB-4": story("lou", "B"),
        "WEB-5": story("lou", "C"),
        "WEB-6": story("max", "D"),
    }
    tf = {
        "A": ("billing", "listed"),
        "B": ("web", "listed"),
        "C": ("other", "none"),
        "D": ("web", "listed"),
    }
    return spec, tf


def test_a_merge_is_proposed_only_above_min_stories_and_only_into_the_persons_largest_task():
    spec, tf = tiny_spec()
    assert (
        workmap.build(mkmap(spec, theme_feature=tf))["task_merge_proposals"] == {}
    )  # min_stories 0: nothing happens
    data = workmap.build(mkmap(spec, theme_feature=tf, min_stories=2))
    assert data["task_merge_proposals"] == {
        "other-lou": "billing-lou",
        "web-lou": "billing-lou",
    }  # never into another person, never the largest itself
    assert len(data["tasks"]) == 4 and not data["task_merges"]


def test_a_tie_for_the_largest_task_goes_to_the_feature_listed_first_with_other_last():
    spec = {
        "WEB-1": story("lou", "A"),
        "WEB-2": story("lou", "B"),
        "WEB-3": story("lou", "C"),
    }
    tf = {"A": ("web", "listed"), "B": ("billing", "listed"), "C": ("other", "none")}
    assert workmap.build(mkmap(spec, theme_feature=tf, min_stories=2))[
        "task_merge_proposals"
    ] == {"other-lou": "billing-lou", "web-lou": "billing-lou"}


def test_a_merge_happens_only_on_the_ruling_and_the_counts_still_add_up():
    spec, tf = tiny_spec()
    plain = workmap.build(mkmap(spec, theme_feature=tf, min_stories=2))
    wrong = workmap.build(
        mkmap(
            spec,
            theme_feature=tf,
            min_stories=2,
            rulings=[ruling("task-merge", "web-lou", "other-lou", "small-task")],
        )
    )
    assert wrong["task_merges"] == [] and len(wrong["tasks"]) == len(
        plain["tasks"]
    )  # not the proposed host: no merge
    data = workmap.build(
        mkmap(
            spec,
            theme_feature=tf,
            min_stories=2,
            rulings=[ruling("task-merge", "web-lou", "billing-lou", "small-task")],
        )
    )
    host = next(t for t in data["tasks"] if t["id"] == "billing-lou")
    assert (
        host["merged_from"] == ["web-lou"]
        and host["stories"] == 4
        and "web-lou" not in {t["id"] for t in data["tasks"]}
    )
    assert (
        data["stories"]["WEB-4"]["task"] == "billing-lou"
        and data["stories"]["WEB-4"]["feature"] == "web"
    )  # the story keeps its own feature
    assert (
        sum(len(f["stories"]) for f in data["features"])
        == len(data["stories"])
        == sum(t["stories"] for t in data["tasks"])
        == 6
    )
    assert data["task_merges"] == [{"task": "web-lou", "host": "billing-lou"}]
    assert [th["theme"] for th in host["themes"]] == [
        "A",
        "B",
    ]  # the merged story keeps its theme heading


# ---------------------------------------------------------------- write intents
def test_write_intents_add_the_owner_remove_only_on_a_ruling_and_flag_every_other_assignee():
    spec = {"WEB-1": story("lou"), "WEB-2": story("lou"), "WEB-3": story("lou")}
    assignees = {
        "WEB-1": ["max-sample"],
        "WEB-2": ["max-sample", "stranger"],
        "WEB-3": ["lou-sample"],
    }
    rl = [ruling("assignee-remove", "WEB-2", "max-sample")]
    data = workmap.build(mkmap(spec, assignees=assignees, rulings=rl))
    assert [
        (w["story"], w["kind"], w["value"], w["reason"]) for w in data["writes"]
    ] == [
        ("WEB-1", "assignee-add", "lou-sample", "owner"),
        ("WEB-2", "assignee-add", "lou-sample", "owner"),
        ("WEB-2", "assignee-remove", "max-sample", "reassign"),
    ]
    assert (
        data["stories"]["WEB-1"]["start"]["assignee_checks"] == ["max-sample"]
        and not data["stories"]["WEB-1"]["start"]["now"]
    )
    assert data["stories"]["WEB-2"]["start"]["assignee_checks"] == ["stranger"]
    assert data["stories"]["WEB-3"]["start"]["now"]


def test_a_write_the_writer_cannot_make_is_restricted_and_names_who_can():
    people = [person("lou", access="read"), person("max")]
    data = workmap.build(mkmap({"WEB-1": story("max")}, people=people))
    assert (
        data["writes"][0]["restricted"] == "yes" and data["writes"][0]["who"] == "max"
    )
    assert (
        workmap.build(mkmap({"WEB-1": story("max")}))["writes"][0]["restricted"] == "no"
    )


# ---------------------------------------------------------------- the text
def test_plan_md_has_the_twelve_sections_and_never_a_bare_issue_number():
    spec = {
        "WEB-1": story(
            "lou",
            "A",
            **{
                "priority-change": "raise",
                "priority-evidence": "see issue #9 and PR 4",
            },
        ),
        "WEB-2": story("max", "B"),
    }
    inp = mkmap(
        spec,
        edges=[("WEB-2", "WEB-1", "hard")],
        out=["WEB-7"],
        theme_feature={"A": ("billing", "meaning"), "B": ("other", "none")},
        overlaps=[
            {
                "key_a": "WEB-1",
                "key_b": "WEB-2",
                "kind": "merge-scope",
                "evidence": "same file",
            }
        ],
    )
    inp.keys["WEB-1"]["title"] = "Fix #12 total — now"
    data = workmap.build(inp)
    text = planrecord.plan_text(
        inp,
        data,
        open(
            workmap.SKILL_BASE / "templates" / "build" / "plan-record.md",
            encoding="utf-8",
        ).read(),
        "run-1",
    )
    assert [m for m in re.findall(r"(?m)^## (\d+)\.", text)] == [
        str(i) for i in range(1, 13)
    ]
    assert (
        render.problems(text) == []
        and "sample-org/web #1 (Fix number 12 total - now)" in text
    )
    assert (
        "add the theme <<A>> to `features[].themes`" in text
        and "| sample-org/web #7 (Title of WEB-7) | stale | old |" in text
    )
    assert "Tasks:" in text and "billing-lou" in text and "other" in text
    assert "Lou Sample" in text and "after sample-org/web #1" in text


def test_free_text_never_shows_a_display_key_alone():
    spec = {"WEB-1": story("lou", "A"), "WEB-2": story("lou", "A")}
    rl = [ruling("dependency", "WEB-1", "WEB-2", "needs it, see UTF-8 and WEB-2")]
    inp = mkmap(spec, out=["WEB-7"], rulings=rl)
    inp.selection_rows[-1].update(reason="behind-left-out", detail="WEB-2")
    inp.questions = [
        {
            "key": "WEB-1",
            "question": "Does WEB-2 matter?",
            "kind": "scope",
            "answer": "yes, after WEB-2",
        }
    ]
    data = workmap.build(inp)
    text = planrecord.plan_text(
        inp,
        data,
        open(
            workmap.SKILL_BASE / "templates" / "build" / "plan-record.md",
            encoding="utf-8",
        ).read(),
        "run-1",
    )
    bare = re.sub(r"sample-org/web #\d+ \([^)]*\)", "", text)
    assert not re.search(r"\bWEB-\d", bare) and "UTF-8" in text
    assert (
        "| sample-org/web #7 (Title of WEB-7) | behind-left-out | sample-org/web #2 (Title of WEB-2) |"
        in text
    )


def test_a_word_that_only_looks_like_a_key_is_left_alone():
    inp = mkmap({"WEB-1": story("lou")})
    assert (
        planrecord.finish(inp, "REQ-5 and UTF-8 and WEB-1x and xWEB-1")
        == "REQ-5 and UTF-8 and WEB-1x and xWEB-1"
    )
    assert (
        planrecord.finish(inp, "see WEB-1, a #9 and a PR 4.")
        == "see sample-org/web #1 (Title of WEB-1), a number 9 and a pull request 4."
    )
    assert planrecord.finish(inp, "a " + render.EM_DASH + " b") == "a - b"
    assert (
        planrecord.finish(inp, planrecord.mark("WEB-1"))
        == "sample-org/web #1 (Title of WEB-1)"
    )


def test_a_key_planted_in_every_free_text_input_never_reaches_the_owner_facing_files():
    plant = "see WEB-2 and #9 \u2014 now"
    spec = {
        "WEB-1": story("lou", "Theme WEB-2", gate="hold: " + plant),
        "WEB-2": story("max", "B", gate="none"),
    }
    inp = mkmap(
        spec,
        edges=[("WEB-1", "WEB-2", "partial"), ("WEB-2", "WEB-1", "hard")],
        out=["WEB-7"],
        merge_scope=[("WEB-1", "WEB-2")],
        theme_feature={"Theme WEB-2": ("billing", "meaning"), "B": ("other", "none")},
        rulings=[
            {
                "id": "R WEB-2",
                "time": "",
                "kind": "note",
                "key": "WEB-1",
                "before": "",
                "value": plant,
                "reason": plant,
                "source": "",
                "by": plant,
                "supersedes": "",
            }
        ],
        overlaps=[
            {
                "key_a": "WEB-1",
                "key_b": "WEB-2",
                "kind": "merge-scope",
                "evidence": plant,
            }
        ],
    )
    inp.cfg["features"][0]["name"] = plant
    inp.cfg["people"][0]["name"] = plant
    inp.assignment["WEB-1"].update(rule=plant, split_rule=plant)
    inp.selection_rows[-1].update(reason=plant, detail=plant)
    inp.questions = [
        {"key": "WEB-1", "question": plant, "kind": "scope", "answer": plant}
    ]
    inp.carry = {"WEB-1": {"remaining": plant, "why": plant}}
    inp.selection_rows[0]["reason"] = "carried-over"
    inp.sel.cards["WEB-1"].update(
        {"priority-change": "raise", "priority-evidence": plant}
    )
    inp.facts["repositories"]["WEB"]["roles"] = {
        "role": {"name": plant, "source": plant}
    }
    inp.facts["project_write"] = plant
    inp.edges[0].update(scope=plant, evidence=plant)
    inp.edges.append(
        {
            "from": "WEB-2",
            "to": "",
            "kind": "after-state",
            "scope": "",
            "condition": plant,
            "evidence": plant,
            "resolver": plant,
        }
    )
    data = workmap.build(inp)
    data["iteration"] = plant
    texts = [
        planrecord.plan_text(
            inp,
            data,
            open(
                workmap.SKILL_BASE / "templates" / "build" / "plan-record.md",
                encoding="utf-8",
            ).read(),
            "run-1",
        )
    ]
    tpl = open(
        workmap.SKILL_BASE / "templates" / "build" / "overview.md", encoding="utf-8"
    ).read()
    texts += [
        planrecord.overview_text(inp, data, who, tpl, "run-1") for who in ("lou", "max")
    ]
    for text in texts:
        bare = re.sub(r"sample-org/web #\d+ \([^)]*\)", "", text)
        assert (
            not re.search(r"\bWEB-\d", bare)
            and render.problems(text) == []
            and "number 9" in text
        )


def test_the_final_check_refuses_a_key_that_skips_the_builders():
    inp = mkmap({"WEB-1": story("lou")})
    raw = planrecord.finish(inp, "fine " + planrecord.mark("WEB-1"))
    assert "#1 (" in raw
    with pytest.raises(render.RenderError):
        render.check_text(raw + " and #9")


def test_each_overview_lists_its_owners_stories_with_counts_and_no_bare_number():
    spec = {
        "WEB-1": story("lou", "A", size="S"),
        "WEB-2": story("lou", "A", size="M"),
        "WEB-3": story("max", "B"),
    }
    inp = mkmap(spec, edges=[("WEB-2", "WEB-1", "hard")])
    data = workmap.build(inp)
    tpl = open(
        workmap.SKILL_BASE / "templates" / "build" / "overview.md", encoding="utf-8"
    ).read()
    text = planrecord.overview_text(inp, data, "lou", tpl, "run-1")
    assert (
        render.problems(text) == []
        and "Stories: 2" in text
        and "By size: S 1, M 1" in text
        and "Lanes: 1, of which 1 start now" in text
    )
    assert (
        "sample-org/web #3" not in text and "sample-org/web #2 (Title of WEB-2)" in text
    )


def test_templates_are_class_b_with_only_braced_fields_and_no_status_line():
    for name in ("plan-record.md", "overview.md"):
        text = (workmap.SKILL_BASE / "templates" / "build" / name).read_text(
            encoding="utf-8"
        )
        assert (
            not text.startswith("Status:")
            and "@@" not in text
            and "RF_PLACEHOLDER" not in text
            and "<!-- fill -->" not in text
        )
        assert "—" not in text and "–" not in text and "/home/" not in text
        assert re.findall(r"\{\{[A-Z0-9_]+\}\}", text)


def test_an_unfilled_field_is_refused():
    with pytest.raises(workmap.MapError):
        planrecord.fill("a {{ONE}} b {{TWO}}", {"ONE": "x"})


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
    code = iterplan.main(["build", "map", "--run", str(run.path), "--session", "s1"])
    lines = [
        ln for ln in capsys.readouterr().out.splitlines() if ln.startswith("ITERPLAN ")
    ]
    assert len(lines) == 1
    return code, lines[0]


def test_build_map_refuses_before_wave_6_ends(box, capsys):
    code, line = drive(box, capsys)
    assert code == 1 and "failed" in line and not box.p("plan", "map.json").exists()


def test_a_rebuild_with_unchanged_inputs_leaves_the_map_byte_equal_and_the_generation_unchanged(
    box, capsys, monkeypatch
):
    monkeypatch.setattr(state, "ends_6", lambda run: True)
    inp = mkmap({"WEB-1": story("lou"), "WEB-2": story("max")})
    monkeypatch.setattr(workmap, "load_inputs", lambda run, cfg, facts: inp)
    code, line = drive(box, capsys)
    assert code == 0 and "generation=1" in line and "stories=2" in line
    first = box.p("plan", "map.json").read_bytes()
    plan_before = box.p("PLAN.md").read_bytes()
    code, line = drive(box, capsys)
    assert (
        code == 0
        and "generation=1" in line
        and box.p("plan", "map.json").read_bytes() == first
        and box.p("PLAN.md").read_bytes() == plan_before
    )
    changed = mkmap({"WEB-1": story("lou"), "WEB-2": story("lou")})
    monkeypatch.setattr(workmap, "load_inputs", lambda run, cfg, facts: changed)
    code, line = drive(box, capsys)
    assert (
        code == 0
        and "generation=2" in line
        and json.loads(box.p("plan", "map.json").read_text())["stories"]["WEB-2"][
            "owner"
        ]
        == "lou"
    )
    assert (
        not box.p("overview", "max.md").exists()
        and box.p("overview", "lou.md").exists()
    )  # a person with no story has no overview


def test_build_map_writes_nothing_when_the_text_breaks_a_rule(box, capsys, monkeypatch):
    monkeypatch.setattr(state, "ends_6", lambda run: True)
    inp = mkmap({"WEB-1": story("lou")})
    monkeypatch.setattr(workmap, "load_inputs", lambda run, cfg, facts: inp)
    monkeypatch.setattr(
        planrecord,
        "plan_text",
        lambda *a: (_ for _ in ()).throw(render.RenderError("a bare issue number")),
    )
    code, line = drive(box, capsys)
    assert (
        code == 1
        and "bare issue number" in line
        and not box.p("plan", "map.json").exists()
        and not box.p("PLAN.md").exists()
    )


def test_the_plan_hash_with_an_empty_handoff_folder_equals_the_hash_without_it(box):
    before = state.plan_hash(box)
    box.p("handoff").mkdir()
    assert state.plan_hash(box) == before


def test_the_proposals_of_the_map_feed_the_task_merge_ruling_check(
    box, capsys, monkeypatch
):
    monkeypatch.setattr(state, "ends_6", lambda run: True)
    spec, tf = tiny_spec()
    inp = mkmap(spec, theme_feature=tf, min_stories=2)
    monkeypatch.setattr(workmap, "load_inputs", lambda run, cfg, facts: inp)
    assert drive(box, capsys)[0] == 0
    assert iterplan.ruling_context(box)["proposed_merges"] == {
        "other-lou": "billing-lou",
        "web-lou": "billing-lou",
    }


def test_the_real_loader_feeds_lanes_from_merge_scope_overlaps_only_never_from_same_owner_pairs(
    box,
):
    box.p("plan").mkdir(exist_ok=True)
    box.p("cards").mkdir(exist_ok=True)
    krow = lambda k, n: {  # noqa: E731
        "key": k,
        "repo": "sample-org/web",
        "repo_node_id": "R1",
        "number": str(n),
        "issue_node_id": f"I{n}",
        "state": "open",  # noqa: E731
        "title": f"T {k}",
        "assignees": "",
        "board_item_id": "",
        "iteration": "",
    }
    tables.write(
        box.p("keys.tsv"), [krow("WEB-1", 1), krow("WEB-2", 2), krow("WEB-3", 3)]
    )
    tables.write(
        box.p("manifest.tsv"),
        [
            {"key": k, "input_file": f"inputs/{k}.md", "batch": "01"}
            for k in ("WEB-1", "WEB-2", "WEB-3")
        ],
    )
    box.p("cards", "batch-01.md").write_text(
        "Status: complete\n\n"
        + "".join(
            card_text(
                k,
                kind="bug-fix",
                area="none",
                **{"priority-change": "same", "priority-evidence": "none"},
            )
            for k in ("WEB-1", "WEB-2", "WEB-3")
        ),
        encoding="utf-8",
    )
    sel = {
        "key": "",
        "in_out": "in",
        "reason": "ready",
        "detail": "",
        "fit": "ready",
        "size": "S",
        "priority": "Medium",
        "theme": "Billing",
        "title": "t",
    }
    tables.write(
        box.p("plan", "selection.tsv"),
        [{**sel, "key": k} for k in ("WEB-1", "WEB-2", "WEB-3")],
    )
    tables.write(
        box.p("plan", "assignment.tsv"),
        [
            {
                "key": k,
                "person": "lou",
                "rule": "theme-owner",
                "theme": "Billing",
                "split_rule": "",
                "start_check": "no",
                "detail": "",
            }
            for k in ("WEB-1", "WEB-2", "WEB-3")
        ],
    )
    tables.write(
        box.p("plan", "themes.tsv"),
        [
            {
                "theme": "Billing",
                "feature": "other",
                "feature_reason": "none",
                "owner": "lou",
                "basis": "most-held",
                "stories": "WEB-1,WEB-2,WEB-3",
            }
        ],
    )
    tables.write(
        box.p("plan", "same-owner.tsv"),
        [{"key_a": "WEB-1", "key_b": "WEB-2", "evidence": "e"}],
    )
    tables.write(
        box.p("plan", "overlaps.tsv"),
        [
            {
                "key_a": "WEB-2",
                "key_b": "WEB-3",
                "kind": "merge-scope",
                "evidence": "e",
            },
            {"key_a": "WEB-1", "key_b": "WEB-3", "kind": "link-only", "evidence": "e"},
        ],
    )
    cfg = iterplan.Ctx(args=None, run=box, session="s1").config()
    facts = {
        "iteration": {"title": "Iteration 3"},
        "ending_iteration": None,
        "writer": {"person": cfg["writer"]},
        "repositories": {},
        "people_access": {},
    }
    inp = workmap.load_inputs(box, cfg, facts)
    assert inp.merge_scope == [("WEB-2", "WEB-3")] and sorted(inp.assignment) == [
        "WEB-1",
        "WEB-2",
        "WEB-3",
    ]
    data = workmap.build(inp)
    assert [lane["stories"] for lane in data["lanes"]["lou"]] == [
        ["WEB-1"],
        ["WEB-2", "WEB-3"],
    ]


def test_the_real_loader_takes_blockers_from_the_newest_live_read_where_it_could_read_them(
    box,
):
    box.p("plan").mkdir(exist_ok=True)
    box.p("cards").mkdir(exist_ok=True)
    names = ("WEB-1", "WEB-2", "WEB-3", "WEB-4")
    tables.write(
        box.p("keys.tsv"),
        [
            {
                "key": k,
                "repo": "sample-org/web",
                "repo_node_id": "R1",
                "number": k[-1],
                "issue_node_id": f"I{k[-1]}",
                "state": "open",
                "title": f"T {k}",
                "assignees": "",
                "board_item_id": "",
                "iteration": "",
            }
            for k in names
        ],
    )
    tables.write(
        box.p("manifest.tsv"),
        [{"key": k, "input_file": f"inputs/{k}.md", "batch": "01"} for k in names],
    )
    box.p("cards", "batch-01.md").write_text(
        "Status: complete\n\n"
        + "".join(
            card_text(
                k,
                kind="bug-fix",
                area="none",
                **{"priority-change": "same", "priority-evidence": "none"},
            )
            for k in names
        ),
        encoding="utf-8",
    )
    sel = {"in_out": "in", "reason": "ready", "detail": "", "fit": "ready"}
    sel |= {"size": "S", "priority": "Medium", "theme": "Billing", "title": "t"}
    tables.write(box.p("plan", "selection.tsv"), [{**sel, "key": k} for k in names])
    tables.write(
        box.p("plan", "assignment.tsv"),
        [
            {
                "key": k,
                "person": "lou",
                "rule": "theme-owner",
                "theme": "Billing",
                "split_rule": "",
                "start_check": "no",
                "detail": "",
            }
            for k in names
        ],
    )
    tables.write(
        box.p("plan", "themes.tsv"),
        [
            {
                "theme": "Billing",
                "feature": "other",
                "feature_reason": "none",
                "owner": "lou",
                "basis": "most-held",
                "stories": ",".join(names),
            }
        ],
    )
    # the snapshot says WEB-1 and WEB-3 are blocked by WEB-2 and WEB-4
    tables.write(
        box.p("blocked-by.tsv"),
        [
            {"key": "WEB-1", "blocker": "WEB-2", "blocker_state": "open"},
            {"key": "WEB-3", "blocker": "WEB-4", "blocker_state": "open"},
        ],
    )
    cfg = iterplan.Ctx(args=None, run=box, session="s1").config()
    facts = {
        "iteration": {"title": "Iteration 3"},
        "ending_iteration": None,
        "writer": {"person": cfg["writer"]},
        "repositories": {},
        "people_access": {},
    }

    def blockers():
        inp = workmap.load_inputs(box, cfg, facts)
        return sorted(
            (e["from"], e["to"])
            for e in inp.edges
            if e["evidence"] == "live blocked-by link"
        )

    assert blockers() == [("WEB-1", "WEB-2"), ("WEB-3", "WEB-4")]
    (box.p("live")).mkdir(exist_ok=True)

    def row(key, open_blockers, read):
        return {
            "key": key,
            "state": "open",
            "assignees": "",
            "board_value": "(not on the board)",
            "milestone": "",
            "open_blockers": open_blockers,
            "blocker_read": read,
            "pull_requests": "",
            "carry": "no",
            "picked_up": "no",
            "evidence": "e",
        }

    # WEB-1 was read and its blocker is gone; WEB-2 gained one; WEB-3's read failed, so its snapshot link stays
    tables.write(
        box.p("live", "plan-facts.tsv"),
        [
            row("WEB-1", "", "ok"),
            row("WEB-2", "WEB-4,other-org/lib#7", "ok"),
            row("WEB-3", "", "unknown"),
        ],
    )
    assert blockers() == [
        ("WEB-2", "WEB-4"),
        ("WEB-2", "other-org/lib#7"),
        ("WEB-3", "WEB-4"),
    ]  # a blocker in another repository is kept as it is


# ---------------------------------------------------------------- check map (MAP-1 to MAP-26)
def clean_map():
    """A map with two owners, a lane, a cross-owner wait, all three theme reasons and one ruling: every check passes on it."""
    spec = {
        "WEB-1": story("lou", "A"),
        "WEB-2": story("lou", "A"),
        "WEB-3": story("max", "B"),
        "WEB-4": story("lou", "C"),
    }
    tf = {"A": ("billing", "listed"), "B": ("web", "meaning"), "C": ("other", "none")}
    note = {
        "id": "R1",
        "time": "",
        "kind": "note",
        "key": "WEB-1",
        "before": "",
        "value": "a note",
        "reason": "because",
        "source": "chat",
        "by": "session",
        "supersedes": "",
    }
    people = [person("lou", role="approver"), person("max")]
    inp = mkmap(
        spec,
        edges=[("WEB-2", "WEB-1", "hard"), ("WEB-3", "WEB-1", "hard")],
        theme_feature=tf,
        rulings=[note],
        out=["WEB-7"],
        people=people,
        overlaps=[
            {
                "key_a": "WEB-1",
                "key_b": "WEB-3",
                "kind": "merge-scope",
                "evidence": "same file",
            }
        ],
    )
    inp.cfg["features"][0]["themes"] = ["A"]
    inp.keys = {k: {**v, "state": "open"} for k, v in inp.keys.items()}
    inp.questions = [
        {
            "key": "WEB-1",
            "question": "Which format?",
            "kind": "design",
            "answer": "use csv",
        }
    ]
    data = workmap.build(inp)
    tpl = (workmap.SKILL_BASE / "templates" / "build" / "plan-record.md").read_text(
        encoding="utf-8"
    )
    otpl = (workmap.SKILL_BASE / "templates" / "build" / "overview.md").read_text(
        encoding="utf-8"
    )
    plan = planrecord.plan_text(inp, data, tpl, "run-1")
    overviews = {
        p: planrecord.overview_text(inp, data, p, otpl, "run-1") for p in ("lou", "max")
    }
    return inp, data, plan, overviews


def ids(found):
    return {c for c, _m in found}


def test_a_clean_map_passes_all_twenty_six_checks():
    inp, data, plan, ov = clean_map()
    assert [c for c, _ in mapcheck.CHECKS] == [f"MAP-{i}" for i in range(1, 27)]
    assert mapcheck.check(inp, data, plan, ov) == []


def test_map_2_lets_an_explicitly_included_story_stay_on_another_iteration():
    inp, data, plan, ov = clean_map()
    first = next(iter(data["stories"]))
    inp.sel.board[first] = "Iteration 1"
    assert mapcheck.map_2(inp, data, plan, ov, None)  # left alone, it still fails
    row = next(r for r in inp.selection_rows if r["key"] == first)
    row["reason"] = "owner-added"  # the approver's include ruling (selection rule 3)
    assert mapcheck.map_2(inp, data, plan, ov, None) == []
    other = next(k for k in data["stories"] if k != first)
    inp.sel.board[other] = "Iteration 1"  # no include ruling for this one
    assert len(mapcheck.map_2(inp, data, plan, ov, None)) == 1


def test_map_22_matches_a_branch_name_as_a_whole_word():
    inp, data, plan, ov = clean_map()
    inp.facts["repositories"]["WEB"]["roles"] = {
        "role": {"name": "main", "source": "c"}
    }
    # the carry-over table heading `Remaining` holds `main` as a part of a word: it does not name the branch
    assert mapcheck.map_22(inp, data, plan + "\n| Remaining | 2 |", ov, None) == []
    assert mapcheck.map_22(
        inp, data, plan + "\nmerge it into main today", ov, None
    ) == ["a branch name (<<main>>) in a story's text"]
    assert mapcheck.map_22(inp, data, plan + "\nmain.", ov, None) != []
    assert mapcheck.map_22(inp, data, plan, {"lou": "mainstream"}, None) == []
    assert mapcheck.map_22(inp, data, plan, {"lou": "on main"}, None) != []


def lane_of(data, key):
    return data["stories"][key]["lane"]


def f_map_7(inp, data, plan, ov):
    data["owner_history"]["WEB-2"] = ["lou", "max"]
    return inp, data, plan + f"\n| {workmap.ref(inp, 'WEB-2')} | Max Sample |", ov


def f_map_14(inp, data, plan, ov):
    inp.cfg["areas"] = [
        {"id": "billing", "owner": "lou", "meaning": "m", "title_words": []}
    ]
    inp.sel.cards["WEB-3"]["area"] = "billing"
    return inp, data, plan, ov


def f_map_22(inp, data, plan, ov):
    inp.facts["repositories"]["WEB"]["roles"] = {
        "role": {"name": "planted-name", "source": "c"}
    }
    return inp, data, plan + "\nstory text with planted-name inside", ov


def mutate(fn):
    def apply(inp, data, plan, ov):
        fn(inp, data, plan, ov)
        return inp, data, plan, ov

    return apply


def drop_story(inp, data, plan, ov):
    del data["stories"]["WEB-4"]


def two_lanes_owner(inp, data, plan, ov):
    data["lanes"]["lou"][0]["stories"].append("WEB-3")


FAILS = {
    "MAP-1": mutate(drop_story),
    "MAP-2": mutate(lambda inp, d, p, o: inp.keys["WEB-1"].update(state="closed")),
    "MAP-3": lambda inp, d, p, o: (inp, d, p.replace("lou-1", "lou-9"), o),
    "MAP-4": mutate(lambda inp, d, p, o: d["stories"]["WEB-1"].update(position=5)),
    "MAP-5": mutate(
        lambda inp, d, p, o: d["stories"]["WEB-2"]["start"].update(now=True)
    ),
    "MAP-6": mutate(
        lambda inp, d, p, o: d["stories"]["WEB-2"]["start"].update(
            notes=["Max Sample decides"]
        )
    ),
    "MAP-7": f_map_7,
    "MAP-8": lambda inp, d, p, o: (
        inp,
        d,
        p.replace(workmap.ref(inp, "WEB-2"), "gone"),
        o,
    ),
    "MAP-9": mutate(lambda inp, d, p, o: d["stories"]["WEB-1"].update(gate="hold: x")),
    "MAP-10": mutate(
        lambda inp, d, p, o: inp.questions[0].update(
            key="WEB-2", answer="start now, then ship"
        )
    ),
    "MAP-11": mutate(
        lambda inp, d, p, o: d["stories"]["WEB-3"]["start"]["between_people"][0].update(
            owner="max"
        )
    ),
    "MAP-12": mutate(lambda inp, d, p, o: d.update(writes=[])),
    "MAP-12 (DV13)": mutate(
        lambda inp, d, p, o: inp.assignees.update({"WEB-1": ["max-sample"]})
    ),
    "MAP-12 (unruled removal)": mutate(
        lambda inp, d, p, o: d["writes"].append(
            {
                "story": "WEB-1",
                "kind": "assignee-remove",
                "value": "max-sample",
                "reason": "reassign",
                "restricted": "no",
                "who": "",
            }
        )
    ),
    "MAP-12 (outside the config)": mutate(
        lambda inp, d, p, o: inp.assignees.update({"WEB-1": ["stranger"]})
    ),
    "MAP-13": mutate(
        lambda inp, d, p, o: inp.cfg["people"][1].update(status="leaving")
    ),
    "MAP-14": f_map_14,
    "MAP-16": lambda inp, d, p, o: (
        inp,
        d,
        p,
        {**o, "lou": o["lou"].replace("Stories: 3", "Stories: 9")},
    ),
    "MAP-17": mutate(lambda inp, d, p, o: inp.keys["WEB-1"].update(number="")),
    "MAP-18": lambda inp, d, p, o: (inp, d, p + " a " + render.EM_DASH + " b", o),
    "MAP-19": lambda inp, d, p, o: (inp, d, p + " see #12 now", o),
    "MAP-20": lambda inp, d, p, o: (inp, d, p + " at 2026-12-12 05:56 UTC", o),
    "MAP-20 (zone)": lambda inp, d, p, o: (
        inp,
        d,
        p + " at " + render.time_label("2026-12-12T05:56:00Z", "Europe/Paris"),
        o,
    ),
    "MAP-21": mutate(
        lambda inp, d, p, o: inp.selection_rows[-1].update(detail="12 days left")
    ),
    "MAP-22": f_map_22,
    "MAP-23": mutate(lambda inp, d, p, o: inp.sel.rulings[0].update(reason="")),
    "MAP-24": mutate(two_lanes_owner),
    "MAP-25": mutate(
        lambda inp, d, p, o: d["tasks"].append(copy.deepcopy(d["tasks"][0]))
    ),
    "MAP-26": mutate(lambda inp, d, p, o: d["themes"][0].update(reason="bogus")),
}


@pytest.mark.parametrize(
    "name", sorted(FAILS, key=lambda c: (int(c.split()[0].split("-")[1]), c))
)
def test_each_map_check_has_a_failing_fixture_beside_the_passing_map(name):
    inp, data, plan, ov = FAILS[name](*copy.deepcopy(clean_map()))
    found = mapcheck.check(inp, data, plan, ov)
    assert name.split()[0] in ids(found) and not any(
        "could not read" in m for c, m in found if c == name.split()[0]
    )


def regenerate(inp):
    """The map and both texts rebuilt from the (changed) inputs, as `build map` would."""
    data = workmap.build(inp)
    tpl = (workmap.SKILL_BASE / "templates" / "build" / "plan-record.md").read_text(
        encoding="utf-8"
    )
    otpl = (workmap.SKILL_BASE / "templates" / "build" / "overview.md").read_text(
        encoding="utf-8"
    )
    return (
        data,
        planrecord.plan_text(inp, data, tpl, "run-1"),
        {
            p: planrecord.overview_text(inp, data, p, otpl, "run-1")
            for p in ("lou", "max")
        },
    )


def test_map_12_dv13_passes_when_an_assignee_is_removed_by_ruling_or_named_in_a_start_check():
    inp, data, plan, ov = clean_map()
    inp.assignees["WEB-1"] = ["max-sample", "stranger"]
    data, plan, ov = regenerate(
        inp
    )  # no ruling: both stay and the story's start checks name them
    assert data["stories"]["WEB-1"]["start"]["assignee_checks"] == [
        "max-sample",
        "stranger",
    ]
    assert "MAP-12" not in ids(mapcheck.check(inp, data, plan, ov))
    inp.sel.rulings.append(
        {
            "id": "R2",
            "time": "",
            "kind": "assignee-remove",
            "key": "WEB-1",
            "before": "",
            "value": "max-sample",
            "reason": "moved",
            "source": '"remove him"',
            "by": "lou",
            "supersedes": "",
        }
    )
    data, plan, ov = regenerate(inp)
    assert [w["value"] for w in data["writes"] if w["kind"] == "assignee-remove"] == [
        "max-sample"
    ]
    assert data["stories"]["WEB-1"]["start"]["assignee_checks"] == [
        "stranger"
    ] and "MAP-12" not in ids(mapcheck.check(inp, data, plan, ov))


def test_a_time_in_the_configured_zone_with_the_skills_own_label_passes_map_20():
    inp, data, plan, ov = clean_map()
    for iso in ("2026-12-12T05:56:00Z", "2026-07-01T12:00:00Z"):
        assert "MAP-20" not in ids(
            mapcheck.check(
                inp, data, plan + " at " + render.time_label(iso, "Europe/Lisbon"), ov
            )
        )


def test_map_15_fails_when_apply_links_would_change_files(monkeypatch):
    inp, data, plan, ov = clean_map()
    monkeypatch.setattr(links, "repeat_safe", lambda run: False)
    assert "MAP-15" in ids(mapcheck.check(inp, data, plan, ov, run=object()))
    monkeypatch.setattr(links, "repeat_safe", lambda run: True)
    assert "MAP-15" not in ids(mapcheck.check(inp, data, plan, ov, run=object()))


def test_every_check_id_has_a_failing_fixture():
    assert {n.split()[0] for n in FAILS} | {"MAP-15"} == {c for c, _ in mapcheck.CHECKS}


def test_a_time_figure_used_as_a_reason_fails_map_21_and_a_plain_number_does_not():
    inp, data, plan, ov = clean_map()
    inp.assignment["WEB-1"]["detail"] = "waits 3 weeks for the vendor"
    assert "MAP-21" in ids(mapcheck.check(inp, data, plan, ov))
    inp.assignment["WEB-1"]["detail"] = "the second of two rules"
    assert "MAP-21" not in ids(mapcheck.check(inp, data, plan, ov))


def test_a_move_of_a_story_to_another_owner_is_remembered_in_the_map_history():
    inp, data, plan, ov = clean_map()
    inp.assignment["WEB-4"]["person"] = "max"
    moved = workmap.build(inp, data)
    assert moved["owner_history"]["WEB-4"] == ["lou", "max"] and moved["owner_history"][
        "WEB-1"
    ] == ["lou"]
    assert workmap.dumps(workmap.build(inp, moved)) == workmap.dumps(
        moved
    )  # a rebuild with the same inputs changes nothing


def test_the_verb_check_map_exits_1_on_a_failure_and_0_on_the_replayed_clean_run(
    box, capsys, monkeypatch
):
    monkeypatch.setattr(state, "ends_6", lambda run: True)
    inp, data, plan, ov = clean_map()
    monkeypatch.setattr(workmap, "load_inputs", lambda run, cfg, facts: inp)
    monkeypatch.setattr(links, "repeat_safe", lambda run: True)

    def run_verb(*argv):
        code = iterplan.main([*argv, "--run", str(box.path), "--session", "s1"])
        return code, [
            ln
            for ln in capsys.readouterr().out.splitlines()
            if ln.startswith("ITERPLAN ")
        ][0]

    assert run_verb("check", "map")[0] == 1  # no map yet
    assert run_verb("build", "map")[0] == 0
    code, line = run_verb("check", "map")
    assert code == 0 and "checks=26" in line
    box.p("PLAN.md").write_text(
        box.p("PLAN.md").read_text(encoding="utf-8") + " see #12 now", encoding="utf-8"
    )
    code, line = run_verb("check", "map")
    assert code == 1 and "MAP-" in line
    inp.assignment["WEB-4"]["person"] = (
        "max"  # the inputs moved after the build: the map is stale
    )
    box.p("PLAN.md").write_text(
        box.p("PLAN.md").read_text(encoding="utf-8").replace(" see #12 now", ""),
        encoding="utf-8",
    )
    code, line = run_verb("check", "map")
    assert code == 1 and "older" in line


def merged_map():
    """The tiny-task map after an approved merge of web-lou into billing-lou: every check passes on it."""
    spec, tf = tiny_spec()
    rl = [
        {
            **ruling("task-merge", "web-lou", "billing-lou", "small-task"),
            "id": "R9",
            "source": '"merge it"',
            "by": "lou",
        }
    ]
    people = [person("lou", role="approver"), person("max")]
    inp = mkmap(spec, theme_feature=tf, min_stories=2, rulings=rl, people=people)
    data = workmap.build(inp)
    tpl = (workmap.SKILL_BASE / "templates" / "build" / "plan-record.md").read_text(
        encoding="utf-8"
    )
    otpl = (workmap.SKILL_BASE / "templates" / "build" / "overview.md").read_text(
        encoding="utf-8"
    )
    return (
        inp,
        data,
        planrecord.plan_text(inp, data, tpl, "run-1"),
        {
            p: planrecord.overview_text(inp, data, p, otpl, "run-1")
            for p in ("lou", "max")
        },
    )


def test_a_merged_map_passes_every_check():
    inp, data, plan, ov = merged_map()
    assert (
        data["task_merges"] == [{"task": "web-lou", "host": "billing-lou"}]
        and mapcheck.check(inp, data, plan, ov) == []
    )


MERGE_FAILS = {
    "the record holds no merge": lambda inp, d: d.update(task_merges=[]),
    "does not list it in merged_from": lambda inp, d: next(
        t for t in d["tasks"] if t["id"] == "billing-lou"
    ).update(merged_from=[]),
    "the record holds no merge of it into other-lou": lambda inp, d: (
        next(t for t in d["tasks"] if t["id"] == "billing-lou").update(merged_from=[]),
        next(t for t in d["tasks"] if t["id"] == "other-lou").update(
            merged_from=["web-lou"]
        ),
    ),
    "without a task-merge ruling": lambda inp, d: inp.sel.rulings.clear(),
    "sits in task": lambda inp, d: d["stories"]["WEB-6"].update(task="billing-lou"),
    "is not <feature>-<person>": lambda inp, d: next(
        t for t in d["tasks"] if t["id"] == "billing-lou"
    ).update(feature="web"),
}


@pytest.mark.parametrize("message", sorted(MERGE_FAILS))
def test_map_25_checks_a_merge_in_both_directions(message):
    inp, data, plan, ov = merged_map()
    MERGE_FAILS[message](inp, data)
    found = [m for c, m in mapcheck.check(inp, data, plan, ov) if c == "MAP-25"]
    assert any(message in m for m in found), found


def test_map_12_refuses_a_planned_removal_that_no_approved_ruling_names():
    inp, data, plan, ov = clean_map()
    inp.assignees["WEB-1"] = ["max-sample"]
    data["writes"].append(
        {
            "story": "WEB-1",
            "kind": "assignee-remove",
            "value": "max-sample",
            "reason": "reassign",
            "restricted": "no",
            "who": "",
        }
    )
    assert any(
        "no approved assignee-remove ruling" in m
        for c, m in mapcheck.check(inp, data, plan, ov)
        if c == "MAP-12"
    )
