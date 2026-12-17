"""The pure rollover review of ``lib/rollover.py`` (design section 8).

One case per rule 1 to 12, one per item action, and one per acceptance line of the task. Everything is a dict built here:
no file is read, no request is sent, and the ids, names and logins are made up (the rule of ``idrules.py``).
"""

import ast
import copy
import json
import re
import sys

import pytest

from .loader import DATA, SCRIPTS, load_lib

rollover = load_lib("rollover")
VOCAB = json.loads((DATA / "vocabulary.json").read_text(encoding="utf-8"))

REPO = "acme-test/app"
OTHER = "acme-test/other"
KEY = "iter-b"  # the run's iteration key (it appears in the comment marker)
ALICE, BOB, CARA, CLAIM = 9000101, 9000102, 9000103, 9000199
PEOPLE = {
    "alice": {
        "clickup_user_id": ALICE,
        "names": ["Alice Marsh"],
        "aliases": ["alice-ib"],
    },
    "bob": {"clickup_user_id": BOB, "names": ["Bob Tolliver"], "aliases": []},
    "cara": {"clickup_user_id": CARA, "names": ["Cara Dunmore"], "aliases": []},
}


# ---------------------------------------------------------------- builders
def ref(n, repo=REPO):
    return f"{repo}#{n}"


def prev_row(n, owner="alice", repo=REPO, **extra):
    row = {
        "ref": ref(n, repo) if repo else None,
        "number": n,
        "repo": repo,
        "owner": owner,
        "title": f"story {n}",
        "file": f"{n}.md",
    }
    row.update(extra)
    return row


def old_item(cid, numbers, kind="legacy-task", parent=None, person=None):
    return {
        "item_key": ["legacy", cid],
        "kind": kind,
        "clickup_id": cid,
        "name": f"item {cid}",
        "url": f"https://app.clickup.com/t/{cid}",
        "parent_clickup_id": parent,
        "person_id": person,
        "issues": [ref(n) for n in numbers],
    }


def live(cid, assignees=(), word="to do", kind="open", closed=None):
    return {
        "id": cid,
        "status": {"status": word, "type": kind},
        "date_closed": closed,
        "assignees": [{"id": a} for a in assignees],
    }


def gh(state="open", reason=None, repo=REPO):
    return {"state": state, "state_reason": reason, "repository": repo}


def ruling(kind, key, value="", n=1, by="alice"):
    return {"kind": kind, "key": key, "value": value, "n": n, "by": by}


def make_plan(tasks):
    """``tasks``: ``(task id, feature id, person id, [story numbers])``."""
    plan = {"tasks": [], "stories": []}
    for tid, feature, person, numbers in tasks:
        plan["tasks"].append(
            {
                "id": tid,
                "feature": feature,
                "person": person,
                "stories": [ref(n) for n in numbers],
            }
        )
        plan["stories"] += [
            {"ref": ref(n), "title": f"story {n}", "url": f"https://example.test/{n}"}
            for n in numbers
        ]
    return plan


def world(
    stories=(),
    items=(),
    tasks=(),
    github=None,
    lives=None,
    rulings=(),
    subtasks=None,
    comments=None,
    allow=False,
):
    previous = {"stories": list(stories), "items": list(items), "warnings": []}
    clickup = {
        "tasks": lives or {},
        "subtasks": subtasks or {},
        "comments": comments or {},
        "people": PEOPLE,
        "iteration_key": KEY,
    }
    return rollover.review(
        previous,
        make_plan(tasks),
        github or {},
        clickup,
        list(rulings),
        VOCAB,
        reassign_allowed=allow,
    )


def story_row(result, n, repo=REPO):
    (row,) = [r for r in result["stories"] if r["ref"] == ref(n, repo)]
    return row


def item_row(result, cid):
    (row,) = [r for r in result["items"] if r["clickup_id"] == cid]
    return row


def story(**kw):
    base = {
        "ref": ref(1),
        "in_previous": True,
        "in_plan": True,
        "plan_person": "alice",
        "previous_person": "alice",
    }
    base.update(kw)
    return base


# ---------------------------------------------------------------- when a task counts as closed
@pytest.mark.parametrize(
    "task",
    [
        live("task0001", word="Complete", kind="done"),
        live("task0001", word="Closed", kind="closed"),
        live("task0001", word="to do", kind="open", closed="1790000000000"),
        live("task0001", word="Whatever", kind="custom", closed=1790000000000),
    ],
)
def test_a_status_type_of_done_or_closed_or_a_date_closed_reads_closed(task):
    assert rollover.is_closed(task) is True


