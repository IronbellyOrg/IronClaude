# ruff: noqa: F811
"""plan-writes, the rule cases of the release order (design 7.1): the Pipeline level rules and their closed reasons, the Status words, the launch
route and the trigger-label cap, and the conditions under which a story gets no `approved` row."""

import json

import pytest
from lib import tables, writeplan  # noqa: E402

from .snapworld import single  # noqa: E402
from .test_apply import (  # noqa: E402,F401
    APPROVED12,
    APPROVED13,
    APPROVED_YES,
    CLEAN,
    E12,
    E13,
    LABELS12,
    LABELS13,
    WEB_ISSUES,
    Hub,
    add_ruling,
    apply_box,
    apply_planned,
    apply_world,
    final_of,
    go,
    rows_of,
    shapes,
    states_of,
    verb,
    web_issue,
    without,
    write_cards,
)
from .test_never_overwrite import (  # noqa: E402
    LABEL,
    inputs,
    journal_kinds,
    kinds_of,
    piece_row,
    plan_of,
    replan,
    set_single,
)


def level_of(cards=None, live=None, rulings=()):
    plan = plan_of(
        stories={"WEB-1": live or {}}, cards={"WEB-1": cards or {}}, rulings=rulings
    )
    row = piece_row(plan, "WEB-1", "pipeline")
    return row["desired"], row["reason"]


# ---------------------------------------------------------------- the Pipeline level: seven rules, first match wins
def test_rule_1_a_pipeline_ruling_wins_over_every_other_rule():
    assert level_of(
        cards={"gate": "hold: x", "architecture-change": "large"},
        rulings=[("pipeline", "WEB-1", "Full")],
    ) == ("Full", "pipeline-ruling")
    assert level_of(rulings=[("pipeline", "WEB-1", "Worktree")]) == (
        "Worktree",
        "pipeline-ruling",
    )


def test_rule_2_full_submit_comes_only_from_a_ruling():
    assert level_of(rulings=[("pipeline", "WEB-1", "Full Submit")]) == (
        "Full Submit",
        "pipeline-ruling",
    )
    seen = {
        level_of(cards=c, live=lv)[0]
        for c in (
            {},
            {"kind": "enhancement"},
            {"size": "XL"},
            {"gate": "permission: x"},
        )
        for lv in ({}, {"complexity": "Complex"}, {"complexity": "unknown"})
    }
    assert "Full Submit" not in seen and "None" not in seen


@pytest.mark.parametrize(
    "cards",
    [
        {"gate": "hold: x"},
        {"gate": "permission: x"},
        {"gate": "spend: x"},
        {"gate": "removal: x"},
        {"architecture-change": "moderate"},
        {"architecture-change": "large"},
    ],
)
def test_rule_3_a_story_that_needs_plan_approval_gets_worktree(cards):
    assert level_of(cards=cards) == ("Worktree", "needs-plan-approval")


def test_rule_3_only_the_two_card_facts_decide_it():
    assert level_of(cards={"gate": "none", "architecture-change": "none"}) == (
        "Full",
        "bug",
    )


@pytest.mark.parametrize(
    "cards,live",
    [
        ({"kind": ""}, {}),
        ({"size": ""}, {}),
        ({}, {"complexity": "unknown"}),
        ({"kind": "enhancement", "size": ""}, {}),
    ],
)
def test_rule_7_unreadable_facts_give_worktree_before_the_bug_rule(cards, live):
    assert level_of(cards=cards, live=live) == ("Worktree", "facts-unreadable")


def test_rule_4_a_bug_gets_full():
    assert level_of(
        cards={"kind": "bug-fix", "size": "XL"}, live={"complexity": "Complex"}
    ) == ("Full", "bug")


@pytest.mark.parametrize(
    "cards,live",
    [
        ({"kind": "enhancement"}, {"complexity": "Complex"}),
        ({"kind": "enhancement", "size": "L"}, {}),
        ({"kind": "gap-closer", "size": "XL"}, {"complexity": "Simple"}),
    ],
)
def test_rule_5_a_complex_or_large_feature_gets_worktree(cards, live):
    assert level_of(cards=cards, live=live) == ("Worktree", "complex-or-large-feature")


