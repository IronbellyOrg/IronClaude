"""plan-writes, the rule cases of the release order (design 7.1): the Pipeline level rules and their closed reasons, the Status words, the launch
route and the trigger-label cap, and the conditions under which a story gets no `approved` row."""

import pytest
from lib import writeplan  # noqa: E402

from .test_never_overwrite import (  # noqa: E402
    LABEL,
    inputs,
    kinds_of,
    piece_row,
    plan_of,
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