@pytest.mark.parametrize(
    "task",
    [
        live("task0001", word="Closed", kind="open"),  # the status word never decides
        live("task0001", word="to do", kind="custom", closed=None),
        live("task0001", closed=""),
        live("task0001", closed="0"),
        {"id": "task0001"},
        {"id": "task0001", "status": "closed"},  # a bare word has no type
        None,
        "not_found",
    ],
)
def test_an_open_task_a_status_word_alone_or_no_task_does_not_read_closed(task):
    assert rollover.is_closed(task) is False


# ---------------------------------------------------------------- the twelve rules, one case each
RULES = [
    (
        1,
        {"handled": {"how": "replaced", "destination": None}, "github": gh()},
        {},
        "handled-elsewhere",
    ),
    (2, {"decided": "done", "github": gh("closed", None)}, {}, "done"),
    (3, {"github": None}, {}, "unknown"),
    (4, {"github": gh("open", repo=OTHER)}, {}, "handled-elsewhere"),
    (5, {"github": gh("closed", "duplicate")}, {}, "handled-elsewhere"),
    (6, {"github": gh("closed", "completed")}, {}, "done"),
    (7, {"github": gh("closed", "not_planned")}, {}, "cancelled"),
    (8, {"github": gh("closed", None)}, {}, "unclear"),
    (9, {"github": gh()}, {}, "rolled-over-unchanged"),
    (10, {"github": gh()}, {"plan_person": "bob"}, "rolled-over-reassigned"),
    (11, {"github": gh()}, {"in_previous": False}, "newly-planned"),
    (12, {"github": gh()}, {"in_plan": False}, "dropped"),
]


@pytest.mark.parametrize(
    "rule,evidence,changes,word", RULES, ids=[f"rule-{r[0]}" for r in RULES]
)
def test_each_rule_fires_for_its_own_case(rule, evidence, changes, word):
    assert rollover.outcome(story(**changes), evidence) == (word, rule)


def test_rule_3_also_fires_for_a_bare_number_and_for_an_answer_with_no_state():
    assert rollover.outcome(story(ref=None), {"github": gh()}) == ("unknown", 3)
    assert rollover.outcome(story(), {"github": {"repository": REPO}}) == ("unknown", 3)


def test_the_rules_are_taken_in_order():
    # rule 1 beats rule 3: a handled ruling settles a story whose GitHub read failed
    handled = {"how": "moved", "destination": ref(5, OTHER)}
    assert rollover.outcome(story(), {"handled": handled, "github": None}) == (
        "handled-elsewhere",
        1,
    )
    # rule 2 needs GitHub to show it closed with no known reason; it never overrides a known reason
    for reason, word, rule in (
        ("completed", "done", 6),
        ("not_planned", "cancelled", 7),
    ):
        got = rollover.outcome(
            story(), {"decided": "cancelled", "github": gh("closed", reason)}
        )
        assert got == (word, rule)
    assert rollover.outcome(story(), {"decided": "done", "github": gh("open")}) == (
        "rolled-over-unchanged",
        9,
    )
    # another reason than the three known ones is rule 8, and a decided ruling then settles it
    assert rollover.outcome(story(), {"github": gh("closed", "reopened")}) == (
        "unclear",
        8,
    )
    assert rollover.outcome(
        story(), {"decided": "cancelled", "github": gh("closed", "reopened")}
    ) == (
        "cancelled",
        2,
    )
    # rule 4 (a transfer) beats rules 5 to 8
    assert rollover.outcome(story(), {"github": gh("closed", "completed", OTHER)}) == (
        "handled-elsewhere",
        4,
    )
    # rule 5 beats rule 6; rule 6 and 7 hold whether or not the new plan has the story
    assert rollover.outcome(
        story(in_plan=False), {"github": gh("closed", "completed")}
    ) == ("done", 6)
    assert rollover.outcome(
        story(in_plan=False), {"github": gh("closed", "not_planned")}
    ) == ("cancelled", 7)


def test_the_repository_compare_ignores_case_and_a_missing_repository_is_no_transfer():
    assert rollover.outcome(story(), {"github": gh("open", repo=REPO.upper())}) == (
        "rolled-over-unchanged",
        9,
    )
    assert rollover.outcome(story(), {"github": gh("open", repo=None)}) == (
        "rolled-over-unchanged",
        9,
    )


def test_the_plan_person_must_be_known_to_count_as_the_same_person():
    got = rollover.outcome(
        story(plan_person=None, previous_person=None), {"github": gh()}
    )
    assert got == (
        "rolled-over-reassigned",
        10,
    )  # no person on either side is not "the same person"