@pytest.mark.parametrize(
    "cards,live",
    [
        ({"kind": "enhancement"}, {}),
        ({"kind": "docs", "size": "M"}, {"complexity": "Medium"}),
        ({"kind": "chore"}, {"complexity": "Simple"}),
    ],
)
def test_rule_6_any_other_feature_gets_full_and_an_unset_complexity_counts_as_medium(
    cards, live
):
    assert level_of(cards=cards, live=live) == ("Full", "feature")


def test_every_closed_reason_is_reached_and_no_other_appears():
    reasons = {
        level_of(rulings=[("pipeline", "WEB-1", "Full")])[1],
        level_of(cards={"gate": "hold: x"})[1],
        level_of(cards={"kind": ""})[1],
        level_of()[1],
        level_of(cards={"kind": "enhancement", "size": "L"})[1],
        level_of(cards={"kind": "enhancement"})[1],
    }
    assert reasons == set(writeplan.RELEASE["pipeline_reasons"])


# ---------------------------------------------------------------- the Status
def test_the_status_word_is_the_configs_or_a_rulings_and_only_a_writable_word():
    assert piece_row(plan_of(), "WEB-1", "status")["desired"] == "Ready"
    assert (
        piece_row(
            plan_of(rulings=[("release-status", "WEB-1", "plan")]), "WEB-1", "status"
        )["desired"]
        == "Plan"
    )
    assert set(writeplan.RELEASE["status_words"]).isdisjoint(
        writeplan.RELEASE["refused_status_words"]
    )


@pytest.mark.parametrize(
    "current,blocked",
    [
        ("", False),
        ("Backlog", False),
        ("Ready", False),
        ("Spec", True),
        ("Implement", True),
        ("Done", True),
    ],
)
def test_the_status_is_moved_only_from_empty_or_backlog_and_any_other_acting_value_blocks_approved(
    current, blocked
):
    plan = plan_of(stories={"WEB-1": {"status": current}})
    assert ("approved" not in kinds_of(plan)) == blocked
    assert (piece_row(plan, "WEB-1", "status")["blocks approved"] == "yes") == blocked


def test_a_story_with_a_planned_status_of_backlog_gets_no_approved_row_and_keeps_its_watcher_route():
    plan = plan_of(rulings=[("release-status", "WEB-1", "backlog")])
    assert (
        "approved" not in kinds_of(plan)
        and piece_row(plan, "WEB-1", "status")["desired"] == "Backlog"
    )
    assert {r["launch"] for r in plan.rows} == {"watcher"} and any(
        "planned Status is backlog" in line for line in plan.start_left
    )


# ---------------------------------------------------------------- the launch route
def routes(**kw):
    plan = plan_of(**kw)
    return {r["launch"] for r in plan.rows}, set(kinds_of(plan))


def test_a_watcher_story_gets_every_piece_and_a_manual_story_only_board_iteration_and_assignee():
    launches, kinds = routes()
    assert launches == {"watcher"} and kinds == {
        "board-add",
        "iteration",
        "assignee-add",
        "trigger-label",
        "pipeline",
        "status",
        "approved",
    }
    launches, kinds = routes(rulings=[("launch", "WEB-1", "manual")])
    assert launches == {"manual"} and kinds == {
        "board-add",
        "iteration",
        "assignee-add",
    }


def test_the_owners_setting_gives_the_route_and_a_launch_ruling_changes_it_for_one_story():
    inp = inputs(
        stories={"WEB-1": {}, "WEB-2": {}}, rulings=[("launch", "WEB-2", "manual")]
    )
    plan = writeplan.build(inp)
    assert {r["launch"] for r in plan.rows if r["story key"] == "WEB-1"} == {
        "watcher"
    } and {r["launch"] for r in plan.rows if r["story key"] == "WEB-2"} == {"manual"}
    inp = inputs()
    inp.cfg["people"][0]["launch"] = "manual"
    assert {r["launch"] for r in writeplan.build(inp).rows} == {"manual"}
    inp.rulings.append(
        {
            "id": "R9",
            "kind": "launch",
            "key": "WEB-1",
            "value": "watcher",
            "reason": "r",
            "source": "s",
            "by": "kim",
        }
    )
    assert {r["launch"] for r in writeplan.build(inp).rows} == {"watcher"}


