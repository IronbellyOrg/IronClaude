"""The outcome rules, the old items and their actions, and the hand-made listing."""

import pytest

from .loader import load_lib

rollover = load_lib("rollover")
REPO = "o/r"
PEOPLE = {
    "ceri": {"clickup_user_id": 1, "names": ["Ceri", "ceri-x"]},
    "rhea": {"clickup_user_id": 2, "names": ["Rhea"]},
}


def story(**more):
    return {
        "ref": f"{REPO}#1",
        "in_previous": True,
        "in_plan": False,
        "plan_person": None,
        "previous_person": None,
        **more,
    }


def issue(state="open", reason=None, repo=REPO):
    return {"state": state, "state_reason": reason, "repository": repo}


@pytest.mark.parametrize(
    "story_, github, word",
    [
        (story(), None, "unknown"),
        (story(), issue(repo="other/repo"), "handled-elsewhere"),
        (story(), issue("closed", "duplicate"), "handled-elsewhere"),
        (story(), issue("closed", "completed"), "done"),
        (story(), issue("closed", "not_planned"), "cancelled"),
        (story(), issue("closed", "reopened"), "unclear"),
        (
            story(in_plan=True, plan_person="ceri", previous_person="ceri"),
            issue(),
            "rolled-over-unchanged",
        ),
        (
            story(in_plan=True, plan_person="rhea", previous_person="ceri"),
            issue(),
            "rolled-over-reassigned",
        ),
        (story(in_previous=False, in_plan=True), issue(), "newly-planned"),
        (story(), issue(), "dropped"),
    ],
)
def test_the_first_rule_that_fits_gives_the_outcome(story_, github, word):
    assert rollover.outcome(story_, github)[0] == word


def row(tid, parent=None, links=(), closed=False, assignees=(), name=None):
    return {
        "id": tid,
        "name": name or tid,
        "parent": parent,
        "links": list(links),
        "closed": closed,
        "assignee_ids": list(assignees),
        "url": f"https://x/{tid}",
    }


def world(github):
    previous = [
        {"ref": f"{REPO}#{n}", "number": n, "owner": "Ceri", "title": f"t{n}"}
        for n in (1, 2)
    ]
    plan = {
        "tasks": [
            {
                "id": "alpha-rhea",
                "feature": "alpha",
                "person": "rhea",
                "stories": [f"{REPO}#2"],
            }
        ],
        "stories": [{"ref": f"{REPO}#2", "title": "t2"}],
    }
    rows = [
        row("F", links=()),
        row("T1", "F", [f"{REPO}#1"], assignees=[1]),
        row("T2", "F", [f"{REPO}#2"], assignees=[1]),
    ]
    items = rollover.old_items(rows, [s["ref"] for s in previous])
    return rollover.review(previous, plan, github, rows, items, PEOPLE), items


def test_old_items_are_the_tasks_that_link_a_previous_story_and_their_parents():
    _, items = world({})
    assert {(i["clickup_id"], i["kind"]) for i in items} == {
        ("T1", "task"),
        ("T2", "task"),
        ("F", "feature"),
    }


def test_a_root_task_with_no_subtasks_is_a_task_so_it_can_be_settled():
    rows = [
        row("S", None, [f"{REPO}#1"]),
        row("F", links=()),
        row("T2", "F", [f"{REPO}#2"]),
    ]
    items = {
        i["clickup_id"]: i["kind"]
        for i in rollover.old_items(rows, [f"{REPO}#1", f"{REPO}#2"])
    }
    assert items == {"S": "task", "T2": "task", "F": "feature"}


def test_a_task_that_is_also_a_parent_waits_for_its_open_subtasks():
    previous = [{"ref": f"{REPO}#1", "number": 1, "owner": "Ceri", "title": "t1"}]
    rows = [
        row("F", links=()),
        row("T", "F", [f"{REPO}#1"], assignees=[1]),
        row("N", "T", links=()),  # a nested subtask no story links, still open
    ]
    items = rollover.old_items(rows, [f"{REPO}#1"])
    got = rollover.review(
        previous,
        {"tasks": [], "stories": []},
        {f"{REPO}#1": issue("closed", "completed")},
        rows,
        items,
        PEOPLE,
    )
    assert {i["clickup_id"]: i["action"] for i in got["items"]} == {
        "T": "leave",
        "F": "leave",
    }