# ---------------------------------------------------------------- the whole review: the union and the twelve rules
def twelve():
    """One story for each rule, plus a bare number; the old item of #9 and #10 is held by Alice."""
    stories = [prev_row(n) for n in (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12)] + [
        prev_row(552, repo=None)
    ]
    items = [old_item("task0001", [9, 10])]
    tasks = [("t1", "f1", "alice", [1, 6, 9]), ("t2", "f1", "bob", [10, 11])]
    github = {
        ref(1): gh(),
        ref(2): gh("closed", None),
        ref(4): gh("open", repo=OTHER),
        ref(5): gh("closed", "duplicate"),
        ref(6): gh("closed", "completed"),
        ref(7): gh("closed", "not_planned"),
        ref(8): gh("closed", None),
        ref(9): gh(),
        ref(10): gh(),
        ref(11): gh(),
        ref(12): gh(),
    }  # ref(3) has no answer: the read failed
    rulings = [
        ruling("handled", ref(1), "duplicate " + ref(101)),
        ruling("decided", ref(2), "cancelled"),
    ]
    lives = {"task0001": live("task0001", [ALICE])}
    return world(stories, items, tasks, github, lives, rulings)


def test_every_story_of_the_union_gets_exactly_one_outcome_or_one_unresolved_state():
    result = twelve()
    keys = [r["key"] for r in result["stories"]]
    assert len(keys) == len(set(keys)) == 13  # 1 to 12 and the bare number
    outcomes, unresolved = set(VOCAB["story_outcomes"]), set(VOCAB["unresolved_states"])
    for row in result["stories"]:
        assert (row["word"] in outcomes) != (row["word"] in unresolved)
        assert row["unresolved"] == (row["word"] in unresolved)
        assert isinstance(row["rule"], int) and 1 <= row["rule"] <= 12
    assert sum(result["counts"].values()) == 13


def test_the_review_fires_each_rule_once_and_rule_3_twice():
    result = twelve()
    by_rule = {}
    for row in result["stories"]:
        by_rule.setdefault(row["rule"], []).append(row["number"])
    assert {r: sorted(n) for r, n in by_rule.items()} == {
        1: [1],
        2: [2],
        3: [3, 552],
        4: [4],
        5: [5],
        6: [6],
        7: [7],
        8: [8],
        9: [9],
        10: [10],
        11: [11],
        12: [12],
    }
    words = {r["number"]: r["word"] for r in result["stories"]}
    assert (
        words[1] == "handled-elsewhere"
        and words[2] == "cancelled"
        and words[552] == "unknown"
    )
    assert result["unresolved"] == [
        ref(3),
        ref(8),
        "bare:552.md",
    ]  # in the order of the union


def test_the_union_holds_the_handoff_the_mapping_only_issues_and_the_new_plan():
    stories = [prev_row(1, owner="alice")]
    items = [old_item("task0001", [1, 2])]  # #2 is in the mapping but in no handoff row
    tasks = [("t1", "f1", "alice", [3])]  # #3 is only in the new plan
    github = {ref(1): gh(), ref(2): gh("closed", "completed"), ref(3): gh()}
    result = world(
        stories, items, tasks, github, {"task0001": live("task0001", [ALICE])}
    )
    assert [r["number"] for r in result["stories"]] == [1, 2, 3]
    assert [story_row(result, n)["word"] for n in (1, 2, 3)] == [
        "dropped",
        "done",
        "newly-planned",
    ]
    assert (
        story_row(result, 2)["old_item"] == "task0001"
        and story_row(result, 3)["old_item"] is None
    )


def test_a_story_only_in_the_new_plan_has_no_old_item_and_changes_nothing():
    result = world([], [], [("t1", "f1", "bob", [7])], {ref(7): gh()})
    row = story_row(result, 7)
    assert (row["word"], row["rule"], row["old_item"], row["new_task"]) == (
        "newly-planned",
        11,
        None,
        "t1",
    )
    assert result["items"] == []


def test_a_rolled_over_story_carries_the_link_token_of_its_new_task_item():
    stories = [prev_row(10)]
    result = world(
        stories,
        [old_item("task0001", [10])],
        [("t2", "coords", "bob", [10])],
        {ref(10): gh()},
        {"task0001": live("task0001", [ALICE])},
    )
    row = story_row(result, 10)
    assert row["link"] == '<link of ["task", "coords", "bob"]>'
    assert (row["repository"], row["number"], row["word"]) == (
        REPO,
        10,
        "rolled-over-reassigned",
    )
    assert row["new_task"] == "t2" and row["title"] == "story 10"
    assert story_row(world(stories, [], [], {ref(10): gh()}), 10)["link"] is None