@pytest.mark.parametrize(
    "kw", [{"watched": False}, {"ready": False}, {"release": False}]
)
def test_a_repository_that_is_not_watched_or_not_watcher_ready_forces_manual_whatever_a_ruling_says(
    kw,
):
    launches, kinds = routes(rulings=[("launch", "WEB-1", "watcher")], **kw)
    assert launches == {"manual"} and not kinds & {
        "trigger-label",
        "pipeline",
        "status",
        "approved",
    }


def test_the_81st_trigger_labelled_story_of_one_owner_is_deferred_and_becomes_manual():
    stories = {f"WEB-{i}": {} for i in range(1, 4)}
    plan = plan_of(
        stories=stories, counts={"lou": 78}
    )  # 78 open now: two more fit, the third is the 81st
    assert plan.deferred == ["WEB-3"]
    assert {r["launch"] for r in plan.rows if r["story key"] == "WEB-3"} == {
        "manual"
    } and "trigger-label" not in kinds_of(plan, "WEB-3")
    assert "trigger-label" in kinds_of(plan, "WEB-1") and "trigger-label" in kinds_of(
        plan, "WEB-2"
    )
    assert not plan_of(stories=stories, counts={"lou": 77}).deferred


def test_a_story_that_already_carries_the_label_is_not_deferred_by_the_cap():
    plan = plan_of(
        stories={"WEB-1": {"labels": LABEL}, "WEB-2": {}}, counts={"lou": 80}
    )
    assert plan.deferred == ["WEB-2"] and "trigger-label" in kinds_of(plan, "WEB-1")


def test_the_cap_counts_each_owner_alone():
    inp = inputs(stories={"WEB-1": {}, "WEB-2": {}})
    inp.stories["WEB-2"]["owner"] = "kim"
    inp.owner_counts = {"lou": 80}
    assert writeplan.build(inp).deferred == ["WEB-1"]


# ---------------------------------------------------------------- no approved row
@pytest.mark.parametrize(
    "live,why",
    [
        ({"approver_rule": "no"}, "approver rule is no"),
        ({"approver_rule": "unknown"}, "approver rule is unknown"),
        ({"approver_rule": ""}, "approver rule is unknown"),
        ({"open_blockers": "WEB-9"}, "waits for WEB-9"),
        ({"blocker_read": "unknown"}, "blocker check that could not run"),
        ({"hard_prereqs": "WEB-9:open,WEB-8:closed"}, "waits for WEB-9"),
    ],
)
def test_a_story_with_one_of_these_conditions_gets_no_approved_row_and_is_listed(
    live, why
):
    plan = plan_of(stories={"WEB-1": live})
    assert "approved" not in kinds_of(plan) and any(
        why in line for line in plan.start_left
    )
    assert {"trigger-label", "pipeline", "status"} <= set(
        kinds_of(plan)
    )  # every other piece is still planned


def test_a_writer_owned_story_gets_no_approved_row():
    inp = inputs()
    inp.stories["WEB-1"]["owner"] = "kim"
    plan = writeplan.build(inp)
    assert "approved" not in kinds_of(plan) and any(
        "owner is the writer" in line for line in plan.start_left
    )


def test_a_closed_prerequisite_does_not_hold_approved_back():
    assert "approved" in kinds_of(
        plan_of(stories={"WEB-1": {"hard_prereqs": "WEB-8:closed"}})
    )