def test_a_feature_with_an_unsettled_story_of_its_own_is_not_closed_over_its_children():
    previous = [
        {"ref": f"{REPO}#{n}", "number": n, "owner": "Ceri", "title": f"t{n}"}
        for n in (1, 2)
    ]
    rows = [
        row(
            "R", None, [f"{REPO}#1"], assignees=[1]
        ),  # a root with subtasks and a story of its own
        row("C", "R", [f"{REPO}#2"], assignees=[1]),
    ]
    items = rollover.old_items(rows, [p["ref"] for p in previous])
    github = {f"{REPO}#1": "failed", f"{REPO}#2": issue("closed", "completed")}
    got = rollover.review(
        previous, {"tasks": [], "stories": []}, github, rows, items, PEOPLE
    )
    assert {i["clickup_id"]: i["action"] for i in got["items"]} == {
        "C": "close",
        "R": "leave",
    }


def test_a_nested_task_is_settled_before_its_parent_and_the_parent_closes_over_it():
    previous = [
        {"ref": f"{REPO}#{n}", "number": n, "owner": "Ceri", "title": f"t{n}"}
        for n in (1, 2)
    ]
    rows = [
        row("F", links=()),
        row("T", "F", [f"{REPO}#1"], assignees=[1]),
        row("N", "T", [f"{REPO}#2"], assignees=[1]),
    ]
    items = rollover.old_items(rows, [p["ref"] for p in previous])
    done = {
        f"{REPO}#1": issue("closed", "completed"),
        f"{REPO}#2": issue("closed", "completed"),
    }
    got = rollover.review(
        previous, {"tasks": [], "stories": []}, done, rows, items, PEOPLE
    )
    assert [(i["clickup_id"], i["action"]) for i in got["items"]] == [
        ("N", "close"),
        ("T", "close"),
        ("F", "close"),
    ]


def test_settled_tasks_close_and_the_feature_closes_last_when_all_its_tasks_close():
    github = {
        f"{REPO}#1": issue("closed", "completed"),
        f"{REPO}#2": issue("closed", "not_planned"),
    }
    review, _ = world(github)
    actions = {i["clickup_id"]: i["action"] for i in review["items"]}
    assert actions == {"T1": "close", "T2": "close", "F": "close"}
    assert review["items"][-1]["clickup_id"] == "F"


def test_a_story_the_rules_cannot_settle_is_listed_and_leaves_its_old_item_and_the_feature_open():
    github = {
        f"{REPO}#1": issue("closed", "reopened"),
        f"{REPO}#2": issue("closed", "completed"),
    }
    review, _ = world(github)
    actions = {i["clickup_id"]: i["action"] for i in review["items"]}
    assert actions == {"T1": "leave", "T2": "close", "F": "leave"}
    assert review["unresolved"] == [f"{REPO}#1"]


def test_a_rolled_over_story_to_another_person_is_told_from_one_to_the_same_person():
    review, _ = world({f"{REPO}#1": issue(), f"{REPO}#2": issue()})
    by_ref = {s["ref"]: s["word"] for s in review["stories"]}
    assert (
        by_ref[f"{REPO}#2"] == "rolled-over-reassigned"
        and by_ref[f"{REPO}#1"] == "dropped"
    )


def test_an_old_item_that_is_closed_already_only_gets_a_comment():
    rows = [row("T1", "F", [f"{REPO}#1"], closed=True), row("F")]
    items = rollover.old_items(rows, [f"{REPO}#1"])
    outcomes = {f"{REPO}#1": {"unresolved": False}}
    assert rollover.item_action(items[0], outcomes, rows[0], [], set())[0] == "comment"
    rows[0]["synced"] = True  # this iteration's comment is there already
    assert (
        rollover.item_action(items[0], outcomes, rows[0], [], set())[0]
        == "already-correct"
    )
    open_question = {
        f"{REPO}#1": {"unresolved": True}
    }  # a story the rules cannot settle
    assert (
        rollover.item_action(items[0], open_question, rows[0], [], set())[0] == "leave"
    )


def test_hand_made_tasks_are_listed_and_only_related_ones_get_offers():
    rows = [
        row("old"),
        row("kid", "old"),
        row("linked", links=[f"{REPO}#2"]),
        row("mine", assignees=[1]),
        row("other", assignees=[99]),
        row("done", closed=True, assignees=[1]),
    ]
    found = rollover.handmade(rows, {"old"}, {1, 2}, set(), [f"{REPO}#2"])
    assert [h["id"] for h in found["related"]] == ["kid", "linked", "mine"]
    assert [o["id"] for o in found["related"][0]["offers"]] == ["h-01", "h-02"]
    assert [o["id"] for o in found["others"]] == ["other", "done"]
