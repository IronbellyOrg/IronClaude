"""The work map, wave 7: lanes, start lines, tasks and merges, write intents, `PLAN.md` and the overviews."""

import copy
import json
import re

import iterplan  # noqa: E402
import pytest
from lib import keys as keymod  # noqa: E402
from lib import (  # noqa: E402
    mapcheck,
    planrecord,
    render,
    state,
    workmap,
)

from .snapworld import World, issue, item, make_run  # noqa: E402
from .test_select import build, ruling  # noqa: E402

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


def test_a_cycle_among_hard_edges_is_reported_as_a_problem():
    data = workmap.build(
        mkmap(
            {"WEB-1": story("lou"), "WEB-2": story("lou")},
            edges=[("WEB-1", "WEB-2", "hard"), ("WEB-2", "WEB-1", "hard")],
        )
    )
    assert data["problems"] and "cycle" in data["problems"][0]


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
    return run


def drive(run, capsys):
    code = iterplan.main(["build", "map", "--run", str(run.path)])
    lines = [
        ln for ln in capsys.readouterr().out.splitlines() if ln.startswith("ITERPLAN ")
    ]
    assert len(lines) == 1
    return code, lines[0]


def test_build_map_refuses_before_wave_6_ends(box, capsys):
    code, line = drive(box, capsys)
    assert code == 1 and "failed" in line and not box.p("plan", "map.json").exists()


def test_a_rebuild_with_unchanged_inputs_leaves_the_map_byte_equal(
    box, capsys, monkeypatch
):
    state.end_wave(box, 6)
    inp = mkmap({"WEB-1": story("lou"), "WEB-2": story("max")})
    monkeypatch.setattr(workmap, "load_inputs", lambda run, cfg, facts: inp)
    code, line = drive(box, capsys)
    assert code == 0 and "stories=2" in line
    first = box.p("plan", "map.json").read_bytes()
    plan_before = box.p("PLAN.md").read_bytes()
    code, line = drive(box, capsys)
    assert (
        code == 0
        and box.p("plan", "map.json").read_bytes() == first
        and box.p("PLAN.md").read_bytes() == plan_before
    )
    changed = mkmap({"WEB-1": story("lou"), "WEB-2": story("lou")})
    monkeypatch.setattr(workmap, "load_inputs", lambda run, cfg, facts: changed)
    code, line = drive(box, capsys)
    assert (
        code == 0
        and json.loads(box.p("plan", "map.json").read_text())["stories"]["WEB-2"][
            "owner"
        ]
        == "lou"
    )
    assert not box.p(
        "overview"
    ).exists()  # the owner files of wave 8 replace the overviews
    state.end_wave(box, 7)
    stale = box.p("handoff", "owners", "max.md")
    stale.parent.mkdir(parents=True)
    stale.write_text("a file of a person who no longer owns a story")
    assert iterplan.main(["build", "handoffs", "--run", str(box.path)]) == 0
    capsys.readouterr()
    assert box.p("handoff", "owners", "lou.md").exists() and not stale.exists()


def test_build_map_writes_nothing_when_the_text_breaks_a_rule(box, capsys, monkeypatch):
    state.end_wave(box, 6)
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


# ---------------------------------------------------------------- check map (six checks)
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


def test_a_clean_map_passes_the_six_checks():
    inp, data, plan, ov = clean_map()
    assert [c for c, _ in mapcheck.CHECKS] == [f"MAP-{i}" for i in range(1, 7)]
    assert mapcheck.check(inp, data, plan, ov) == []


def mutate(fn):
    def apply(inp, data, plan, ov):
        fn(inp, data, plan, ov)
        return inp, data, plan, ov

    return apply


FAILS = {
    "MAP-1": mutate(lambda inp, d, p, o: d["stories"].pop("WEB-4")),
    "MAP-2": mutate(lambda inp, d, p, o: inp.cfg["people"][1].update(status="leaving")),
    "MAP-3": mutate(lambda inp, d, p, o: d["stories"]["WEB-1"].update(position=5)),
    "MAP-4": mutate(lambda inp, d, p, o: d["themes"][0].update(feature="bogus")),
    "MAP-5": lambda inp, d, p, o: (inp, d, p.replace("lou-1", "lou-9"), o),
    "MAP-6": lambda inp, d, p, o: (inp, d, p + " see #12 now", o),
}


@pytest.mark.parametrize("name", sorted(FAILS))
def test_each_map_check_has_a_failing_fixture_beside_the_passing_map(name):
    inp, data, plan, ov = FAILS[name](*copy.deepcopy(clean_map()))
    found = mapcheck.check(inp, data, plan, ov)
    assert name in ids(found) and not any(
        "could not read" in m for c, m in found if c == name
    )


def test_a_time_figure_used_as_a_reason_fails_map_6_and_a_plain_number_does_not():
    inp, data, plan, ov = clean_map()
    inp.assignment["WEB-1"]["detail"] = "waits 3 weeks for the vendor"
    assert "MAP-6" in ids(mapcheck.check(inp, data, plan, ov))
    inp.assignment["WEB-1"]["detail"] = "the second of two rules"
    assert "MAP-6" not in ids(mapcheck.check(inp, data, plan, ov))


def test_the_verb_check_map_exits_1_on_a_failure_and_0_on_the_replayed_clean_run(
    box, capsys, monkeypatch
):
    state.end_wave(box, 6)
    inp, data, plan, ov = clean_map()
    monkeypatch.setattr(workmap, "load_inputs", lambda run, cfg, facts: inp)

    def run_verb(*argv):
        code = iterplan.main([*argv, "--run", str(box.path)])
        return code, [
            ln
            for ln in capsys.readouterr().out.splitlines()
            if ln.startswith("ITERPLAN ")
        ][0]

    assert run_verb("check", "map")[0] == 1  # no map yet
    assert run_verb("build", "map")[0] == 0
    code, line = run_verb("check", "map")
    assert code == 0 and "checks=6" in line and state.ended(box, 7)
    box.p("PLAN.md").write_text(
        box.p("PLAN.md").read_text(encoding="utf-8") + " see #12 now", encoding="utf-8"
    )
    code, line = run_verb("check", "map")
    assert code == 1 and "MAP-" in line
    inp.assignment["WEB-4"]["person"] = "max"  # the inputs moved after the build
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


def test_a_value_is_never_read_as_a_field():
    values = {"ONE": "see {{TWO}} and {{NOBODY}}", "TWO": "x"}
    out = planrecord.fill("a {{ONE}} b {{TWO}}", values)
    assert out == "a see {{TWO}} and {{NOBODY}} b x"


def test_a_stopped_map_write_leaves_wave_7_not_ended(box, capsys, monkeypatch):
    state.end_wave(box, 6)
    inp = mkmap({"WEB-1": story("lou")})
    monkeypatch.setattr(workmap, "load_inputs", lambda run, cfg, facts: inp)
    assert drive(box, capsys)[0] == 0
    state.end_wave(box, 7)
    real = state.write_file

    def map_write_stops(path, data):
        if str(path).endswith("map.json"):
            raise RuntimeError("stopped")
        return real(path, data)

    monkeypatch.setattr(state, "write_file", map_write_stops)
    assert drive(box, capsys)[0] == 2
    assert not state.ended(box, 7)
