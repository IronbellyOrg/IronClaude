"""Hand-made task detection of ``lib/rollover.py`` (design section 9).

Detection by parent, by link and by assignee, each with a passing case and a negative; the unmapped matches; the ids that
count as mapped (read from real mapping files in a temporary state root); the offers; and that no description text is ever
returned or written. Everything is built here: no ClickUp or GitHub call, and every id, name and url is made up (the rule
of ``idrules.py``). The apply cases ("a hand-made action runs only when its h-<nn> is in the line") are C-3 and not built.
"""

import copy
import hashlib
import json

import pytest

from .loader import DATA, load_lib

rollover = load_lib("rollover")
journal = load_lib("journal")

REPO = "acme-test/app"
OTHER = "acme-test/other"
TEAM = "teamone"
LIST = "list0001"
ELSEWHERE = "list0002"
ALICE, BOB, STRANGER, PREVIOUS, CREATOR = 9000101, 9000102, 9000150, 9000160, 9000170
PEOPLE = {
    "alice": {"clickup_user_id": ALICE, "names": ["Alice Marsh"], "aliases": []},
    "bob": {"clickup_user_id": str(BOB), "names": ["Bob Tolliver"], "aliases": []},
}
STORIES = [
    {"ref": f"{REPO}#12", "url": f"https://github.com/{REPO}/issues/12"},
    {"ref": f"{REPO}#7"},  # no url given: built from the ref
]
SENTINEL = "SENTINEL-text-that-must-never-leave-the-task"


def task(tid, name=None, **fields):
    found = {
        "id": tid,
        "name": name or f"name of {tid}",
        "url": f"https://app.clickup.com/t/{tid}",
        "list": {"id": LIST},
        "status": {"status": "to do", "type": "open"},
        "assignees": [],
        "creator": {"id": CREATOR},
    }
    found.update(fields)
    return found


def run(listing, mapped=(), imports=(), people=PEOPLE, previous=(), **extra):
    return rollover.handmade(
        listing, mapped, imports, [LIST], people, previous, STORIES, **extra
    )


def ids(rows):
    return [r["task_id"] for r in rows]


def row_of(result, tid):
    return next(r for r in result["handmade"] if r["task_id"] == tid)


# ---------------------------------------------------------------- by parent
def test_a_task_under_a_mapped_parent_is_related_by_parent_at_any_depth():
    listing = [
        task("task0010", parent="parent0001"),
        task(
            "task0011", parent="task0010"
        ),  # a grandchild: its parent is hand-made, the grandparent mapped
        task("task0012", parent="task0011"),
    ]
    result = run(listing, mapped=["parent0001"])
    assert [row_of(result, t)["related"] for t in ids(result["handmade"])] == [
        "parent"
    ] * 3


def test_a_task_under_an_unmapped_parent_is_not_related_by_parent():
    listing = [task("task0010", parent="task0011"), task("task0011", parent="task0012")]
    result = run(listing, mapped=["parent0001"])
    assert [r["related"] for r in result["handmade"]] == [None, None]
    assert ids(result["others"]) == ["task0010", "task0011"]


def test_a_parent_loop_in_the_listing_ends():
    listing = [task("task0010", parent="task0011"), task("task0011", parent="task0010")]
    assert [r["related"] for r in run(listing)["handmade"]] == [None, None]


# ---------------------------------------------------------------- by link
def test_a_description_that_links_a_story_relates_the_task_by_link():
    text = f"see https://github.com/{REPO}/issues/12 for the work"
    result = run([task("task0010", description=text)])
    assert row_of(result, "task0010")["related"] == "link"
    assert row_of(result, "task0010")["issues"] == [f"{REPO}#12"]


def test_the_markdown_description_a_custom_field_a_trailing_slash_and_the_case_are_read():
    listing = [
        task(
            "task0010", markdown_description=f"x HTTPS://GITHUB.COM/{REPO}/ISSUES/12/"
        ),
        task(
            "task0011",
            custom_fields=[
                {"name": "x", "value": f"https://github.com/{REPO}/issues/7"},
                {"name": "y", "value": None},
                "not a field",
            ],
        ),
    ]
    result = run(listing)
    assert row_of(result, "task0010")["issues"] == [f"{REPO}#12"]
    assert row_of(result, "task0011")["issues"] == [f"{REPO}#7"]  # a story with no url