def test_a_handled_ruling_keeps_the_key_and_stores_the_destination_beside_it():
    result = world(
        [prev_row(1)],
        [],
        [],
        {ref(1): gh()},
        rulings=[ruling("handled", ref(1), "merged-into " + ref(9, OTHER), by="bob")],
    )
    row = story_row(result, 1)
    assert (row["word"], row["rule"], row["how"], row["destination"]) == (
        "handled-elsewhere",
        1,
        "merged-into",
        ref(9, OTHER),
    )
    assert row["ref"] == ref(1) and row["ruling"]["by"] == "bob"


def test_a_handled_ruling_with_a_how_word_outside_the_vocabulary_is_not_applied():
    result = world(
        [prev_row(1)],
        [],
        [],
        {ref(1): gh()},
        rulings=[ruling("handled", ref(1), "vanished")],
    )
    assert story_row(result, 1)["rule"] == 12


def test_a_transfer_and_a_duplicate_carry_their_how_word():
    github = {ref(4): gh("open", repo=OTHER), ref(5): gh("closed", "duplicate")}
    result = world([prev_row(4), prev_row(5)], [], [], github)
    moved, dup = story_row(result, 4), story_row(result, 5)
    assert (moved["how"], moved["destination"]) == ("moved", ref(4, OTHER))
    assert (dup["how"], dup["destination"]) == ("duplicate", None)


def test_a_transferred_issue_keeps_the_number_it_has_in_its_new_repository():
    # org/source#12 moved to org/destination#99: the destination is #99, never #12
    github = {ref(12): {**gh("open", repo=OTHER), "number": 99}}
    result = world([prev_row(12)], [], [], github)
    row = story_row(result, 12)
    assert (row["word"], row["how"], row["destination"]) == (
        "handled-elsewhere",
        "moved",
        ref(99, OTHER),
    )


def test_the_latest_ruling_of_a_story_wins():
    rulings = [
        ruling("decided", ref(2), "done", n=1),
        ruling("decided", ref(2), "cancelled", n=2),
    ]
    result = world([prev_row(2)], [], [], {ref(2): gh("closed", None)}, rulings=rulings)
    assert story_row(result, 2)["word"] == "cancelled"


def test_a_review_changes_none_of_its_arguments_and_gives_the_same_answer_twice():
    stories = [prev_row(1), prev_row(2)]
    items = [old_item("task0001", [1, 2])]
    args = (
        {"stories": stories, "items": items, "warnings": ["w"]},
        make_plan([("t1", "f1", "alice", [1])]),
        {ref(1): gh(), ref(2): gh("closed", "completed")},
        {
            "tasks": {"task0001": live("task0001", [ALICE])},
            "people": PEOPLE,
            "iteration_key": KEY,
        },
        [ruling("keep", "task0001")],
        VOCAB,
    )
    frozen = copy.deepcopy(args)
    first = rollover.review(*args)
    assert args == frozen
    assert rollover.review(*args) == first
    assert first["warnings"] == ["w"]


def test_a_vocabulary_with_a_missing_list_is_refused():
    with pytest.raises(ValueError):
        rollover.review({}, {}, {}, {}, [], {"story_outcomes": ["done"]})


# ---------------------------------------------------------------- a planned story GitHub shows closed
def test_a_planned_story_closed_on_github_is_done_and_its_old_item_closes():
    result = world(
        [prev_row(1)],
        [old_item("task0001", [1])],
        [("t1", "f1", "bob", [1])],
        {ref(1): gh("closed", "completed")},
        {"task0001": live("task0001", [ALICE])},
    )
    assert (story_row(result, 1)["word"], story_row(result, 1)["rule"]) == ("done", 6)
    assert item_row(result, "task0001")["action"] == "close"
    assert result["closed_planned"] == [{"story": ref(1), "task": "t1"}]


# ---------------------------------------------------------------- unclear, decided rulings and stale rulings
def unclear_world(rulings=()):
    return world(
        [prev_row(2)],
        [old_item("task0002", [2])],
        [],
        {ref(2): gh("closed", None)},
        {"task0002": live("task0002", [ALICE])},
        rulings,
    )


def test_a_story_closed_with_no_reason_is_unclear_and_its_old_item_is_left_until_a_decided_ruling():
    result = unclear_world()
    assert (story_row(result, 2)["word"], story_row(result, 2)["rule"]) == (
        "unclear",
        8,
    )
    left = item_row(result, "task0002")
    assert (
        left["action"] == "leave" and ref(2) in left["reason"] and left["lines"] == []
    )
    assert result["unresolved"] == [ref(2)]

    decided = unclear_world([ruling("decided", ref(2), "done", by="robin")])
    row = story_row(decided, 2)
    assert (row["word"], row["rule"], row["note"]) == ("done", 2, None)
    assert row["ruling"] == {"kind": "decided", "by": "robin", "n": 1}
    assert item_row(decided, "task0002")["action"] == "close"
    assert decided["unresolved"] == []