def test_an_after_dependency_story_with_an_open_prerequisite_waits_and_one_with_a_closed_prerequisite_does_not():
    inp = inputs(stories={"WEB-1": {"hard_prereqs": "WEB-9:open"}})
    inp.selection_rows["WEB-1"]["reason"] = "after-dependency"
    assert "approved" not in kinds_of(writeplan.build(inp))
    inp = inputs(stories={"WEB-1": {"hard_prereqs": "WEB-9:closed"}})
    inp.selection_rows["WEB-1"]["reason"] = "after-dependency"
    assert "approved" in kinds_of(writeplan.build(inp))


def test_every_story_with_no_left_over_condition_gets_one_approved_row_that_requires_all_its_other_rows():
    plan = plan_of(stories={"WEB-1": {}, "WEB-2": {}})
    for key in ("WEB-1", "WEB-2"):
        row = piece_row(plan, key, "approved")
        assert (
            row["desired"] == "Yes"
            and row["order"] == "8"
            and row["observed before"] == ""
        )
        assert set(row["requires"].split(",")) == {
            r["action id"]
            for r in plan.rows
            if r["story key"] == key and r["kind"] != "approved"
        }
    assert len({r["action id"] for r in plan.rows}) == len(
        plan.rows
    )  # every action has its own id


def test_the_plan_is_the_same_on_a_second_build_and_the_ids_follow_the_generation():
    a, b = plan_of(), plan_of()
    assert a.rows == b.rows and a.start_left == b.start_left
    other = inputs()
    other.generation = 2
    assert {r["action id"] for r in writeplan.build(other).rows}.isdisjoint(
        {r["action id"] for r in a.rows}
    )


# ================================================================ the writes: the order of section 11.1 and the guard of `approved`, as the journal and the write calls show them
RELEASE_ORDER = [
    "board-add",
    "iteration",
    "assignee-remove",
    "assignee-add",
    "trigger-label",
    "pipeline",
    "status",
    "approved",
]
WATCHER_CALLS = (
    "F_pipe",
    "F_status",
)  # the Pipeline and Status edits of a story, besides its label and approved calls


def order_of(run, key):
    """The kinds of one story in the order their rows settled in the journal (the intent rows left out)."""
    return [
        r["kind"]
        for r in rows_of(run)
        if r["story key"] == key and r["state"] != "intent"
    ]


def plan_kinds(run, key):
    return {
        r["kind"] for r in tables.read(run.p("apply-plan.tsv")) if r["story key"] == key
    }


def why_of(run, key, kind):
    """The detail of the last journal row of one story's piece."""
    return [
        r["detail"] for r in rows_of(run) if r["story key"] == key and r["kind"] == kind
    ][-1]


def no_approved_call(run, number):
    return not [
        c
        for c in shapes(run.world)
        if c == ("POST", f"repos/sample-org/web/issues/{number}/issue-field-values")
    ]


# ---------------------------------------------------------------- the order in the journal
def test_the_journal_shows_every_story_in_the_order_of_the_release_with_approved_last(
    apply_planned, capsys
):
    go(capsys, apply_planned)
    expected = [k for k in RELEASE_ORDER if k != "assignee-remove"]
    assert order_of(apply_planned, "WEB-12") == expected
    assert order_of(apply_planned, "WEB-13") == expected
    assert shapes(apply_planned.world) == CLEAN


@pytest.mark.parametrize(
    "apply_world", [{"assignees": ["lou-sample", "max-sample"]}], indirect=True
)
def test_a_ruled_removal_stands_between_the_iteration_and_the_owners_add(
    apply_world, apply_planned, capsys
):
    add_ruling(apply_planned, "assignee-remove", "WEB-12", "max-sample", "R9")
    replan(apply_planned, capsys)
    go(capsys, apply_planned)
    assert order_of(apply_planned, "WEB-12") == RELEASE_ORDER
    assert final_of(apply_planned, "WEB-12", "approved") == "verified"


