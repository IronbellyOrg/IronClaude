# ruff: noqa: F811
"""plan-writes, the planning cases of the never-overwrite rule (design 7.1, D27): a piece not set yet is planned, a piece at the planned value
is read again, a piece set to another value is left alone, and the skill never plans a write over a set value."""

import json
import types

import iterplan  # noqa: E402
import pytest
from lib import brief, state, tables, writeplan  # noqa: E402
from lib import rulings as rulings_mod  # noqa: E402
from lib.live import NO_ITERATION, NOT_ON_BOARD  # noqa: E402

from .snapworld import single  # noqa: E402
from .test_apply import (  # noqa: E402,F401
    APPROVED12,
    E12,
    E13,
    LABELS12,
    LABELS13,
    add_ruling,
    apply_box,
    apply_planned,
    apply_world,
    final_of,
    go,
    iteration_edits,
    logins,
    make_move,
    rows_of,
    set_iteration,
    shapes,
    states_of,
    verb,
    web_issue,
)
from .test_ongoing_live import live_box, run_live, world, write_cards  # noqa: E402,F401

LABEL = "issue-watch:trigger"


def people():
    base = {
        "status": "active",
        "access": {"WEB": "write"},
        "capabilities": [],
        "load": "normal",
        "share": 1,
        "launch": "watcher",
        "role": "member",
    }
    return [
        {**base, "id": "lou", "name": "Lou Sample", "login": "lou-sample"},
        {
            **base,
            "id": "kim",
            "name": "Kim Sample",
            "login": "kim-sample",
            "role": "approver",
        },
        {
            **base,
            "id": "old",
            "name": "Old Sample",
            "login": "old-sample",
            "status": "leaving",
            "launch": "manual",
        },
    ]


def live_row(key, **changes):
    row = {
        "key": key,
        "state": "open",
        "assignees": "",
        "board_value": NOT_ON_BOARD,
        "labels": "",
        "watcher": "yes",
        "pipeline": "",
        "status": "",
        "approved": "",
        "approver_rule": "yes",
        "complexity": "",
        "trigger_labeled_at": "",
        "open_blockers": "",
        "blocker_read": "ok",
        "hard_prereqs": "",
    }
    return {**row, **changes}


def inputs(
    stories=None,
    rulings=(),
    counts=None,
    cards=None,
    release=True,
    watched=True,
    ready=True,
    moved=None,
    **cfg_changes,
):
    """A write-plan input with one watcher story, WEB-1, owned by lou; `stories` maps a key to live-row changes.

    `moved` maps a key that is not in the plan (a `move` ruling took it out) to live-row changes: the live read holds it, the map does not."""
    stories = stories or {"WEB-1": {}}
    cfg = {
        "people": people(),
        "iteration_field": "Iteration",
        "writes": {},
        "repositories": [{"key": "WEB", "repo": "sample-org/web", "in_scope": True}],
        "release": (
            {
                "trigger_label": LABEL,
                "status_field": "Status",
                "status_word": "ready",
                "pipeline_field": "Pipeline",
                "approved_field": "Approved",
                "approved_option": "Yes",
            }
            if release
            else None
        ),
        **cfg_changes,
    }
    facts = {
        "writer": {"person": "kim"},
        "people_access": {},
        "project_write": "unknown",
        "repositories": {
            "WEB": {"watched": watched, "watcher_ready": ready, "approver_rule": "yes"}
        },
    }
    live = {k: live_row(k, **ch) for k, ch in {**stories, **(moved or {})}.items()}
    return writeplan.Inputs(
        cfg=cfg,
        facts=facts,
        stories={k: {"owner": "lou", "rank": i} for i, k in enumerate(stories)},
        cards={
            k: {
                "kind": "bug-fix",
                "size": "S",
                "gate": "none",
                "architecture-change": "none",
                **(cards or {}).get(k, {}),
            }
            for k in stories
        },
        rulings=[
            {
                "id": f"R{i}",
                "kind": r[0],
                "key": r[1],
                "value": r[2],
                "reason": "r",
                "source": "s",
                "by": "kim",
            }
            for i, r in enumerate(rulings)
        ],
        live=live,
        owner_counts=counts or {},
        selection_rows={k: {"reason": "ready"} for k in stories},
        generation=1,
        iteration="Iteration 4",
    )


def plan_of(**kw):
    return writeplan.build(inputs(**kw))


def piece_row(plan, key, kind):
    got = [r for r in plan.rows if r["story key"] == key and r["kind"] == kind]
    assert len(got) == 1, (kind, got)
    return got[0]


def kinds_of(plan, key="WEB-1"):
    return [r["kind"] for r in plan.rows if r["story key"] == key]