def test_a_decided_ruling_on_a_story_that_is_not_unclear_is_reported_as_no_longer_applying():
    for answer, rule in (
        (gh("open"), 12),
        (gh("closed", "completed"), 6),
        (gh("closed", "not_planned"), 7),
    ):
        result = world(
            [prev_row(2)],
            [],
            [],
            {ref(2): answer},
            rulings=[ruling("decided", ref(2), "cancelled")],
        )
        row = story_row(result, 2)
        assert (row["rule"], row["note"]) == (rule, "ruling no longer applies")
        assert row["ruling"] is None


# ---------------------------------------------------------------- the previous person (rank 4)
def two_assignees(owner, assignees, plan_person="alice"):
    return world(
        [prev_row(1, owner=owner)],
        [old_item("task0003", [1])],
        [("t1", "f1", plan_person, [1])],
        {ref(1): gh()},
        {"task0003": live("task0003", assignees)},
    )


def test_an_old_item_with_two_assignees_is_matched_by_clickup_user_id():
    # the claim script added a second assignee; the handoff owner text names someone else
    result = two_assignees("Bob Tolliver", [CLAIM, ALICE])
    row = story_row(result, 1)
    assert (row["word"], row["rule"]) == ("rolled-over-unchanged", 9)
    person = row["previous_person"]
    assert (person["person_id"], person["by"], person["clickup_user_id"]) == (
        "alice",
        "user-id",
        ALICE,
    )
    assert (
        person["owner"] == "Bob Tolliver" and person["owner_person_id"] == "bob"
    )  # both kept when they differ


def test_two_planning_people_on_one_item_are_told_apart_by_the_handoff_owner():
    result = two_assignees("alice-ib", [BOB, ALICE])
    person = story_row(result, 1)["previous_person"]
    assert (person["person_id"], person["by"]) == ("alice", "user-id+owner")
    ambiguous = two_assignees("Someone Else", [BOB, ALICE])
    person = story_row(ambiguous, 1)["previous_person"]
    assert (person["person_id"], person["by"]) == (None, "ambiguous")
    assert story_row(ambiguous, 1)["word"] == "rolled-over-reassigned"


def test_the_owner_text_is_used_only_when_no_assignee_matches_and_is_recorded_as_such():
    result = two_assignees("Alice Marsh", [CLAIM])
    person = story_row(result, 1)["previous_person"]
    assert (person["person_id"], person["by"]) == ("alice", "owner")
    gone = two_assignees(
        "Marlo", [CLAIM]
    )  # a person who left: no match, the text is kept
    person = story_row(gone, 1)["previous_person"]
    assert (person["person_id"], person["by"], person["owner"]) == (
        None,
        "owner-text",
        "Marlo",
    )
    assert story_row(gone, 1)["word"] == "rolled-over-reassigned"


def test_a_story_listed_on_a_parent_and_on_its_task_item_is_held_by_the_task_item():
    # the parent comes first in the mapping and has no assignee; the task item is still assigned to the plan's person
    result = world(
        [prev_row(1, owner="")],
        [
            old_item("feat0001", [1], kind="feature"),
            old_item("task0003", [1]),
        ],
        [("t1", "f1", "alice", [1])],
        {ref(1): gh()},
        {"feat0001": live("feat0001"), "task0003": live("task0003", [ALICE])},
    )
    row = story_row(result, 1)
    assert (row["word"], row["old_item"]) == ("rolled-over-unchanged", "task0003")
    assert row["previous_person"]["person_id"] == "alice"


def test_an_item_that_was_not_read_falls_back_to_its_mapping_person():
    result = world(
        [prev_row(1, owner="nobody")],
        [old_item("task0003", [1], person="alice")],
        [("t1", "f1", "alice", [1])],
        {ref(1): gh()},
    )
    person = story_row(result, 1)["previous_person"]
    assert (person["person_id"], person["by"]) == ("alice", "mapping")


# ---------------------------------------------------------------- one case per item action
def lone_item(
    github,
    lives,
    rulings=(),
    comments=None,
    allow=False,
    tasks=(),
    numbers=(1,),
    owner="alice",
):
    return world(
        [prev_row(n, owner=owner) for n in numbers],
        [old_item("task0004", list(numbers))],
        tasks,
        github,
        lives,
        rulings,
        comments=comments,
        allow=allow,
    )


