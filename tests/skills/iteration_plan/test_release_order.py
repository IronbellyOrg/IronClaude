# ruff: noqa: F811
"""plan-writes, the rule cases of the release order: the Pipeline level rules and their closed reasons, the Status words, the
launch route and the trigger-label cap, the conditions under which a story gets no `approved` row, and the order and guard of
the writes (`Approved` last)."""

import json

import pytest
from lib import tables, writeplan  # noqa: E402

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
    detail_of,
    final_of,
    go,
    replan,
    rows_of,
    shapes,
    web_issue,
    without,
    write_cards,
)
from .test_never_overwrite import (  # noqa: E402
    LABEL,
    inputs,
    kinds_of,
    logged_kinds,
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
GATE_HOLD, BIG = (
    {"gate": "hold: x", "architecture-change": "large"},
    {"kind": "enhancement"},
)
LEVELS = [  # (cards, live row, rulings) -> (level, reason)
    ({**GATE_HOLD}, {}, [("pipeline", "WEB-1", "Full")], ("Full", "pipeline-ruling")),
    (
        {},
        {},
        [("pipeline", "WEB-1", "Full Submit")],
        ("Full Submit", "pipeline-ruling"),
    ),
    ({"gate": "permission: x"}, {}, [], ("Worktree", "needs-plan-approval")),
    ({"gate": "spend: x"}, {}, [], ("Worktree", "needs-plan-approval")),
    ({"architecture-change": "moderate"}, {}, [], ("Worktree", "needs-plan-approval")),
    ({"gate": "none", "architecture-change": "none"}, {}, [], ("Full", "bug")),
    ({"kind": ""}, {}, [], ("Worktree", "facts-unreadable")),
    ({"kind": "enhancement", "size": ""}, {}, [], ("Worktree", "facts-unreadable")),
    ({}, {"complexity": "unknown"}, [], ("Worktree", "facts-unreadable")),
    ({"kind": "bug-fix", "size": "XL"}, {"complexity": "Complex"}, [], ("Full", "bug")),
    ({**BIG}, {"complexity": "Complex"}, [], ("Worktree", "complex-or-large-feature")),
    ({**BIG, "size": "L"}, {}, [], ("Worktree", "complex-or-large-feature")),
    ({**BIG}, {}, [], ("Full", "feature")),
    ({"kind": "docs", "size": "M"}, {"complexity": "Medium"}, [], ("Full", "feature")),
    ({"kind": "chore"}, {"complexity": "Simple"}, [], ("Full", "feature")),
]


@pytest.mark.parametrize("cards,live,rulings,expected", LEVELS)
def test_the_pipeline_level_follows_the_first_matching_rule(
    cards, live, rulings, expected
):
    assert level_of(cards, live, rulings) == expected


# ---------------------------------------------------------------- the Status
def test_the_status_word_is_the_configs_or_a_rulings_and_backlog_gets_no_approved_row():
    assert piece_row(plan_of(), "WEB-1", "status")["desired"] == "Ready"
    plan = plan_of(rulings=[("release-status", "WEB-1", "plan")])
    assert piece_row(plan, "WEB-1", "status")["desired"] == "Plan"
    assert set(writeplan.RELEASE["status_words"]).isdisjoint(
        writeplan.RELEASE["refused_status_words"]
    )
    plan = plan_of(rulings=[("release-status", "WEB-1", "backlog")])
    assert "approved" not in kinds_of(plan) and {r["launch"] for r in plan.rows} == {
        "watcher"
    }
    assert any("planned Status is backlog" in line for line in plan.start_left)


# ---------------------------------------------------------------- the launch route and the cap
WATCHER_KINDS = {
    "board-add",
    "iteration",
    "assignee-add",
    "trigger-label",
    "pipeline",
    "status",
    "approved",
}


def routes(**kw):
    plan = plan_of(**kw)
    return {r["launch"] for r in plan.rows}, set(kinds_of(plan))


def test_a_watcher_story_gets_every_piece_and_a_manual_story_only_board_iteration_and_assignee():
    assert routes() == ({"watcher"}, WATCHER_KINDS)
    assert routes(rulings=[("launch", "WEB-1", "manual")]) == (
        {"manual"},
        {"board-add", "iteration", "assignee-add"},
    )


def test_the_81st_trigger_labelled_story_of_one_owner_is_deferred_and_the_cap_counts_each_owner_alone():
    stories = {f"WEB-{i}": {} for i in range(1, 4)}
    plan = plan_of(
        stories=stories, counts={"lou": 78}
    )  # 78 open now: two more fit, the third is the 81st
    assert plan.deferred == ["WEB-3"] and {
        r["launch"] for r in plan.rows if r["story key"] == "WEB-3"
    } == {"manual"}
    assert "trigger-label" not in kinds_of(
        plan, "WEB-3"
    ) and "trigger-label" in kinds_of(plan, "WEB-2")
    assert not plan_of(stories=stories, counts={"lou": 77}).deferred
    assert plan_of(
        stories={"WEB-1": {"labels": LABEL}, "WEB-2": {}}, counts={"lou": 80}
    ).deferred == ["WEB-2"]
    inp = inputs(stories={"WEB-1": {}, "WEB-2": {}})
    inp.stories["WEB-2"]["owner"], inp.owner_counts = "kim", {"lou": 80}
    assert writeplan.build(inp).deferred == ["WEB-1"]


# ---------------------------------------------------------------- no approved row
def test_a_card_with_an_owner_hold_gets_no_approved_row_and_a_permission_gate_still_does():
    held = plan_of(cards={"WEB-1": {"gate": "hold: wait for the owner"}})
    assert "approved" not in kinds_of(held) and any(
        "owner hold" in line for line in held.start_left
    )
    assert "approved" in kinds_of(plan_of(cards={"WEB-1": {"gate": "permission: x"}}))


@pytest.mark.parametrize(
    "live,why",
    [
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


def test_every_free_story_gets_one_approved_row_that_requires_all_its_other_rows_and_the_plan_is_stable():
    plan = plan_of(stories={"WEB-1": {}, "WEB-2": {}})
    for key in ("WEB-1", "WEB-2"):
        row = piece_row(plan, key, "approved")
        assert (
            row["desired"] == "Yes"
            and row["order"] == "8"
            and row["observed before"] == ""
        )
        others = {
            r["action id"]
            for r in plan.rows
            if r["story key"] == key and r["kind"] != "approved"
        }
        assert set(row["requires"].split(",")) == others
    assert len({r["action id"] for r in plan.rows}) == len(
        plan.rows
    )  # every action has its own id
    again = plan_of(stories={"WEB-1": {}, "WEB-2": {}})
    assert again.rows == plan.rows and again.start_left == plan.start_left


# ================================================================ the writes: the order of the release and the guard of `approved`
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


def order_of(run, key):
    """The kinds of one story in the order their rows were logged."""
    return [r["kind"] for r in rows_of(run) if r["story key"] == key]


def plan_kinds(run, key):
    return {
        r["kind"] for r in tables.read(run.p("apply-plan.tsv")) if r["story key"] == key
    }


def no_approved_call(run, number):
    return (
        "POST",
        f"repos/sample-org/web/issues/{number}/issue-field-values",
    ) not in shapes(run.world)


def test_every_story_is_logged_in_the_order_of_the_release_with_approved_last(
    apply_planned, capsys
):
    go(capsys, apply_planned)
    expected = [k for k in RELEASE_ORDER if k != "assignee-remove"]
    assert (
        order_of(apply_planned, "WEB-12")
        == order_of(apply_planned, "WEB-13")
        == expected
    )
    assert shapes(apply_planned.world) == CLEAN


@pytest.mark.parametrize("piece", ["iteration", "trigger-label", "pipeline", "status"])
def test_a_failed_earlier_row_holds_approved_back_and_nothing_writes_it(
    apply_planned, capsys, piece
):
    apply_planned.hub.mode[piece] = "error"
    go(capsys, apply_planned, code=1)
    for key, number in (("WEB-12", 12), ("WEB-13", 13)):
        assert (
            final_of(apply_planned, key, piece)
            == final_of(apply_planned, key, "approved")
            == "failed"
        )
        assert "requires" in detail_of(
            apply_planned, key, "approved"
        ) and no_approved_call(apply_planned, number)


BLOCKER = {
    "number": 9,
    "state": "open",
    "repository_url": "https://api.github.com/repos/sample-org/web",
}


@pytest.mark.parametrize(
    "apply_world",
    [{"blocked": [BLOCKER]}, {"blocked": None}],
    indirect=True,
    ids=["open-blocker", "failed-read"],
)
def test_a_blocker_or_a_failed_blocker_read_at_planning_gives_no_approved_row_and_the_run_exits_0(
    apply_world, apply_planned, capsys
):
    assert "approved" not in plan_kinds(apply_planned, "WEB-12")
    go(capsys, apply_planned)
    assert "approved" not in logged_kinds(apply_planned, "WEB-12") and no_approved_call(
        apply_planned, 12
    )
    assert final_of(apply_planned, "WEB-13", "approved") == "written" and shapes(
        apply_planned.world
    ) == without(APPROVED12)


@pytest.mark.parametrize(
    "blockers,reason",
    [
        ([BLOCKER], "(f) the issue has an open blocker"),
        (None, "(f) the blocker read did not succeed"),
    ],
    ids=["open-blocker", "failed-read"],
)
def test_a_blocker_that_appears_after_planning_makes_the_guard_refuse_and_no_call_is_made(
    apply_planned, capsys, blockers, reason
):
    apply_planned.world.blocked[(WEB_ISSUES, 12)] = blockers
    go(capsys, apply_planned, code=1)
    assert final_of(
        apply_planned, "WEB-12", "approved"
    ) == "failed" and reason in detail_of(apply_planned, "WEB-12", "approved")
    assert (
        no_approved_call(apply_planned, 12)
        and final_of(apply_planned, "WEB-13", "approved") == "written"
    )


# ---------------------------------------------------------------- the clock of GitHub and the label's second


def test_none_is_never_written_by_any_call_of_a_whole_run(apply_planned, capsys):
    go(capsys, apply_planned)
    assert "P_none" not in json.dumps(apply_planned.world.calls)
    assert {r["outcome"] for r in rows_of(apply_planned)} <= {
        "written",
        "already-correct",
    }