# ---------------------------------------------------------------- the six pieces: write, re-read, left alone
@pytest.mark.parametrize(
    "live,expected,blocks",
    [
        ({"board_value": NOT_ON_BOARD}, "write", ""),
        ({"board_value": "Iteration 4"}, "re-read", ""),
        ({"board_value": "Iteration 3"}, "re-read", ""),
    ],
)
def test_board_add_is_never_left_alone(live, expected, blocks):
    row = piece_row(plan_of(stories={"WEB-1": live}), "WEB-1", "board-add")
    assert (
        writeplan.classify(row) == expected
        and row["blocks approved"] == blocks
        and row["desired"] == "on the board"
    )


@pytest.mark.parametrize(
    "board,expected,blocks",
    [
        (NOT_ON_BOARD, "write", ""),
        (NO_ITERATION, "write", ""),
        ("Iteration 4", "re-read", ""),
        ("Iteration 3", "left-alone", "no"),
    ],
)
def test_iteration_is_planned_only_when_empty(board, expected, blocks):
    plan = plan_of(stories={"WEB-1": {"board_value": board}})
    row = piece_row(plan, "WEB-1", "iteration")
    assert (
        writeplan.classify(row) == expected
        and row["blocks approved"] == blocks
        and row["desired"] == "Iteration 4"
    )
    assert row["requires"] == piece_row(plan, "WEB-1", "board-add")["action id"]


@pytest.mark.parametrize(
    "assignees,expected,blocks",
    [
        ("", "write", ""),
        ("lou-sample", "re-read", ""),
        ("other-sample", "left-alone", "yes"),
        ("lou-sample,other-sample", "left-alone", "yes"),
    ],
)
def test_the_assignee_is_added_only_when_nobody_is_assigned(
    assignees, expected, blocks
):
    row = piece_row(
        plan_of(stories={"WEB-1": {"assignees": assignees}}), "WEB-1", "assignee-add"
    )
    assert (
        writeplan.classify(row) == expected
        and row["blocks approved"] == blocks
        and row["desired"] == "lou-sample"
    )


@pytest.mark.parametrize(
    "labels,expected", [("", "write"), ("bug", "write"), (f"bug,{LABEL}", "re-read")]
)
def test_the_trigger_label_is_never_left_alone(labels, expected):
    row = piece_row(
        plan_of(stories={"WEB-1": {"labels": labels}}), "WEB-1", "trigger-label"
    )
    assert (
        writeplan.classify(row) == expected
        and row["blocks approved"] == ""
        and row["desired"] == LABEL
    )


@pytest.mark.parametrize(
    "pipeline,expected,blocks",
    [
        ("", "write", ""),
        ("Full", "re-read", ""),
        ("Worktree", "left-alone", "yes"),
        ("None", "left-alone", "yes"),
    ],
)
def test_the_pipeline_is_written_only_when_empty(pipeline, expected, blocks):
    plan = plan_of(
        stories={"WEB-1": {"pipeline": pipeline}}
    )  # a bug: the planned level is Full
    row = piece_row(plan, "WEB-1", "pipeline")
    assert (
        writeplan.classify(row) == expected
        and row["blocks approved"] == blocks
        and row["desired"] == "Full"
    )
    assert ("approved" in kinds_of(plan)) == (
        blocks == ""
    )  # a left-alone Pipeline gives no approved row


@pytest.mark.parametrize(
    "status,expected,blocks",
    [
        ("", "write", ""),
        ("Backlog", "write", ""),
        ("Ready", "re-read", ""),
        ("Spec", "left-alone", "yes"),
        ("Implement", "left-alone", "yes"),
    ],
)
def test_the_status_is_written_only_from_empty_or_backlog(status, expected, blocks):
    plan = plan_of(stories={"WEB-1": {"status": status}})
    row = piece_row(plan, "WEB-1", "status")
    assert (
        writeplan.classify(row) == expected
        and row["blocks approved"] == blocks
        and row["desired"] == "Ready"
    )
    assert ("approved" in kinds_of(plan)) == (blocks == "")


def test_the_pieces_are_ordered_and_each_requires_what_comes_before_it():
    plan = plan_of()
    by = {r["kind"]: r for r in plan.rows}
    assert [
        by[k]["order"]
        for k in (
            "board-add",
            "iteration",
            "assignee-add",
            "trigger-label",
            "pipeline",
            "status",
            "approved",
        )
    ] == ["1", "2", "3", "5", "6", "7", "8"]
    assert (
        by["trigger-label"]["requires"] == by["assignee-add"]["action id"]
        and by["status"]["requires"] == by["pipeline"]["action id"]
    )
    assert set(by["approved"]["requires"].split(",")) == {
        r["action id"] for r in plan.rows if r["kind"] != "approved"
    }