def test_action_close_when_every_story_has_an_outcome_and_none_is_unresolved():
    result = lone_item(
        {ref(1): gh("closed", "completed"), ref(2): gh()},
        {"task0004": live("task0004", [ALICE])},
        numbers=(1, 2),
        tasks=[("t1", "f1", "bob", [2])],
    )
    row = item_row(result, "task0004")
    assert row["action"] == "close" and row["status_write"] is True
    assert row["lines"] == [
        ref(1),
        ref(2),
    ]  # one line per story, and the status goes after the comment


def test_action_leave_when_a_story_is_unknown_or_unclear_and_when_the_item_cannot_be_read():
    unknown = lone_item(
        {}, {"task0004": live("task0004", [ALICE])}
    )  # the GitHub read failed
    assert item_row(unknown, "task0004")["action"] == "leave"
    for answer in ("not_found", "inaccessible", None):
        unread = lone_item(
            {ref(1): gh("closed", "completed")}, {"task0004": answer} if answer else {}
        )
        row = item_row(unread, "task0004")
        assert row["action"] == "leave" and row["status_write"] is False


def test_action_leave_when_the_approver_kept_the_item_and_only_that_item():
    both = world(
        [prev_row(1), prev_row(2)],
        [old_item("task0005", [1]), old_item("task0006", [2])],
        [],
        {ref(1): gh("closed", "completed"), ref(2): gh("closed", "completed")},
        {"task0005": live("task0005", [ALICE]), "task0006": live("task0006", [ALICE])},
        [ruling("keep", "task0005")],
    )
    kept, other = item_row(both, "task0005"), item_row(both, "task0006")
    assert (kept["action"], kept["reason"]) == ("leave", "the approver kept it open")
    assert other["action"] == "close"


def test_action_comment_when_the_item_is_already_closed_and_has_no_marker_of_this_iteration():
    closed = {"task0004": live("task0004", [ALICE], word="Done by hand", kind="done")}
    result = lone_item({ref(1): gh("closed", "completed")}, closed)
    row = item_row(result, "task0004")
    assert row["action"] == "comment" and row["already_closed"] is True
    assert row["status_write"] is False and row["status_step"] == "already-correct"
    assert row["lines"] == [ref(1)]


def test_an_item_closed_by_hand_gets_already_correct_and_no_status_write():
    closed = {"task0004": live("task0004", [ALICE], word="Done by hand", kind="done")}
    # a marker of this iteration, of either kind, means the comment is there: nothing is left to write
    for kind in ("close", "comment"):
        marker = f"Sample-org done.\nSync record: {KEY} {kind} task0004"
        result = lone_item(
            {ref(1): gh("closed", "completed")},
            closed,
            comments={"task0004": ["hi", marker]},
        )
        row = item_row(result, "task0004")
        assert (row["action"], row["status_write"], row["status_step"]) == (
            "already-correct",
            False,
            "already-correct",
        )
    # another task's marker, another iteration's marker, and no comments read do not count
    for comments in (
        {"task0004": [f"Sync record: {KEY} close task0009"]},
        {"task0004": ["Sync record: other-key close task0004"]},
        {},
    ):
        row = item_row(
            lone_item({ref(1): gh("closed", "completed")}, closed, comments=comments),
            "task0004",
        )
        assert row["action"] == "comment"


def test_a_status_type_of_done_or_a_date_closed_reads_closed_although_the_status_word_differs():
    for task in (
        live("task0004", [ALICE], word="to do", kind="done"),
        live("task0004", [ALICE], word="to do", kind="open", closed="1790000000000"),
    ):
        row = item_row(
            lone_item({ref(1): gh("closed", "completed")}, {"task0004": task}),
            "task0004",
        )
        assert (
            row["already_closed"] is True
            and row["action"] == "comment"
            and row["status_write"] is False
        )
    open_row = item_row(
        lone_item(
            {ref(1): gh("closed", "completed")},
            {"task0004": live("task0004", [ALICE], word="Closed")},
        ),
        "task0004",
    )
    assert (
        open_row["already_closed"] is False and open_row["action"] == "close"
    )  # the word alone is not enough


def reassign_world(
    allow=True, rulings=None, plan=None, assignees=(ALICE, CLAIM), extra_closed=False
):
    numbers = (20, 21, 22) if extra_closed else (20, 21)
    github = {ref(20): gh(), ref(21): gh(), ref(22): gh("closed", "completed")}
    rulings = (
        [ruling("reassign", "task0020", by="robin")] if rulings is None else rulings
    )
    plan = plan or [("t2", "f2", "bob", [20, 21])]
    return world(
        [prev_row(n) for n in numbers],
        [old_item("task0020", list(numbers))],
        plan,
        github,
        {"task0020": live("task0020", list(assignees))},
        rulings,
        allow=allow,
    )