def test_a_task_that_links_two_stories_names_both_once_in_story_order():
    text = f"https://github.com/{REPO}/issues/7 and https://github.com/{REPO}/issues/12 and again .../issues/12"
    text += f" https://github.com/{REPO}/issues/12"
    assert row_of(run([task("task0010", description=text)]), "task0010")["issues"] == [
        f"{REPO}#12",
        f"{REPO}#7",
    ]


@pytest.mark.parametrize(
    "text",
    [
        f"https://github.com/{REPO}/issues/123",  # the issue url followed by a digit
        f"https://github.com/{REPO}/issues/120",
        f"https://github.com/{OTHER}/issues/12",  # another repository
        f"https://github.com/{REPO}/pull/12",
        f"{REPO}#12 and issue 12",  # no url at all
        "",
    ],
)
def test_a_text_that_does_not_link_a_story_gives_no_link(text):
    found = row_of(run([task("task0010", description=text)]), "task0010")
    assert (found["related"], found["issues"]) == (None, [])


def test_the_task_name_is_not_read_for_a_link():
    name = f"look at https://github.com/{REPO}/issues/12 and #12"
    assert row_of(run([task("task0010", name)]), "task0010")["related"] is None


# ---------------------------------------------------------------- by assignee
def test_an_open_task_assigned_to_a_person_of_the_team_file_is_related_by_assignee():
    listing = [
        task("task0010", assignees=[{"id": ALICE}]),
        task("task0011", assignees=[BOB]),  # a plain id; the team file holds it as text
        task("task0012", assignees=[{"id": str(STRANGER)}, {"id": ALICE}]),
    ]
    assert [r["related"] for r in run(listing)["handmade"]] == ["assignee"] * 3


def test_an_assignee_read_live_on_an_old_item_of_the_previous_iteration_counts():
    listing = [task("task0010", assignees=[{"id": PREVIOUS}])]
    assert row_of(run(listing), "task0010")["related"] is None
    assert (
        row_of(run(listing, previous=[PREVIOUS]), "task0010")["related"] == "assignee"
    )


def test_a_stranger_gives_no_assignee_relation():
    listing = [task("task0010", assignees=[{"id": STRANGER}]), task("task0011")]
    assert [r["related"] for r in run(listing)["handmade"]] == [None, None]


@pytest.mark.parametrize(
    "fields",
    [
        {"status": {"status": "complete", "type": "closed"}},
        {
            "status": {"status": "shipped", "type": "done"}
        },  # the word differs, the type decides
        {"date_closed": "1700000000000"},
    ],
)
def test_a_closed_task_is_not_related_by_assignee(fields):
    listing = [task("task0010", assignees=[{"id": ALICE}], **fields)]
    assert row_of(run(listing), "task0010")["related"] is None


def test_the_reasons_are_tried_in_the_order_parent_link_assignee():
    assert rollover.RELATED_BY == ("parent", "link", "assignee")
    text = f"https://github.com/{REPO}/issues/12"
    both = task(
        "task0010", parent="parent0001", description=text, assignees=[{"id": ALICE}]
    )
    linked = task("task0011", description=text, assignees=[{"id": ALICE}])
    result = run([both, linked], mapped=["parent0001"])
    assert [r["related"] for r in result["handmade"]] == ["parent", "link"]


def test_a_closed_task_under_a_mapped_parent_is_still_related_by_parent():
    closed = task(
        "task0010", parent="parent0001", status={"status": "x", "type": "closed"}
    )
    assert (
        row_of(run([closed], mapped=["parent0001"]), "task0010")["related"] == "parent"
    )