# ---------------------------------------------------------------- already approved, and the rulings that name a set value
@pytest.mark.parametrize("approved", ["Yes", "unknown"])
def test_an_approved_issue_gets_none_of_the_four_watcher_pieces_and_no_re_read_row_for_approved(
    approved,
):
    plan = plan_of(
        stories={
            "WEB-1": {
                "approved": approved,
                "labels": LABEL,
                "pipeline": "Full",
                "status": "Ready",
            }
        }
    )
    assert kinds_of(plan) == ["board-add", "iteration", "assignee-add"]
    assert any("already approved" in line for line in plan.start_left)


def test_a_pipeline_ruling_that_names_the_set_value_makes_it_a_re_read_row():
    live = {"pipeline": "Worktree"}
    assert (
        writeplan.classify(
            piece_row(plan_of(stories={"WEB-1": live}), "WEB-1", "pipeline")
        )
        == "left-alone"
    )
    plan = plan_of(stories={"WEB-1": live}, rulings=[("pipeline", "WEB-1", "Worktree")])
    row = piece_row(plan, "WEB-1", "pipeline")
    assert (
        writeplan.classify(row) == "re-read"
        and row["reason"] == "pipeline-ruling"
        and "approved" in kinds_of(plan)
    )


def test_a_release_status_ruling_that_names_the_set_value_makes_it_a_re_read_row():
    live = {"status": "Spec"}
    assert (
        writeplan.classify(
            piece_row(plan_of(stories={"WEB-1": live}), "WEB-1", "status")
        )
        == "left-alone"
    )
    plan = plan_of(
        stories={"WEB-1": live}, rulings=[("release-status", "WEB-1", "spec")]
    )
    row = piece_row(plan, "WEB-1", "status")
    assert (
        writeplan.classify(row) == "re-read"
        and row["desired"] == "Spec"
        and "approved" in kinds_of(plan)
    )


# ---------------------------------------------------------------- assignees: the leaving person and the ruled removal
def test_a_leaving_persons_story_without_a_ruling_keeps_the_old_login_and_gets_no_approved_row():
    plan = plan_of(stories={"WEB-1": {"assignees": "old-sample"}})
    assert writeplan.classify(
        piece_row(plan, "WEB-1", "assignee-add")
    ) == "left-alone" and "approved" not in kinds_of(plan)
    assert "assignee-remove" not in kinds_of(plan)
    assert any(
        "ruling `assignee-remove` would clear it" in line and "old-sample" in line
        for line in plan.start_left
    )
    assert any(
        "ruling `assignee-remove` would clear it" in line for line in plan.escalations
    )


def test_with_an_assignee_remove_ruling_the_story_gets_the_ruled_removal_then_the_owners_add_and_an_approved_row():
    plan = plan_of(
        stories={"WEB-1": {"assignees": "old-sample"}},
        rulings=[("assignee-remove", "WEB-1", "old-sample")],
    )
    remove, add = (
        piece_row(plan, "WEB-1", "assignee-remove"),
        piece_row(plan, "WEB-1", "assignee-add"),
    )
    assert (
        remove["observed before"] == "old-sample"
        and remove["desired"] == "without old-sample"
        and remove["reason"] == "assignee-remove-ruling"
    )
    assert (
        writeplan.classify(remove) == "write"
    )  # a removal is a write, never a re-read
    assert (
        add["requires"] == remove["action id"]
        and add["observed before"] == ""
        and add["reason"] == "owner-add-after-ruled-removals"
    )
    assert "approved" in kinds_of(plan) and not plan.start_left
    kinds = kinds_of(plan)
    assert kinds.index("assignee-remove") < kinds.index(
        "assignee-add"
    )  # the file lists the removal before the add that requires it


def test_the_removal_comes_before_the_add_whatever_the_action_ids_are(monkeypatch):
    monkeypatch.setattr(
        writeplan,
        "action_id",
        lambda inp, key, kind, desired: "a-0" if kind == "assignee-add" else "a-z",
    )  # a hash order that favours the add
    assert (lambda k: k.index("assignee-remove") < k.index("assignee-add"))(
        kinds_of(
            plan_of(
                stories={"WEB-1": {"assignees": "old-sample"}},
                rulings=[("assignee-remove", "WEB-1", "old-sample")],
            )
        )
    )