def test_approved_is_journaled_only_after_every_other_row_of_its_story_is_settled(
    apply_planned, capsys
):
    go(capsys, apply_planned)
    rows = rows_of(apply_planned)
    for key in ("WEB-12", "WEB-13"):
        mine = [r for r in rows if r["story key"] == key]
        start = min(int(r["seq"]) for r in mine if r["kind"] == "approved")
        others = [r for r in mine if r["kind"] != "approved"]
        assert others and all(int(r["seq"]) < start for r in others)
        final = {r["action id"]: r["state"] for r in mine if r["state"] != "intent"}
        assert {s for a, s in final.items()} <= {"verified", "already-correct"}


@pytest.mark.parametrize("apply_world", [{"iteration": "Iteration 3"}], indirect=True)
def test_a_left_alone_row_that_blocks_nothing_does_not_hold_approved_back(
    apply_world, apply_planned, capsys
):
    go(capsys, apply_planned)
    assert final_of(apply_planned, "WEB-12", "iteration") == "left-alone"
    assert final_of(apply_planned, "WEB-12", "approved") == "verified"
    assert APPROVED12 in shapes(apply_planned.world)
    assert not [
        c for c in shapes(apply_planned.world) if c[:3] == ("item-edit", E12, "F_iter")
    ]  # the set Iteration is not written over


# ---------------------------------------------------------------- never on an issue that is approved, or whose approval cannot be read
@pytest.mark.parametrize(
    "approval", [APPROVED_YES, None], ids=["already-approved", "unreadable"]
)
def test_an_issue_that_is_approved_or_whose_approval_cannot_be_read_gets_no_label_pipeline_status_or_approved(
    apply_planned, capsys, approval
):
    issue12 = web_issue(apply_planned.world, 12)
    if approval is None:
        del issue12["issue_field_values"]
    else:
        issue12["issue_field_values"] = approval
    replan(apply_planned, capsys)
    assert plan_kinds(apply_planned, "WEB-12").isdisjoint(
        {"trigger-label", "pipeline", "status", "approved"}
    )
    go(capsys, apply_planned)
    assert journal_kinds(apply_planned, "WEB-12") == plan_kinds(apply_planned, "WEB-12")
    assert journal_kinds(apply_planned, "WEB-12").isdisjoint(
        {"trigger-label", "pipeline", "status", "approved"}
    )  # the journal itself holds no row of these
    assert shapes(apply_planned.world) == without(
        LABELS12,
        ("item-edit", E12, "F_pipe", "P_tree"),
        ("item-edit", E12, "F_status", "S_ready"),
        APPROVED12,
    )  # the other story is written whole


# ---------------------------------------------------------------- a row that did not settle holds approved back
@pytest.mark.parametrize("piece", ["iteration", "trigger-label", "pipeline", "status"])
def test_a_failed_earlier_row_holds_approved_back_and_nothing_writes_it(
    apply_planned, capsys, piece
):
    apply_planned.hub.mode[piece] = "error"
    go(capsys, apply_planned, code=1)
    for key, number in (("WEB-12", 12), ("WEB-13", 13)):
        assert final_of(apply_planned, key, piece) == "failed"
        assert final_of(apply_planned, key, "approved") == "failed"
        assert "requires" in why_of(apply_planned, key, "approved")
        assert no_approved_call(apply_planned, number)


@pytest.mark.parametrize(
    "apply_world,field,planned_word,changed,kind",
    [
        (
            {"nodes": [single("Pipeline", "Worktree")]},
            "Pipeline",
            "Worktree",
            "Full",
            "pipeline",
        ),
        (
            {"nodes": [single("Status", "Ready")]},
            "Status",
            "Ready",
            "Research",
            "status",
        ),
    ],
    indirect=["apply_world"],
)
def test_a_piece_that_was_at_its_value_when_planned_and_changed_before_apply_is_drift_and_holds_approved_back(
    apply_world, apply_planned, capsys, field, planned_word, changed, kind
):
    row = next(
        r
        for r in tables.read(apply_planned.p("apply-plan.tsv"))
        if r["story key"] == "WEB-12" and r["kind"] == kind
    )
    assert row["observed before"] == row["desired"] == planned_word
    set_single(apply_planned.world, 12, field, changed)
    go(capsys, apply_planned, code=1)
    assert final_of(apply_planned, "WEB-12", kind) == "drift"
    assert final_of(apply_planned, "WEB-12", "approved") == "failed"
    assert no_approved_call(apply_planned, 12)
    assert (
        not [  # the changed value is never written over
            c
            for c in shapes(apply_planned.world)
            if c[:2] == ("item-edit", E12)
            and c[2] == {"pipeline": "F_pipe", "status": "F_status"}[kind]
        ]
    )
    assert final_of(apply_planned, "WEB-13", "approved") == "verified"