# ---------------------------------------------------------------- never in changes.json
def test_a_hand_made_task_is_never_in_the_data_that_becomes_changes_json(tmp_path):
    vocabulary = json.loads((DATA / "vocabulary.json").read_text(encoding="utf-8"))
    parent = {
        "item_key": ["feature", "web"],
        "kind": "feature",
        "clickup_id": "parent0001",
        "name": "feature",
        "url": "https://app.clickup.com/t/parent0001",
        "issues": [],
    }
    made_by_hand = task("task0010", parent="parent0001", assignees=[{"id": ALICE}])
    listing = [made_by_hand]
    assert (
        row_of(run(listing, mapped=["parent0001"]), "task0010")["related"] == "parent"
    )
    review = rollover.review(
        {"stories": [], "warnings": [], "items": [parent]},
        {"tasks": [], "stories": []},
        {},
        {
            "tasks": {"parent0001": {"id": "parent0001", "status": {"type": "open"}}},
            "subtasks": {
                "parent0001": [made_by_hand]
            },  # the open hand-made subtask blocks the parent
            "people": PEOPLE,
            "iteration_key": "iter-b",
        },
        [],
        vocabulary,
    )
    assert review["items"][0]["action"] == "leave"
    changes = [  # the shape changes.json takes: one row per item the review acts on
        {"task_id": r["clickup_id"], "action": r["action"]}
        for r in review["items"]
        if r["action"] in ("close", "comment", "reassign")
    ]
    assert "task0010" not in json.dumps(changes) + json.dumps(review)
    # and the hand-made result holds no key of a changes file
    assert set(run(listing)) == {"v", "handmade", "others", "unmapped_matches"}


# ---------------------------------------------------------------- every unmapped task is listed
def test_every_unmapped_task_is_listed_and_none_is_only_counted():
    listing = [task(f"task{n:04d}", f"plain task {n}") for n in range(1, 8)]
    listing.append(task("task0050", parent="parent0001"))
    result = run(listing, mapped=["parent0001"])
    assert ids(result["handmade"]) == [f"task{n:04d}" for n in range(1, 8)] + [
        "task0050"
    ]
    assert ids(result["others"]) == [f"task{n:04d}" for n in range(1, 8)]
    assert result["others"][0] == {
        "task_id": "task0001",
        "name": "plain task 1",
        "url": "https://app.clickup.com/t/task0001",
    }
    assert "offers" not in row_of(result, "task0003")
    assert len(result["others"]) == 7  # a list of entries, not a count


def test_a_task_outside_the_scanned_lists_is_in_no_list_of_the_result():
    listing = [
        task("task0010"),
        task("task0011", list={"id": ELSEWHERE}),
        task("task0012", list=LIST),
    ]
    result = run(listing)
    assert ids(result["handmade"]) == ["task0010", "task0012"]
    assert ids(result["others"]) == ["task0010", "task0012"]
    assert run([task("task0013", list=None)])["handmade"][0]["list"] is None


def test_a_listing_entry_with_no_id_is_skipped_and_the_input_is_not_changed():
    listing = [{"name": "no id"}, "not a task", task("task0010")]
    before = copy.deepcopy(listing)
    assert ids(run(listing)["handmade"]) == ["task0010"]
    assert listing == before


# ---------------------------------------------------------------- an unmapped match is not hand-made
def line_for(slug=TEAM, key="teamone-iteration-4"):
    return journal.recovery_line(slug, key, "task", "web", "alice")


def test_a_task_that_carries_this_teams_recovery_line_is_an_unmapped_match_not_hand_made():
    mine = task("task0010", description=f"text\n{line_for()}\nmore")
    result = run([mine, task("task0011")], team_slug=TEAM)
    assert ids(result["handmade"]) == ["task0011"]
    assert ids(result["others"]) == ["task0011"]
    assert result["unmapped_matches"] == [
        {
            "task_id": "task0010",
            "name": "name of task0010",
            "url": "https://app.clickup.com/t/task0010",
            "list": LIST,
        }
    ]


def test_the_recovery_line_is_read_from_the_markdown_description_and_from_the_recovery_line_field():
    by_markdown = task("task0010", markdown_description=line_for())
    by_field = task("task0011", recovery_line=line_for())
    result = run([by_markdown, by_field], team_slug=TEAM)
    assert result["handmade"] == [] and ids(result["unmapped_matches"]) == [
        "task0010",
        "task0011",
    ]