def test_action_reassign_adds_the_new_id_and_removes_only_the_previous_persons_id():
    result = reassign_world()
    row = item_row(result, "task0020")
    assert row["action"] == "reassign"
    assert row["reassign"] == {
        "person": "bob",
        "add": [BOB],
        "rem": [ALICE],
    }  # the claim's assignee stays
    assert CLAIM not in row["reassign"]["add"] + row["reassign"]["rem"]
    assert (
        row["status_write"] is False and row["lines"] == []
    )  # no comment and no status change


def test_a_reassign_counts_only_the_open_stories():
    result = reassign_world(extra_closed=True)
    assert item_row(result, "task0020")["action"] == "reassign"


def test_a_reassign_ruling_is_not_applied_by_default_or_without_the_ruling():
    refused = item_row(reassign_world(allow=False), "task0020")
    assert (
        refused["action"] == "leave"
        and "not confirmed" in refused["reason"]
        and refused["reassign"] is None
    )
    assert item_row(reassign_world(rulings=[]), "task0020")["action"] == "close"
    assert rollover.item_action.__defaults__ == (False,)


def test_an_item_whose_open_stories_go_to_two_people_is_never_reassigned():
    result = reassign_world(
        plan=[("t2", "f2", "bob", [20]), ("t3", "f2", "cara", [21])]
    )
    row = item_row(result, "task0020")
    assert row["action"] == "leave" and "more than one person" in row["reason"]


def test_a_reassign_needs_the_previous_person_found_by_user_id_and_a_story_that_continues():
    by_name = reassign_world(
        assignees=(CLAIM,)
    )  # nobody matches by id: only the owner text is left
    assert "ClickUp user id" in item_row(by_name, "task0020")["reason"]
    dropped = reassign_world(
        plan=[("t2", "f2", "bob", [20])]
    )  # #21 is open and not planned: it is dropped
    assert item_row(dropped, "task0020")["action"] == "leave"
    same_person = reassign_world(
        plan=[("t2", "f2", "alice", [20, 21])]
    )  # unchanged is not a reassign
    assert item_row(same_person, "task0020")["action"] == "leave"


def test_no_other_word_than_the_vocabulary_actions_comes_out_and_close_duplicate_is_not_decided_here():
    words = set()
    for result in (
        twelve(),
        reassign_world(),
        unclear_world(),
        lone_item(
            {ref(1): gh("closed", "completed")},
            {"task0004": live("task0004", [ALICE], kind="done")},
        ),
    ):
        words |= {r["action"] for r in result["items"]}
    assert words <= set(VOCAB["old_item_actions"]) | {"already-correct"}
    assert {"close", "comment", "reassign", "leave"} <= words
    # close-duplicate rows come from the duplicate scan of design section 7, not from a story's outcome
    assert "close-duplicate" not in words


def test_an_item_none_of_whose_stories_is_known_is_left():
    item = old_item("task0001", [1])
    live_task = {"task": live("task0001", [ALICE])}
    assert rollover.item_action(item, {}, [], live_task) == (
        "leave",
        "none of its stories is in the previous iteration any more",
    )


# ---------------------------------------------------------------- parents close last
def parent_world(children, subtasks, rulings=(), stories_closed=True):
    """A legacy parent with two mapped task items (#31 and #32), and the subtasks read by id."""
    answer = gh("closed", "completed") if stories_closed else gh("closed", None)
    items = [
        old_item("parent0001", [], kind="legacy-parent"),
        old_item("sub0001", [31], parent="parent0001"),
        old_item("sub0002", [32], parent="parent0001"),
    ]
    lives = {"parent0001": live("parent0001")}
    for cid, closed in children.items():
        lives[cid] = live(cid, [ALICE], kind="done" if closed else "open")
    return world(
        [prev_row(31), prev_row(32)],
        items,
        [],
        {ref(31): answer, ref(32): answer},
        lives,
        rulings,
        subtasks={"parent0001": subtasks} if subtasks is not None else None,
    )


def test_a_parent_closes_last_and_only_when_its_subtasks_read_by_id_are_all_closed():
    subs = [live("sub0001"), live("sub0002")]
    result = parent_world({"sub0001": False, "sub0002": False}, subs)
    # the two children close in this run, so the parent closes after them
    assert [item_row(result, c)["action"] for c in ("sub0001", "sub0002")] == [
        "close",
        "close",
    ]
    parent = item_row(result, "parent0001")
    assert parent["action"] == "close" and parent["status_write"] is True
    assert [r["clickup_id"] for r in result["items"]][
        -1
    ] == "parent0001"  # parents come last

    already = parent_world(
        {"sub0001": True, "sub0002": True},
        [live("sub0001", kind="done"), live("sub0002", kind="done")],
    )
    assert item_row(already, "parent0001")["action"] == "close"