def test_two_ruled_removals_are_two_writes_with_their_own_ids_and_the_summary_counts_them_as_writes():
    plan = plan_of(
        stories={"WEB-1": {"assignees": "old-sample,third-sample"}},
        rulings=[
            ("assignee-remove", "WEB-1", "old-sample"),
            ("assignee-remove", "WEB-1", "third-sample"),
        ],
    )
    removes = [r for r in plan.rows if r["kind"] == "assignee-remove"]
    assert (
        len(removes) == 2
        and len({r["action id"] for r in removes}) == 2
        and {writeplan.classify(r) for r in removes} == {"write"}
    )


def test_an_owner_already_assigned_under_another_letter_case_is_a_re_read_row():
    row = piece_row(
        plan_of(stories={"WEB-1": {"assignees": "LOU-Sample"}}), "WEB-1", "assignee-add"
    )
    assert (
        writeplan.classify(row) == "re-read" and row["observed before"] == "lou-sample"
    )
    assert "approved" in kinds_of(
        plan_of(stories={"WEB-1": {"assignees": "LOU-Sample"}})
    )


def test_a_ruled_removal_beside_the_owner_leaves_the_owner_as_a_re_read_row():
    plan = plan_of(
        stories={"WEB-1": {"assignees": "lou-sample,old-sample"}},
        rulings=[("assignee-remove", "WEB-1", "old-sample")],
    )
    assert writeplan.classify(
        piece_row(plan, "WEB-1", "assignee-add")
    ) == "re-read" and "approved" in kinds_of(plan)


def test_a_login_no_ruling_names_blocks_approved_even_when_another_is_ruled():
    plan = plan_of(
        stories={"WEB-1": {"assignees": "old-sample,third-sample"}},
        rulings=[("assignee-remove", "WEB-1", "old-sample")],
    )
    assert writeplan.classify(
        piece_row(plan, "WEB-1", "assignee-add")
    ) == "left-alone" and "approved" not in kinds_of(plan)


def test_a_ruled_removal_that_is_switched_off_removes_nobody_and_keeps_the_login_as_a_blocker():
    plan = plan_of(
        stories={"WEB-1": {"assignees": "old-sample"}},
        rulings=[("assignee-remove", "WEB-1", "old-sample")],
        writes={"assignee-remove": False},
    )
    row = piece_row(plan, "WEB-1", "assignee-add")
    assert (
        "assignee-remove" not in kinds_of(plan)
        and writeplan.classify(row) == "left-alone"
        and row["observed before"] == "old-sample"
    )
    assert "approved" not in kinds_of(plan) and any(
        "old-sample" in line for line in plan.start_left
    )


@pytest.mark.parametrize(
    "assignees,approved",
    [("", False), ("other-sample", False), ("lou-sample", True), ("LOU-Sample", True)],
)
def test_with_the_assignee_write_switched_off_approved_needs_the_owner_already_assigned_alone(
    assignees, approved
):
    plan = plan_of(
        stories={"WEB-1": {"assignees": assignees}}, writes={"assignee-add": False}
    )
    assert (
        "assignee-add" not in kinds_of(plan)
        and ("approved" in kinds_of(plan)) == approved
    )
    assert any(
        "assignee write is switched off" in line for line in plan.start_left
    ) == (not approved)


# ---------------------------------------------------------------- the Iteration: no overwrite, the move ruling included, and the escalations
def test_a_move_ruling_gives_one_iteration_row_over_the_set_value_and_nothing_else_for_that_story():
    plan = plan_of(
        stories={"WEB-1": {"board_value": "Iteration 3"}},
        moved={"WEB-2": {"board_value": "Iteration 3"}},
        rulings=[("move", "WEB-2", "Iteration 5")],
    )
    row = piece_row(plan, "WEB-2", "iteration")
    assert (
        writeplan.classify(row) == "write"
        and row["observed before"] == "Iteration 3"
        and row["desired"] == "Iteration 5"
        and row["launch"] == "manual"
        and row["reason"] == "move-ruling"
        and row["blocks approved"] == ""
        and row["order"] == "2"
    )
    assert kinds_of(plan, "WEB-2") == ["board-add", "iteration"]  # no approved row
    assert [
        r for r in plan.rows if r["kind"] == "board-add" and r["story key"] == "WEB-2"
    ][0]["observed before"] == "on the board"  # a re-read: it is on the board already
    assert not [e for e in plan.escalations if e.startswith("WEB-2")]
    assert kinds_of(plan) == kinds_of(
        plan_of(stories={"WEB-1": {"board_value": "Iteration 3"}})
    )  # the other story is unchanged


def test_a_moved_story_that_is_not_on_the_board_also_gets_the_board_add_its_iteration_row_requires():
    plan = plan_of(
        stories={"WEB-1": {}},
        moved={"WEB-2": {"board_value": NOT_ON_BOARD}},
        rulings=[("move", "WEB-2", "Iteration 5")],
    )
    add, row = (
        piece_row(plan, "WEB-2", "board-add"),
        piece_row(plan, "WEB-2", "iteration"),
    )
    assert writeplan.classify(add) == "write" and add["observed before"] == ""
    assert row["requires"] == add["action id"] and row["observed before"] == ""