def test_another_teams_line_or_a_broken_line_leaves_the_task_hand_made():
    listing = [
        task("task0010", description=line_for("otheream")),
        task(
            "task0011",
            description='Sync reference: ["teamone", "k", "task", "web", null]',
        ),  # a task needs a person
        task("task0012", description="Sync reference: [not json"),
        task(
            "task0013",
            description="talks about a Sync reference: in the middle of a line",
        ),
    ]
    result = run(listing, team_slug=TEAM)
    assert ids(result["handmade"]) == ["task0010", "task0011", "task0012", "task0013"]
    assert result["unmapped_matches"] == []


def test_without_a_team_slug_a_recovery_line_of_any_team_is_a_match():
    result = run([task("task0010", description=line_for("otheream"))])
    assert result["handmade"] == [] and ids(result["unmapped_matches"]) == ["task0010"]


def test_the_copy_of_the_recovery_rule_agrees_with_the_journals():
    assert rollover.RECOVERY_PREFIX == journal.RECOVERY_PREFIX
    assert rollover.LINE_KINDS == journal.LINE_KINDS
    texts = [
        journal.recovery_line(TEAM, "k", "feature", "web", None),
        journal.recovery_line(TEAM, "k", "task", "web", "alice"),
        journal.recovery_line(TEAM, "k", "probe", "p", None),
        journal.RECOVERY_PREFIX + '["teamone", "k", "task", "web", null]',
        journal.RECOVERY_PREFIX + '["teamone", "k", "feature", "web", "alice"]',
        journal.RECOVERY_PREFIX + '["teamone", "k", "other", "web", null]',
        journal.RECOVERY_PREFIX + '["teamone", "k", "task"]',
        "no line here",
    ]
    for text in texts:
        parsed = journal.parse_recovery_line(text)
        found = rollover._carries_line(task("task0010", description=text), TEAM)
        assert found == (parsed is not None and parsed[0] == TEAM), text


# ---------------------------------------------------------------- mapped in any iteration is not hand-made
def write_mapping(root, key, items):
    folder = root / key
    folder.mkdir(parents=True)
    (folder / "mapping.json").write_text(
        json.dumps({"schema": journal.SCHEMA, "items": items}), encoding="utf-8"
    )


def test_a_task_mapped_in_any_iteration_a_duplicate_or_an_import_is_not_hand_made(
    tmp_path,
):
    root = tmp_path / "state"
    root.mkdir()
    write_mapping(
        root,
        "teamone-iteration-3",  # an iteration the run does not read
        [
            {"clickup_id": "task0020", "duplicates": [{"clickup_id": "task0021"}]},
            {"clickup_id": "task0022", "duplicates": []},
        ],
    )
    write_mapping(root, "teamone-iteration-4", [{"clickup_id": "task0023"}])
    mapped = journal._mapped_ids(root, {})
    assert {"task0020", "task0021", "task0022", "task0023"} <= mapped
    listing = [task(f"task{n:04d}") for n in (20, 21, 22, 23, 24, 25)]
    result = run(listing, mapped=mapped, imports=["task0024"])
    assert ids(result["handmade"]) == ["task0025"]
    assert result["unmapped_matches"] == []
    # without the other iteration's mapping the same tasks would be hand-made (the check is the state root's)
    assert ids(run(listing, mapped=["task0023"])["handmade"]) == [
        f"task{n:04d}" for n in (20, 21, 22, 24, 25)
    ]


def test_a_mapped_task_is_not_an_unmapped_match_either():
    mine = task("task0010", description=line_for())
    assert run([mine], mapped=["task0010"], team_slug=TEAM)["unmapped_matches"] == []


def test_a_numeric_id_and_a_text_id_are_the_same_id():
    assert run([task(9000555)], mapped=["9000555"])["handmade"] == []
    assert run([task("9000556")], imports=[9000556])["handmade"] == []