# ---------------------------------------------------------------- the stories that get no approved row
@pytest.mark.parametrize("rule", ["no", "unknown"])
def test_a_repository_whose_approver_rule_is_not_yes_gets_every_piece_but_approved(
    apply_planned, capsys, rule
):
    facts = json.loads(apply_planned.p("facts.json").read_text())
    facts["repositories"]["WEB"]["approver_rule"] = rule
    apply_planned.p("facts.json").write_text(json.dumps(facts))
    replan(apply_planned, capsys)
    for key in ("WEB-12", "WEB-13"):
        assert "approved" not in plan_kinds(apply_planned, key)
        assert {"trigger-label", "pipeline", "status"} <= plan_kinds(apply_planned, key)
    go(capsys, apply_planned)
    assert shapes(apply_planned.world) == without(APPROVED12, APPROVED13)
    for key in ("WEB-12", "WEB-13"):
        mine = states_of(apply_planned, key)
        assert "approved" not in journal_kinds(apply_planned, key)
        assert {mine[k] for k in ("trigger-label", "pipeline", "status")} == {
            "verified"
        }


def test_a_story_the_writer_owns_gets_no_approved_row_and_the_other_story_does(
    apply_planned, capsys
):
    cfg = json.loads(apply_planned.p("config.lock.json").read_text())
    mapfile = apply_planned.p("plan", "map.json")
    data = json.loads(mapfile.read_text())
    data["stories"]["WEB-13"]["owner"] = cfg["writer"]
    mapfile.write_text(json.dumps(data))
    replan(apply_planned, capsys)
    assert "approved" not in plan_kinds(apply_planned, "WEB-13")
    go(capsys, apply_planned)
    assert no_approved_call(apply_planned, 13) and not no_approved_call(
        apply_planned, 12
    )
    assert "approved" not in journal_kinds(apply_planned, "WEB-13")
    assert final_of(apply_planned, "WEB-12", "approved") == "verified"


@pytest.mark.parametrize(
    "apply_world",
    [
        {
            "blocked": [
                {
                    "number": 9,
                    "state": "open",
                    "repository_url": "https://api.github.com/repos/sample-org/web",
                }
            ]
        }
    ],
    indirect=True,
)
def test_an_open_blocker_at_planning_gives_no_approved_row_and_the_run_exits_0(
    apply_world, apply_planned, capsys
):
    assert "approved" not in plan_kinds(apply_planned, "WEB-12")
    go(capsys, apply_planned)
    assert "approved" not in journal_kinds(apply_planned, "WEB-12")
    assert final_of(apply_planned, "WEB-13", "approved") == "verified"
    assert shapes(apply_planned.world) == without(APPROVED12)


@pytest.mark.parametrize("apply_world", [{"blocked": None}], indirect=True)
def test_a_blocker_read_that_failed_at_planning_gives_no_approved_row(
    apply_world, apply_planned, capsys
):
    assert "approved" not in plan_kinds(apply_planned, "WEB-12")
    go(capsys, apply_planned)
    assert no_approved_call(apply_planned, 12) and not no_approved_call(
        apply_planned, 13
    )
    assert "approved" not in journal_kinds(apply_planned, "WEB-12")