def test_a_moved_story_in_the_plan_inputs_keeps_no_row_of_its_own_beside_the_move_row():
    plan = plan_of(
        stories={"WEB-1": {"board_value": "Iteration 3"}},
        rulings=[("move", "WEB-1", "Iteration 5")],
    )
    rows = [r for r in plan.rows if r["story key"] == "WEB-1"]
    assert [(r["kind"], r["desired"]) for r in rows] == [
        ("board-add", "on the board"),
        ("iteration", "Iteration 5"),
    ]


@pytest.mark.parametrize(
    "rulings",
    [
        [("move", "WEB-2", "Iteration 5"), ("include", "WEB-2", "")],
        [("move", "WEB-2", "lou")],
        [("move", "WEB-2", "Iteration 5"), ("exclude", "WEB-2", "")],
    ],
    ids=["overruled-by-include", "names-a-person", "overruled-by-exclude"],
)
def test_a_move_that_is_overruled_or_names_a_person_gives_no_row(rulings):
    inp = inputs(
        stories={"WEB-1": {}},
        moved={"WEB-2": {"board_value": "Iteration 3"}},
        rulings=rulings,
    )
    assert not [r for r in writeplan.build(inp).rows if r["story key"] == "WEB-2"]


def test_a_superseded_move_gives_no_row():
    inp = inputs(
        stories={"WEB-1": {}},
        moved={"WEB-2": {"board_value": "Iteration 3"}},
        rulings=[("move", "WEB-2", "Iteration 5"), ("note", "WEB-2", "x")],
    )
    inp.rulings[1]["supersedes"] = "R0"
    inp.rulings[0]["supersedes"] = ""
    inp.rulings = rulings_mod.effective(inp.rulings)
    assert all(r["id"] != "R0" for r in inp.rulings)
    assert not [r for r in writeplan.build(inp).rows if r["story key"] == "WEB-2"]


def test_a_closed_moved_story_and_a_switched_off_iteration_kind_give_no_move_row():
    closed = plan_of(
        stories={"WEB-1": {}},
        moved={"WEB-2": {"state": "closed"}},
        rulings=[("move", "WEB-2", "Iteration 5")],
    )
    off = plan_of(
        stories={"WEB-1": {}},
        moved={"WEB-2": {"board_value": "Iteration 3"}},
        rulings=[("move", "WEB-2", "Iteration 5")],
        writes={"iteration": False},
    )
    assert not [r for r in closed.rows + off.rows if r["story key"] == "WEB-2"]


@pytest.mark.parametrize("reason", ["carried-over", "owner-added"])
def test_a_carried_over_or_owner_added_story_with_another_iteration_is_named_in_the_escalations(
    reason,
):
    inp = inputs(stories={"WEB-1": {"board_value": "Iteration 3"}})
    inp.selection_rows["WEB-1"]["reason"] = reason
    plan = writeplan.build(inp)
    assert (
        "WEB-1: move WEB-1 to Iteration 4 on the board; otherwise the next plan selects it out as `other-iteration`"
        in plan.escalations
    )


@pytest.mark.parametrize(
    "reason,board",
    [
        ("carried-over", NO_ITERATION),
        ("owner-added", NOT_ON_BOARD),
        ("ready", "Iteration 3"),
        ("carried-over", "Iteration 4"),
    ],
)
def test_the_escalation_is_absent_beside_a_story_whose_iteration_was_empty_or_not_carried(
    reason, board
):
    inp = inputs(stories={"WEB-1": {"board_value": board}})
    inp.selection_rows["WEB-1"]["reason"] = reason
    assert not [e for e in writeplan.build(inp).escalations if "other-iteration" in e]


def test_closed_issues_get_no_row_and_blocked_by_kinds_are_never_planned():
    plan = plan_of(stories={"WEB-1": {}, "WEB-2": {"state": "closed"}})
    assert {r["story key"] for r in plan.rows} == {"WEB-1"} and not {
        r["kind"] for r in plan.rows
    } & {"blocked-by", "blocked-by-remove"}


def test_a_kind_the_config_switches_off_is_not_planned():
    plan = plan_of(writes={"approved": False, "trigger-label": False})
    assert (
        "approved" not in kinds_of(plan)
        and "trigger-label" not in kinds_of(plan)
        and "pipeline" in kinds_of(plan)
    )


