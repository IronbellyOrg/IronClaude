# ruff: noqa: F811
"""The never-overwrite rule: `plan-writes` plans a write only for a piece that is not set, and `apply` never writes over a
value that is set or that changed after the plan was made."""

import json
import types

import iterplan  # noqa: E402
import pytest
from lib import brief, tables, writeplan  # noqa: E402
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
    replan,
    rows_of,
    set_iteration,
    shapes,
    states_of,
    verb,
    web_issue,
)
from .test_ongoing_live import run_live, world, write_cards  # noqa: E402,F401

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

    `moved` maps a key that is not in the plan (a `move` ruling took it out) to live-row changes: the live read holds it,
    the map does not."""
    stories = stories or {"WEB-1": {}}
    release_cfg = {
        "trigger_label": LABEL,
        "status_field": "Status",
        "status_word": "ready",
        "pipeline_field": "Pipeline",
        "approved_field": "Approved",
        "approved_option": "Yes",
    }
    cfg = {
        "people": people(),
        "iteration_field": "Iteration",
        "writes": {},
        "repositories": [{"key": "WEB", "repo": "sample-org/web", "in_scope": True}],
        "release": release_cfg if release else None,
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
    card = {
        "kind": "bug-fix",
        "size": "S",
        "gate": "none",
        "architecture-change": "none",
    }
    return writeplan.Inputs(
        cfg=cfg,
        facts=facts,
        stories={k: {"owner": "lou", "rank": i} for i, k in enumerate(stories)},
        cards={k: {**card, **(cards or {}).get(k, {})} for k in stories},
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
        live={k: live_row(k, **ch) for k, ch in {**stories, **(moved or {})}.items()},
        owner_counts=counts or {},
        selection_rows={k: {"reason": "ready"} for k in stories},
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


# ---------------------------------------------------------------- the planned pieces: write, re-read, left alone
# (piece, the live row, how the row is planned, whether it blocks Approved, the planned value)
PIECES = [
    ("board-add", {"board_value": NOT_ON_BOARD}, "write", "", "on the board"),
    ("board-add", {"board_value": "Iteration 3"}, "re-read", "", "on the board"),
    ("iteration", {"board_value": NO_ITERATION}, "write", "", "Iteration 4"),
    ("iteration", {"board_value": "Iteration 4"}, "re-read", "", "Iteration 4"),
    ("iteration", {"board_value": "Iteration 3"}, "left-alone", "no", "Iteration 4"),
    ("assignee-add", {"assignees": ""}, "write", "", "lou-sample"),
    ("assignee-add", {"assignees": "lou-sample"}, "re-read", "", "lou-sample"),
    ("assignee-add", {"assignees": "LOU-Sample"}, "re-read", "", "lou-sample"),
    (
        "assignee-add",
        {"assignees": "lou-sample,other-sample"},
        "left-alone",
        "yes",
        "lou-sample",
    ),
    ("trigger-label", {"labels": "bug"}, "write", "", LABEL),
    ("trigger-label", {"labels": f"bug,{LABEL}"}, "re-read", "", LABEL),
    ("pipeline", {"pipeline": ""}, "write", "", "Full"),
    ("pipeline", {"pipeline": "Full"}, "re-read", "", "Full"),
    ("pipeline", {"pipeline": "Worktree"}, "left-alone", "yes", "Full"),
    ("pipeline", {"pipeline": "None"}, "left-alone", "yes", "Full"),
    ("status", {"status": "Backlog"}, "write", "", "Ready"),
    ("status", {"status": "Ready"}, "re-read", "", "Ready"),
    ("status", {"status": "Spec"}, "left-alone", "yes", "Ready"),
]


@pytest.mark.parametrize("piece,live,expected,blocks,desired", PIECES)
def test_a_piece_is_planned_to_write_only_when_it_is_not_set(
    piece, live, expected, blocks, desired
):
    plan = plan_of(stories={"WEB-1": live})
    row = piece_row(plan, "WEB-1", piece)
    assert (
        writeplan.classify(row) == expected
        and row["blocks approved"] == blocks
        and row["desired"] == desired
    )
    if piece in (
        "pipeline",
        "status",
        "assignee-add",
    ):  # a set value that blocks Approved gives no approved row
        assert ("approved" in kinds_of(plan)) == (blocks == "")


def test_the_pieces_are_ordered_and_each_requires_what_comes_before_it():
    plan = plan_of()
    by = {r["kind"]: r for r in plan.rows}
    kinds = (
        "board-add",
        "iteration",
        "assignee-add",
        "trigger-label",
        "pipeline",
        "status",
        "approved",
    )
    assert [by[k]["order"] for k in kinds] == ["1", "2", "3", "5", "6", "7", "8"]
    assert by["trigger-label"]["requires"] == by["assignee-add"]["action id"]
    assert set(by["approved"]["requires"].split(",")) == {
        r["action id"] for r in plan.rows if r["kind"] != "approved"
    }


@pytest.mark.parametrize("approved", ["Yes", "unknown"])
def test_an_approved_issue_gets_none_of_the_four_watcher_pieces(approved):
    live = {
        "approved": approved,
        "labels": LABEL,
        "pipeline": "Full",
        "status": "Ready",
    }
    plan = plan_of(stories={"WEB-1": live})
    assert kinds_of(plan) == ["board-add", "iteration", "assignee-add"]
    assert any("already approved" in line for line in plan.start_left)


# ---------------------------------------------------------------- assignees: the leaving person and the ruled removal


# ---------------------------------------------------------------- the Iteration: no overwrite, the move ruling included
def test_a_move_ruling_gives_one_iteration_row_over_the_set_value_and_a_board_add_when_needed():
    plan = plan_of(
        stories={"WEB-1": {"board_value": "Iteration 3"}},
        moved={
            "WEB-2": {"board_value": "Iteration 3"},
            "WEB-3": {"board_value": NOT_ON_BOARD},
        },
        rulings=[("move", "WEB-2", "Iteration 5"), ("move", "WEB-3", "Iteration 5")],
    )
    row = piece_row(plan, "WEB-2", "iteration")
    assert (
        writeplan.classify(row) == "write"
        and row["observed before"] == "Iteration 3"
        and row["desired"] == "Iteration 5"
    )
    assert row["reason"] == "move-ruling" and kinds_of(plan, "WEB-2") == [
        "board-add",
        "iteration",
    ]
    add = piece_row(plan, "WEB-3", "board-add")
    assert (
        writeplan.classify(add) == "write"
        and piece_row(plan, "WEB-3", "iteration")["requires"] == add["action id"]
    )


def test_closed_issues_and_switched_off_kinds_get_no_row():
    plan = plan_of(
        stories={"WEB-1": {}, "WEB-2": {"state": "closed"}},
        writes={"approved": False, "trigger-label": False},
    )
    assert {r["story key"] for r in plan.rows} == {"WEB-1"}
    assert {"approved", "trigger-label", "blocked-by"}.isdisjoint(
        kinds_of(plan)
    ) and "pipeline" in kinds_of(plan)


# ---------------------------------------------------------------- the verb: fourteen columns, byte-equal rerun, the live read it stands on
def plan_writes(run, capsys):
    code = iterplan.main(["plan-writes", "--run", str(run.path)])
    return code, [
        ln for ln in capsys.readouterr().out.splitlines() if ln.startswith("ITERPLAN ")
    ][0]


def test_the_verb_writes_the_fourteen_columns_and_a_second_run_leaves_the_file_byte_equal(
    world, live_box, capsys
):
    write_cards(live_box, "none")
    cfg = json.loads(live_box.p("config.lock.json").read_text())
    stories = {
        k: {"owner": cfg["people"][0]["id"], "rank": i}
        for i, k in enumerate(("WEB-12", "WEB-13"))
    }
    live_box.p("plan", "map.json").write_text(
        json.dumps({"stories": stories}), encoding="utf-8"
    )
    facts = json.loads(live_box.p("facts.json").read_text())
    facts["writer"] = {"person": cfg["writer"]}
    live_box.p("facts.json").write_text(json.dumps(facts))
    assert run_live(live_box, capsys)[0] == 0
    code, line = plan_writes(live_box, capsys)
    assert code == 0 and "changed=yes" in line, line
    head = (
        live_box.p("apply-plan.tsv")
        .read_text(encoding="utf-8")
        .split("\n")[0]
        .split("\t")
    )
    assert (
        len(head) == 14
        and head[:2] == ["action id", "story key"]
        and head[-1] == "blocks approved"
    )
    first = live_box.p("apply-plan.tsv").read_bytes()
    code, line = plan_writes(live_box, capsys)
    assert (
        code == 0
        and "changed=no" in line
        and live_box.p("apply-plan.tsv").read_bytes() == first
    )


# ================================================================ the writes: never over a set value, as the log and the write calls show it
def logged_kinds(run, key):
    """The kinds of one story that the apply log holds a line for."""
    return {r["kind"] for r in rows_of(run) if r["story key"] == key}


def left_alone_text(run):
    """What the approval brief's "Left alone" section says about the plan rows of this run."""
    rows = tables.read(run.p("apply-plan.tsv"))
    return brief.left_alone_section(
        types.SimpleNamespace(rows=rows, mark=lambda key: key)
    )