def test_an_open_hand_made_subtask_keeps_the_parent_at_leave():
    hand_made = live("task0099", [CLAIM])  # in no mapping
    result = parent_world(
        {"sub0001": False, "sub0002": False},
        [live("sub0001"), live("sub0002"), hand_made],
    )
    parent = item_row(result, "parent0001")
    assert parent["action"] == "leave" and "1 of its 3 subtasks" in parent["reason"]
    closed = live("task0099", [CLAIM], kind="closed")
    ok = parent_world(
        {"sub0001": False, "sub0002": False}, [live("sub0001"), live("sub0002"), closed]
    )
    assert item_row(ok, "parent0001")["action"] == "close"


def test_a_parent_is_left_when_the_subtask_read_is_not_available_or_a_child_is_left():
    assert (
        item_row(
            parent_world({"sub0001": False, "sub0002": False}, None), "parent0001"
        )["action"]
        == "leave"
    )
    assert (
        item_row(parent_world({"sub0001": False, "sub0002": False}, []), "parent0001")[
            "action"
        ]
        == "leave"
    )
    subs = [live("sub0001"), live("sub0002")]
    unclear = parent_world(
        {"sub0001": False, "sub0002": False}, subs, stories_closed=False
    )
    assert item_row(unclear, "sub0001")["action"] == "leave"
    assert item_row(unclear, "parent0001")["action"] == "leave"


def test_keeping_a_subtask_keeps_its_parent_open():
    subs = [live("sub0001"), live("sub0002")]
    result = parent_world(
        {"sub0001": False, "sub0002": False}, subs, [ruling("keep", "sub0002")]
    )
    assert item_row(result, "sub0001")["action"] == "close"
    assert item_row(result, "sub0002")["action"] == "leave"
    assert item_row(result, "parent0001")["action"] == "leave"


def test_a_parent_closed_by_hand_gets_the_comment_only_and_a_feature_parent_follows_the_same_rule():
    for kind in ("feature", "legacy-parent"):
        item = old_item("parent0001", [], kind=kind)
        closed = {"task": live("parent0001", kind="done"), "subtasks": None}
        assert rollover.item_action(item, {}, [], closed)[0] == "comment"
        opened = {
            "task": live("parent0001"),
            "subtasks": [live("sub0001", kind="closed")],
        }
        assert rollover.item_action(item, {}, [], opened)[0] == "close"


# ---------------------------------------------------------------- no I/O and standard library only
SOURCE = (SCRIPTS / "lib" / "rollover.py").read_text(encoding="utf-8")
IO_MODULES = {
    "os", "io", "sys", "pathlib", "socket", "ssl", "subprocess", "urllib", "http", "shutil",
    "tempfile", "glob", "ftplib", "smtplib", "requests", "importlib", "ctypes", "multiprocessing",
}  # fmt: skip
IO_CALLS = {
    "open", "input", "exec", "eval", "compile", "__import__", "read_text", "read_bytes", "write_text",
    "write_bytes", "urlopen", "connect", "system", "popen", "run", "Popen", "print",
}  # fmt: skip


def test_the_module_imports_only_the_standard_library_and_makes_no_file_or_network_call():
    tree = ast.parse(SOURCE)
    imported = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imported |= {a.name.split(".")[0] for a in node.names}
        elif isinstance(node, ast.ImportFrom):
            assert node.level == 0, "no relative import"
            imported.add((node.module or "").split(".")[0])
    assert imported <= set(sys.stdlib_module_names)
    assert not imported & IO_MODULES
    # json: the link token; hashlib and re: the hand-made task digest and the GitHub-link rule (task 10)
    assert imported == {"hashlib", "json", "re"}
    called = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            fn = node.func
            called.add(fn.id if isinstance(fn, ast.Name) else getattr(fn, "attr", ""))
    assert not called & IO_CALLS


def test_the_module_text_holds_no_dash_character_and_none_of_the_forbidden_words():
    assert chr(0x2014) not in SOURCE and chr(0x2013) not in SOURCE
    assert "CLICKUP_API" + "_TOKEN" not in SOURCE
    assert "src/super" + "claude" not in SOURCE
    assert not re.search(r"\bgh\s+(?:pr|api)(?![\w-])", SOURCE)
    assert "orca " not in SOURCE