# ---------------------------------------------------------------- the offers
def test_offers_hold_only_close_and_comment_with_ids_counted_over_the_whole_listing():
    text = f"https://github.com/{REPO}/issues/12"
    listing = [
        task("task0010", parent="parent0001"),
        task("task0011"),  # not related: no offers, and no id taken
        task("task0012", description=text),
        task("task0013", assignees=[{"id": BOB}]),
    ]
    result = run(listing, mapped=["parent0001"])
    assert [r.get("offers") for r in result["handmade"]] == [
        [{"id": "h-01", "action": "close"}, {"id": "h-02", "action": "comment"}],
        None,
        [{"id": "h-03", "action": "close"}, {"id": "h-04", "action": "comment"}],
        [{"id": "h-05", "action": "close"}, {"id": "h-06", "action": "comment"}],
    ]
    assert rollover.HANDMADE_OFFERS == ("close", "comment")
    given = [o["action"] for r in result["handmade"] for o in r.get("offers", [])]
    assert set(given) == {"close", "comment"}
    for word in ("reassign", "rename", "move", "delete", "edit", "tag"):
        assert word not in json.dumps(result)


def test_the_action_ids_stay_unique_past_nine_tasks():
    listing = [task(f"task{n:04d}", parent="parent0001") for n in range(1, 13)]
    offered = [
        o["id"]
        for r in run(listing, mapped=["parent0001"])["handmade"]
        for o in r["offers"]
    ]
    assert offered[:3] == ["h-01", "h-02", "h-03"] and offered[-1] == "h-24"
    assert len(set(offered)) == 24


# ---------------------------------------------------------------- what a row holds
def test_a_row_holds_exactly_the_named_fields():
    listing = [
        task(
            "task0010",
            parent="parent0001",
            description="plain text",
            assignees=[{"id": ALICE}, {"id": str(BOB)}, {"id": ALICE}],
            status={"status": "in progress", "type": "custom"},
            creator={"id": str(CREATOR)},
        )
    ]
    found = row_of(run(listing, mapped=["parent0001"]), "task0010")
    assert set(found) == {
        "task_id", "name", "url", "parent_clickup_id", "list", "status", "assignee_ids",
        "creator_id", "desc_sha256", "issues", "related", "offers",
    }  # fmt: skip
    assert found["parent_clickup_id"] == "parent0001" and found["list"] == LIST
    assert found["status"] == "in progress"
    assert found["assignee_ids"] == [ALICE, BOB] and found["creator_id"] == CREATOR
    assert found["desc_sha256"] == hashlib.sha256(b"plain text").hexdigest()
    assert (
        row_of(run([task("task0011", status="open", creator=None)]), "task0011")[
            "creator_id"
        ]
        is None
    )
    assert (
        row_of(run([task("task0012")]), "task0012")["desc_sha256"]
        == hashlib.sha256(b"").hexdigest()
    )


# ---------------------------------------------------------------- the description never leaves the task
def test_the_description_text_appears_in_no_returned_value_and_no_file_written(
    tmp_path,
):
    link = f"https://github.com/{REPO}/issues/12"
    listing = [
        task("task0010", description=f"{SENTINEL} {link}"),
        task(
            "task0011", markdown_description=f"{SENTINEL}-markdown", parent="parent0001"
        ),
        task("task0012", custom_fields=[{"value": f"{SENTINEL}-field {link}"}]),
        task("task0013", description=f"{SENTINEL}-plain", assignees=[{"id": ALICE}]),
        task("task0014", description=f"{SENTINEL}-match\n{line_for()}"),
    ]
    result = run(listing, mapped=["parent0001"], team_slug=TEAM)
    assert [r["related"] for r in result["handmade"]] == [
        "link",
        "parent",
        "link",
        "assignee",
    ]
    text = json.dumps(result)
    assert SENTINEL not in text and "SENTINEL" not in text
    written = tmp_path / "handmade.json"
    written.write_text(json.dumps(result, indent=2), encoding="utf-8")
    assert SENTINEL not in written.read_text(encoding="utf-8")
    assert SENTINEL not in repr(result)
    # only the digest of the text is kept, and it changes with the text
    digests = {r["task_id"]: r["desc_sha256"] for r in result["handmade"]}
    assert (
        digests["task0010"] == hashlib.sha256(f"{SENTINEL} {link}".encode()).hexdigest()
    )
    assert len(set(digests.values())) == 4