@pytest.mark.parametrize(
    "blockers,reason",
    [
        (
            [
                {
                    "number": 9,
                    "state": "open",
                    "repository_url": "https://api.github.com/repos/sample-org/web",
                }
            ],
            "(f) the issue has an open blocker",
        ),
        (None, "(f) the blocker read did not succeed"),
    ],
    ids=["open-blocker", "failed-read"],
)
def test_a_blocker_that_appears_after_planning_makes_the_guard_refuse_and_no_call_is_made(
    apply_planned, capsys, blockers, reason
):
    apply_planned.world.blocked[(WEB_ISSUES, 12)] = blockers
    go(capsys, apply_planned, code=1)
    assert final_of(apply_planned, "WEB-12", "approved") == "failed"
    assert reason in why_of(apply_planned, "WEB-12", "approved")
    assert no_approved_call(apply_planned, 12)
    assert final_of(apply_planned, "WEB-13", "approved") == "verified"


def test_an_open_hard_prerequisite_that_appears_after_planning_makes_the_guard_refuse_and_a_closed_one_does_not(
    apply_planned, capsys
):
    write_cards(apply_planned, "WEB-123")  # WEB-13 now needs WEB-123, which is open
    go(capsys, apply_planned, code=1)
    assert final_of(apply_planned, "WEB-13", "approved") == "failed"
    assert "(f) a hard prerequisite is open: WEB-123" in why_of(
        apply_planned, "WEB-13", "approved"
    )
    assert no_approved_call(apply_planned, 13) and not no_approved_call(
        apply_planned, 12
    )


def test_an_open_hard_prerequisite_at_planning_gives_no_approved_row_and_the_run_exits_0(
    apply_planned, capsys
):
    write_cards(
        apply_planned, "WEB-123"
    )  # WEB-13 needs WEB-123, which is open, before the plan is made
    replan(apply_planned, capsys)
    assert "approved" not in plan_kinds(apply_planned, "WEB-13")
    assert "approved" in plan_kinds(apply_planned, "WEB-12")
    go(capsys, apply_planned)
    assert "approved" not in journal_kinds(apply_planned, "WEB-13")
    assert no_approved_call(apply_planned, 13)
    assert final_of(apply_planned, "WEB-12", "approved") == "verified"
    assert shapes(apply_planned.world) == without(APPROVED13)


def test_a_closed_hard_prerequisite_does_not_hold_approved_back(apply_planned, capsys):
    write_cards(apply_planned, "WEB-123")
    next(i for i in apply_planned.world.issues[WEB_ISSUES] if i["number"] == 123)[
        "state"
    ] = "closed"
    go(capsys, apply_planned)
    assert final_of(apply_planned, "WEB-13", "approved") == "verified"
    assert shapes(apply_planned.world) == CLEAN


# ---------------------------------------------------------------- the assignees must be exactly the owner
@pytest.mark.parametrize(
    "apply_world", [{"assignees": ["lou-sample", "max-sample"]}], indirect=True
)
def test_an_assignee_set_that_is_not_exactly_the_owner_at_planning_gives_no_approved_row(
    apply_world, apply_planned, capsys
):
    assert "approved" not in plan_kinds(apply_planned, "WEB-12")
    go(capsys, apply_planned)
    assert no_approved_call(apply_planned, 12) and not no_approved_call(
        apply_planned, 13
    )
    assert "approved" not in journal_kinds(apply_planned, "WEB-12")
    assert final_of(apply_planned, "WEB-12", "assignee-add") == "left-alone"
    assert final_of(apply_planned, "WEB-13", "approved") == "verified"
    assert (
        not [  # nobody is removed and nobody is added to WEB-12 without a ruling
            c
            for c in shapes(apply_planned.world)
            if c[1:2] and "issues/12/assignees" in str(c)
        ]
    )


def test_a_second_assignee_that_appears_after_planning_is_drift_and_holds_approved_back(
    apply_planned, capsys
):
    web_issue(apply_planned.world, 12)["assignees"].append({"login": "max-sample"})
    go(capsys, apply_planned, code=1)
    assert final_of(apply_planned, "WEB-12", "assignee-add") == "drift"
    assert final_of(apply_planned, "WEB-12", "approved") == "failed"
    assert "requires" in why_of(apply_planned, "WEB-12", "approved")
    assert no_approved_call(apply_planned, 12)
    assert not [
        c for c in shapes(apply_planned.world) if "issues/12/assignees" in str(c)
    ]
    assert final_of(apply_planned, "WEB-13", "approved") == "verified"