@pytest.mark.parametrize(
    "piece_name,live,blocked",
    [
        ("pipeline", {"pipeline": "Worktree"}, True),
        ("pipeline", {"pipeline": ""}, False),
        ("status", {"status": "Spec"}, True),
        ("status", {"status": ""}, False),
    ],
)
def test_a_switched_off_pipeline_or_status_write_still_lets_a_set_value_block_approved(
    piece_name, live, blocked
):
    plan = plan_of(stories={"WEB-1": live}, writes={piece_name: False})
    assert piece_name not in kinds_of(plan)
    assert ("approved" in kinds_of(plan)) == (not blocked)
    assert (
        any(f"the {piece_name} is already set to" in line for line in plan.start_left)
        == blocked
    )


# ---------------------------------------------------------------- the verb: fourteen columns, byte-equal rerun, the live read it stands on
def test_the_verb_writes_exactly_the_fourteen_columns_and_a_second_run_leaves_the_file_byte_equal(
    world, live_box, capsys
):  # noqa: F811 (pytest fixtures imported from test_ongoing_live)
    write_cards(live_box, "none")
    live_box.p("plan", "map.json").write_text(
        json.dumps(
            {
                "stories": {
                    k: {
                        "owner": json.loads(live_box.p("config.lock.json").read_text())[
                            "people"
                        ][0]["id"],
                        "rank": i,
                    }
                    for i, k in enumerate(("WEB-12", "WEB-13"))
                }
            }
        ),
        encoding="utf-8",
    )
    facts = json.loads(
        live_box.p("facts.json").read_text()
    )  # what intake records besides the fixture's own keys
    facts["writer"] = {
        "person": json.loads(live_box.p("config.lock.json").read_text())["writer"]
    }
    live_box.p("facts.json").write_text(json.dumps(facts))
    assert run_live(live_box, capsys)[0] == 0
    code = iterplan.main(
        ["plan-writes", "--run", str(live_box.path), "--session", "s1"]
    )
    line = [
        ln for ln in capsys.readouterr().out.splitlines() if ln.startswith("ITERPLAN ")
    ][0]
    assert code == 0 and "changed=yes" in line, line
    head = (
        live_box.p("apply-plan.tsv")
        .read_text(encoding="utf-8")
        .split("\n")[0]
        .split("\t")
    )
    assert head == [
        "action id",
        "story key",
        "repository",
        "issue",
        "kind",
        "field",
        "desired",
        "observed before",
        "requires",
        "order",
        "reason",
        "launch",
        "restricted",
        "blocks approved",
    ]
    first = live_box.p("apply-plan.tsv").read_bytes()
    code = iterplan.main(
        ["plan-writes", "--run", str(live_box.path), "--session", "s1"]
    )
    line = [
        ln for ln in capsys.readouterr().out.splitlines() if ln.startswith("ITERPLAN ")
    ][0]
    assert (
        code == 0
        and "changed=no" in line
        and live_box.p("apply-plan.tsv").read_bytes() == first
    )
    assert len(tables.read(live_box.p("apply-plan.tsv"))) > 0


def test_the_verb_refuses_without_a_map_or_with_a_stale_live_read(
    world, live_box, capsys
):  # noqa: F811 (pytest fixtures imported from test_ongoing_live)
    def call():
        code = iterplan.main(
            ["plan-writes", "--run", str(live_box.path), "--session", "s1"]
        )
        return code, [
            ln
            for ln in capsys.readouterr().out.splitlines()
            if ln.startswith("ITERPLAN ")
        ][0]

    assert call()[0] == 1  # no map
    live_box.p("plan", "map.json").write_text(
        json.dumps({"stories": {}}), encoding="utf-8"
    )
    code, line = call()
    assert code == 4 and "E-ITER-LIVE-STALE" in line  # a map but no live read of it
    assert state.load_state(live_box)["generation"] >= 0


# ================================================================ the writes: the never-overwrite rule, as the journal and the write calls show it
def journal_kinds(run, key):
    """The kinds of one story that the journal file holds a row for (read from `apply-journal.tsv`, never from the plan)."""
    return {r["kind"] for r in rows_of(run) if r["story key"] == key}


def left_alone_text(run):
    """What the approval brief's "Left alone" section says about the plan rows of this run."""
    rows = tables.read(run.p("apply-plan.tsv"))
    return brief.left_alone_section(
        types.SimpleNamespace(rows=rows, mark=lambda key: key)
    )