def calls_of(run, kind, number):
    """The write calls that touch one piece of one story."""
    item, field = (
        f"PVTI_sample-org-web_{number}",
        {"iteration": "F_iter", "pipeline": "F_pipe", "status": "F_status"},
    )
    end = {"assignee-add": "/assignees", "trigger-label": "/labels"}
    out = []
    for c in shapes(run.world):
        if kind == "board-add" and c == ("item-add", f"sample-org/web/issues/{number}"):
            out.append(c)
        elif kind in field and c[:3] == ("item-edit", item, field[kind]):
            out.append(c)
        elif kind in end and c[1] == f"repos/sample-org/web/issues/{number}{end[kind]}":
            out.append(c)
    return out


def set_single(world, number, field, value):
    """Give the Project item of WEB-<number> another value of one single-select field."""
    node = next(i for i in world.board if i["content"]["number"] == number)
    node["fieldValues"]["nodes"] = [
        n
        for n in node["fieldValues"]["nodes"]
        if (n.get("field") or {}).get("name") != field
    ] + [single(field, value)]


# (what the board holds for WEB-12 when the plan is made) -> (the outcome of its row after the run, whether the run wrote it)
APPLIED = [
    ("iteration", {}, "written", True),
    ("iteration", {"iteration": "Iteration 4"}, "already-correct", False),
    ("iteration", {"iteration": "Iteration 3"}, "left-alone", False),
    ("assignee-add", {"assignees": []}, "written", True),
    ("assignee-add", {"assignees": ["max-sample"]}, "left-alone", False),
    ("pipeline", {}, "written", True),
    ("pipeline", {"nodes": [single("Pipeline", "Worktree")]}, "already-correct", False),
    ("pipeline", {"nodes": [single("Pipeline", "Full")]}, "left-alone", False),
    ("status", {"nodes": [single("Status", "Ready")]}, "already-correct", False),
    ("status", {"nodes": [single("Status", "Research")]}, "left-alone", False),
]