# ---------------------------------------------------------------- the cap of 80 trigger-labelled stories per owner
@pytest.mark.parametrize("apply_world", [{"labelled": 79}], indirect=True)
def test_the_81st_trigger_labelled_story_of_one_owner_gets_no_label_and_no_watcher_piece(
    apply_world, apply_planned, capsys
):
    assert {
        r["launch"]
        for r in tables.read(apply_planned.p("apply-plan.tsv"))
        if r["story key"] == "WEB-13"
    } == {"manual"}
    assert plan_kinds(apply_planned, "WEB-13").isdisjoint(
        {"trigger-label", "pipeline", "status", "approved"}
    )
    go(capsys, apply_planned)
    assert journal_kinds(apply_planned, "WEB-13") == {
        "board-add",
        "iteration",
        "assignee-add",
    }  # no label, Pipeline, Status or approved row in the journal
    assert final_of(apply_planned, "WEB-12", "trigger-label") == "verified"
    assert final_of(apply_planned, "WEB-12", "approved") == "verified"
    assert LABELS13 not in shapes(apply_planned.world) and no_approved_call(
        apply_planned, 13
    )
    assert LABELS12 in shapes(apply_planned.world) and not no_approved_call(
        apply_planned, 12
    )
    assert not [
        c
        for c in shapes(apply_planned.world)
        if c[:2] == ("item-edit", E13) and c[2] in WATCHER_CALLS
    ]


# ---------------------------------------------------------------- the clock of GitHub and the label's second
def test_a_label_in_the_second_of_githubs_clock_makes_apply_wait_and_then_write_approved_once(
    apply_planned, capsys
):
    hub, reads = apply_planned.hub, {}
    real = hub.handle

    def timed(args):
        if args[:2] == ["api", "-i"]:
            reads[args[2]] = reads.get(args[2], 0) + 1
            hub.CLOCK = (
                "Sat, 12 Dec 2026 05:59:00 GMT" if reads[args[2]] == 1 else Hub.CLOCK
            )  # the first answer is in the second of the label's event
        return real(args)

    hub.handle = timed
    go(capsys, apply_planned)
    assert sorted(reads.values()) == [
        2,
        2,
    ]  # one wait for each story, then the next second
    assert shapes(apply_planned.world) == CLEAN
    assert [c for c in shapes(apply_planned.world) if c == APPROVED12] == [APPROVED12]
    assert {final_of(apply_planned, k, "approved") for k in ("WEB-12", "WEB-13")} == {
        "verified"
    }


def test_a_clock_that_never_leaves_the_second_of_the_label_refuses_approved_after_the_waits(
    apply_planned, capsys
):
    apply_planned.hub.CLOCK = "Sat, 12 Dec 2026 05:59:00 GMT"
    go(capsys, apply_planned, code=1)
    for key, number in (("WEB-12", 12), ("WEB-13", 13)):
        assert final_of(apply_planned, key, "approved") == "failed"
        assert "(b) less than a whole second" in why_of(apply_planned, key, "approved")
        assert no_approved_call(apply_planned, number)


# ---------------------------------------------------------------- the word None
def test_none_is_never_written_by_any_call_of_a_whole_run(apply_planned, capsys):
    go(capsys, apply_planned)
    text = json.dumps([c for c in apply_planned.world.calls])
    assert "P_none" not in text and '"None"' not in text
    assert all(
        "None" not in " ".join(str(x) for x in c) for c in shapes(apply_planned.world)
    )
    assert {r["state"] for r in rows_of(apply_planned)} <= {
        "intent",
        "verified",
        "already-correct",
    }  # nothing went wrong that a refused `None` could hide