def calls_of(run, kind, number):
    """The write calls that touch one piece of one story."""
    item = f"PVTI_sample-org-web_{number}"
    field = {"iteration": "F_iter", "pipeline": "F_pipe", "status": "F_status"}
    out = []
    for c in shapes(run.world):
        if kind == "board-add" and c == ("item-add", f"sample-org/web/issues/{number}"):
            out.append(c)
        elif kind in field and c[:3] == ("item-edit", item, field[kind]):
            out.append(c)
        elif (
            kind == "assignee-add"
            and c[1] == f"repos/sample-org/web/issues/{number}/assignees"
        ):
            out.append(c)
        elif (
            kind == "trigger-label"
            and c[1] == f"repos/sample-org/web/issues/{number}/labels"
        ):
            out.append(c)
    return out


# (what the board holds for WEB-12 when the plan is made) -> (the state of its row after the run, whether the run wrote it)
PIECES = [
    ("iteration", {}, "verified", True),
    ("iteration", {"iteration": "Iteration 4"}, "already-correct", False),
    ("iteration", {"iteration": "Iteration 3"}, "left-alone", False),
    ("assignee-add", {"assignees": []}, "verified", True),
    ("assignee-add", {}, "already-correct", False),
    ("assignee-add", {"assignees": ["max-sample"]}, "left-alone", False),
    ("pipeline", {}, "verified", True),
    ("pipeline", {"nodes": [single("Pipeline", "Worktree")]}, "already-correct", False),
    ("pipeline", {"nodes": [single("Pipeline", "Full")]}, "left-alone", False),
    ("status", {}, "verified", True),
    ("status", {"nodes": [single("Status", "Ready")]}, "already-correct", False),
    ("status", {"nodes": [single("Status", "Research")]}, "left-alone", False),
]


@pytest.mark.parametrize(
    "apply_world,kind,state,writes",
    [(opts, kind, state, writes) for kind, opts, state, writes in PIECES],
    indirect=["apply_world"],
    ids=[f"{k}-{s}" for k, _, s, _ in PIECES],
)
def test_each_piece_is_written_only_when_it_is_not_set_and_a_set_value_is_never_written_over(
    apply_world, apply_planned, capsys, kind, state, writes
):
    go(capsys, apply_planned)
    assert final_of(apply_planned, "WEB-12", kind) == state
    assert len(calls_of(apply_planned, kind, 12)) == (1 if writes else 0)
    action = next(
        r["action id"]
        for r in tables.read(apply_planned.p("apply-plan.tsv"))
        if r["story key"] == "WEB-12" and r["kind"] == kind
    )
    mine = [r["state"] for r in rows_of(apply_planned) if r["action id"] == action]
    assert mine == (["intent", "verified"] if writes else [state])
    text = left_alone_text(apply_planned)
    if state == "left-alone":
        assert "## Left alone" in text and "WEB-12" in text
        assert (
            f"the {kind} is already set to" in text
            if kind != "assignee-add"
            else "still has max-sample assigned" in text
        )
    else:
        assert "WEB-12" not in text


def test_a_board_row_is_written_for_a_story_that_is_not_on_the_board_and_read_again_for_one_that_is(
    apply_planned, capsys
):
    go(capsys, apply_planned)
    assert final_of(apply_planned, "WEB-13", "board-add") == "verified"
    assert len(calls_of(apply_planned, "board-add", 13)) == 1
    assert final_of(apply_planned, "WEB-12", "board-add") == "already-correct"
    assert (
        calls_of(apply_planned, "board-add", 12) == []
    )  # board-add has no other value to leave alone


def test_a_trigger_label_the_issue_carries_already_is_read_again_and_not_added(
    apply_planned, capsys
):
    web_issue(apply_planned.world, 12)["labels"].append({"name": LABEL})
    apply_planned.world.events[
        ("sample-org/web", 12)
    ] = [  # the label has its event, as one added by a person has
        {
            "event": "labeled",
            "label": {"name": LABEL},
            "created_at": apply_planned.hub.LABELED_AT,
        }
    ]
    replan(apply_planned, capsys)
    go(capsys, apply_planned)
    assert final_of(apply_planned, "WEB-12", "trigger-label") == "already-correct"
    assert calls_of(apply_planned, "trigger-label", 12) == []
    assert final_of(apply_planned, "WEB-13", "trigger-label") == "verified"
    assert len(calls_of(apply_planned, "trigger-label", 13)) == 1


def replan(run, capsys):
    """Read the board again and write the plan again, after the test changed the world the plan is built from."""
    assert run_live(run, capsys)[0] == 0
    assert verb(capsys, run, "plan-writes")[0] == 0


def set_single(world, number, field, value):
    """Give the Project item of WEB-<number> another value of one single-select field."""
    node = next(i for i in world.board if i["content"]["number"] == number)
    node["fieldValues"]["nodes"] = [
        n
        for n in node["fieldValues"]["nodes"]
        if (n.get("field") or {}).get("name") != field
    ] + [single(field, value)]