@pytest.mark.parametrize(
    "apply_world,kind,outcome,writes",
    [(opts, kind, outcome, writes) for kind, opts, outcome, writes in APPLIED],
    indirect=["apply_world"],
    ids=[f"{k}-{o}-{i}" for i, (k, _, o, _) in enumerate(APPLIED)],
)
def test_each_piece_is_written_only_when_it_is_not_set_and_a_set_value_is_never_written_over(
    apply_world, apply_planned, capsys, kind, outcome, writes
):
    go(capsys, apply_planned)
    assert final_of(apply_planned, "WEB-12", kind) == outcome
    assert len(calls_of(apply_planned, kind, 12)) == (1 if writes else 0)
    text = left_alone_text(apply_planned)
    assert ("## Left alone" in text and "WEB-12" in text) == (outcome == "left-alone")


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
def test_a_value_that_changes_after_planning_is_failed_and_never_overwritten(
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
    assert (
        final_of(apply_planned, "WEB-12", kind) == "failed"
        and calls_of(apply_planned, kind, 12) == []
    )
    assert final_of(
        apply_planned, "WEB-12", "approved"
    ) == "failed" and APPROVED12 not in shapes(world)


# ---------------------------------------------------------------- the person who is still assigned, and the move ruling


@pytest.mark.parametrize("apply_world", [{"assignees": ["max-sample"]}], indirect=True)
def test_an_assignee_remove_ruling_ends_with_exactly_the_owner_and_gets_approved(
    apply_world, apply_planned, capsys
):
    add_ruling(apply_planned, "assignee-remove", "WEB-12", "max-sample", "R9")
    replan(apply_planned, capsys)
    go(capsys, apply_planned)
    assert (
        final_of(apply_planned, "WEB-12", "assignee-remove")
        == final_of(apply_planned, "WEB-12", "approved")
        == "written"
    )
    assert logins(apply_planned.world, 12) == ["lou-sample"] and APPROVED12 in shapes(
        apply_planned.world
    )
    assert "WEB-12" not in left_alone_text(apply_planned)


@pytest.mark.parametrize("apply_world", [{"iteration": "Iteration 3"}], indirect=True)
def test_a_set_iteration_with_no_move_ruling_is_never_written_over(
    apply_world, apply_planned, capsys
):
    go(capsys, apply_planned)
    assert final_of(apply_planned, "WEB-12", "iteration") == "left-alone"
    assert not [
        c for c in shapes(apply_planned.world) if c[:3] == ("item-edit", E12, "F_iter")
    ]
    assert (
        final_of(apply_planned, "WEB-12", "approved") == "written"
    )  # a left-alone row that blocks nothing