# ---------------------------------------------------------------- a value that changes between the plan and the run
@pytest.mark.parametrize(
    "apply_world,kind",
    [
        ({}, "iteration"),
        ({}, "pipeline"),
        ({}, "status"),
        ({"assignees": []}, "assignee-add"),
    ],
    indirect=["apply_world"],
)
def test_a_value_that_changes_after_planning_is_drift_and_is_never_overwritten(
    apply_world, apply_planned, capsys, kind
):
    world = apply_planned.world  # the piece was not set when the plan was made ...
    if kind == "iteration":
        set_iteration(world, 12, "Iteration 3")
    elif kind == "assignee-add":
        web_issue(world, 12)["assignees"].append({"login": "max-sample"})
    else:
        set_single(
            world, 12, kind.capitalize(), "Full" if kind == "pipeline" else "Research"
        )
    go(capsys, apply_planned, code=1)  # ... and it is when the run reads it
    assert final_of(apply_planned, "WEB-12", kind) == "drift"
    assert calls_of(apply_planned, kind, 12) == []
    assert "intent" not in [
        r["state"]
        for r in rows_of(apply_planned)
        if r["story key"] == "WEB-12" and r["kind"] == kind
    ]
    assert final_of(apply_planned, "WEB-12", "approved") == "failed"
    assert APPROVED12 not in shapes(apply_planned.world)


# ---------------------------------------------------------------- the person who is still assigned
@pytest.mark.parametrize("apply_world", [{"assignees": ["max-sample"]}], indirect=True)
def test_a_story_that_still_has_another_person_assigned_keeps_them_and_gets_no_approved_without_a_ruling(
    apply_world, apply_planned, capsys
):
    go(capsys, apply_planned)
    assert final_of(apply_planned, "WEB-12", "assignee-add") == "left-alone"
    assert logins(apply_planned.world, 12) == ["max-sample"]
    assert [
        c for c in shapes(apply_planned.world) if "issues/12/assignees" in str(c)
    ] == []
    assert "approved" not in journal_kinds(apply_planned, "WEB-12")
    assert APPROVED12 not in shapes(apply_planned.world)
    assert "still has max-sample assigned" in left_alone_text(apply_planned)


@pytest.mark.parametrize("apply_world", [{"assignees": ["max-sample"]}], indirect=True)
def test_with_an_assignee_remove_ruling_the_same_story_ends_with_exactly_the_owner_and_gets_approved(
    apply_world, apply_planned, capsys
):
    add_ruling(apply_planned, "assignee-remove", "WEB-12", "max-sample", "R9")
    replan(apply_planned, capsys)
    go(capsys, apply_planned)
    assert final_of(apply_planned, "WEB-12", "assignee-remove") == "verified"
    assert final_of(apply_planned, "WEB-12", "assignee-add") == "verified"
    assert logins(apply_planned.world, 12) == ["lou-sample"]
    assert final_of(apply_planned, "WEB-12", "approved") == "verified"
    assert APPROVED12 in shapes(apply_planned.world)
    assert "WEB-12" not in left_alone_text(apply_planned)


# ---------------------------------------------------------------- the move ruling
def test_a_move_rulings_iteration_row_is_the_only_iteration_write_over_a_set_value(
    apply_planned, capsys
):
    make_move(apply_planned, capsys, "Iteration 5")
    go(capsys, apply_planned)
    over_a_set_value = [
        r
        for r in rows_of(apply_planned)
        if r["kind"] == "iteration"
        and r["state"] == "verified"
        and r["observed before"] != ""
    ]
    assert [r["story key"] for r in over_a_set_value] == ["WEB-123"]
    assert over_a_set_value[0]["observed after"] == "Iteration 5"
    assert (
        len(iteration_edits(apply_planned.world)) == 3
    )  # WEB-12 and WEB-13 from empty, WEB-123 by the ruling
    assert [
        r["state"]
        for r in rows_of(apply_planned)
        if r["story key"] == "WEB-12" and r["kind"] == "iteration"
    ] == ["intent", "verified"]


@pytest.mark.parametrize("apply_world", [{"iteration": "Iteration 3"}], indirect=True)
def test_a_set_iteration_with_no_move_ruling_is_never_written_over(
    apply_world, apply_planned, capsys
):
    go(capsys, apply_planned)
    assert final_of(apply_planned, "WEB-12", "iteration") == "left-alone"
    assert [
        r
        for r in rows_of(apply_planned)
        if r["kind"] == "iteration"
        and r["state"] == "verified"
        and r["observed before"] != ""
    ] == []  # no iteration row wrote over a set value
    assert not [
        c for c in shapes(apply_planned.world) if c[:3] == ("item-edit", E12, "F_iter")
    ]
