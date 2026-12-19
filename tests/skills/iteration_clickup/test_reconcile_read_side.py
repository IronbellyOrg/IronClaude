"""The read side of the reconcile and the unmapped-match search of ``lib/journal.py`` (design section 7).

Every test works in ``tmp_path`` and passes a listing it built itself: nothing here reads ClickUp, sends a request or
resends a create. ``read_back`` is a plain callable the test owns. The journal, the mapping and the recovery line are in
``test_mapping_journal.py``.
"""

import hashlib
import inspect
import json
import re

import pytest

from .journal_kit import (
    EARLIER,
    FEATURE,
    KEY,
    PROBE,
    RUN,
    SECOND,
    TASK,
    TEAM,
    ReadBack,
    ev,
    install_clock,
    intent,
    iteration_dir,
    journal,
    line_for,
    make_root,
    state,
    task,
    write_journal,
)

FACTS = {"run": RUN}
NAME = "Name of coordinators-dana"
SECOND_NAME = "Name of coordinators-robin"
EARLY = "1797990000000"
LATE = "1798000000000"
EARLY_ISO = "2026-12-23T01:40:00Z"
LATE_ISO = "2026-12-23T04:26:40Z"
HEADER = "\t".join(state.RULINGS_HEADER)


@pytest.fixture
def root(tmp_path):
    return make_root(tmp_path)


@pytest.fixture
def it(root):
    return iteration_dir(root)


@pytest.fixture(autouse=True)
def clock(monkeypatch):
    install_clock(monkeypatch)


def words(folder):
    return [e["ev"] for e in journal.events(folder)]


def raw(folder):
    return (folder / "journal.jsonl").read_bytes()


def mine(task_id="task0002", created=LATE, **extra):
    """A task as the listing shows it for the open create of ``TASK``: its name, its parent and its recovery line."""
    return task(
        task_id, NAME, parent="task0001", line=line_for(TASK), created=created, **extra
    )


def open_create(
    folder, key=TASK, action="1:p-03", unknown=False, iteration=KEY, **extra
):
    journal.append(folder, intent(key, action, iteration=iteration, **extra))
    if unknown:
        journal.append(folder, ev("unknown", key, action, reason="timeout"))


def ruling(n, value, key=TASK, kind="adopt"):
    """A row as ``state.read_rulings`` returns it (only the keys the reconcile reads)."""
    return {
        "n": n,
        "kind": kind,
        "key": json.dumps(key),
        "value": value,
        "quoted": f"{kind} {json.dumps(key)} {value}",
        "channel": "chat",
        "relayed_by": "",
        "by": "robin",
    }


def sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def mapping_of(folder):
    return json.loads((folder / "mapping.json").read_text(encoding="utf-8"))


# ---------------------------------------------------------------- exactly one task carries the line
def test_one_match_is_adopted_and_read_back_with_zero_further_events(it):
    open_create(it)
    found = mine()
    stranger = task("task0003", "Another task", line=line_for(SECOND))
    back = ReadBack([found])
    result = journal.reconcile(it, [found, stranger], [], FACTS, back)
    assert result == [
        {
            "iteration": KEY,
            "item_key": TASK,
            "outcome": "adopted",
            "clickup_id": "task0002",
            "found_by": "recovery-line",
            "verified": True,
            "duplicates": [],
        }
    ]
    assert words(it) == ["intent", "created", "verified"]
    _, made, checked = journal.events(it)
    assert (made["clickup_id"], made["url"], made["found_by"]) == (
        "task0002",
        found["url"],
        "recovery-line",
    )
    assert (made["action"], made["run"], made["item_key"]) == ("1:p-03", RUN, TASK)
    assert checked["live_name_sha256"] == sha(NAME)
    assert checked["live_desc_sha256"] == sha(found["markdown_description"])
    assert (checked["status"], checked["assignee_ids"]) == ("to do", [9000001])
    assert back.calls == ["task0002"]
    item = mapping_of(it)["items"][0]
    assert (item["state"], item["clickup_id"]) == ("verified", "task0002")
    # a second run finds nothing open: no event, no read
    before = raw(it)
    assert journal.reconcile(it, [found, stranger], [], FACTS, back) == []
    assert raw(it) == before and back.calls == ["task0002"]


def test_an_item_the_run_marked_unknown_is_adopted_the_same_way(it):
    open_create(it, unknown=True)
    result = journal.reconcile(it, [mine()], [], FACTS, ReadBack([mine()]))
    assert [r["outcome"] for r in result] == ["adopted"]
    assert words(it) == ["intent", "unknown", "created", "verified"]


def test_a_task_that_does_not_read_back_is_adopted_but_not_verified(it):
    open_create(it)
    result = journal.reconcile(it, [mine()], [], FACTS, ReadBack())
    assert (result[0]["outcome"], result[0]["verified"]) == ("adopted", False)
    assert words(it) == ["intent", "created"]
    assert mapping_of(it)["items"][0]["state"] == "created"
    before = raw(it)
    assert (
        journal.reconcile(it, [mine()], [], FACTS, ReadBack()) == []
    )  # settled: the apply side verifies it later
    assert raw(it) == before


# ---------------------------------------------------------------- two or more carry it
def two_matches():
    return [mine("task0002", LATE), mine("task0003", EARLY)]


def test_two_matches_are_the_wait_finding_and_append_nothing(it):
    open_create(it)
    before = raw(it)
    back = ReadBack(two_matches())
    (result,) = journal.reconcile(it, two_matches(), [], FACTS, back)
    assert result["outcome"] == "ambiguous" and result["code"] == "E-CLK-AMBIGUOUS"
    assert result[
        "tasks"
    ] == [  # oldest first, each with its id, link and creation time
        {
            "clickup_id": "task0003",
            "url": "https://app.clickup.com/t/task0003",
            "name": NAME,
            "created": EARLY_ISO,
        },
        {
            "clickup_id": "task0002",
            "url": "https://app.clickup.com/t/task0002",
            "name": NAME,
            "created": LATE_ISO,
        },
    ]
    assert result["ruling"] == 'adopt ["task", "coordinators", "dana"] <task id>'
    assert raw(it) == before and back.calls == []
    assert not (it / "mapping.json").exists()


def test_a_wait_leaves_the_item_open_so_the_next_run_asks_again(it):
    open_create(it)
    first = journal.reconcile(it, two_matches(), [], FACTS, ReadBack())
    again = journal.reconcile(it, two_matches(), [], FACTS, ReadBack())
    assert first == again and words(it) == ["intent"]


def test_an_adopt_ruling_keeps_one_task_and_journals_the_others_duplicate(it):
    open_create(it)
    back = ReadBack(two_matches())
    row = ruling(2, "task0003")
    (result,) = journal.reconcile(it, two_matches(), [row], FACTS, back)
    assert (result["outcome"], result["clickup_id"], result["found_by"]) == (
        "adopted",
        "task0003",
        "adopt",
    )
    assert (result["verified"], result["duplicates"]) == (True, ["task0002"])
    assert words(it) == ["intent", "adopted", "duplicate", "verified"]
    _, adopted, dup, checked = journal.events(it)
    assert (adopted["clickup_id"], adopted["action"], adopted["quoted"]) == (
        "task0003",
        "ruling:2",
        row["quoted"],
    )
    assert (dup["duplicate_id"], dup["action"], dup["quoted"]) == (
        "task0002",
        "ruling:2",
        row["quoted"],
    )
    assert checked["action"] == "ruling:2"
    item = mapping_of(it)["items"][0]
    assert (item["state"], item["clickup_id"]) == ("verified", "task0003")
    assert [
        (d["clickup_id"], d["ruling"], d["closed_at"]) for d in item["duplicates"]
    ] == [("task0002", "ruling:2", None)]
    # the duplicate now counts as mapped, so it is no unmapped match
    found = journal.unmapped_matches(two_matches(), it.parent, [], [], TEAM)
    assert found == []
    before = raw(it)
    assert (
        journal.reconcile(it, two_matches(), [row], FACTS, back) == []
        and raw(it) == before
    )


def test_an_adopt_ruling_for_a_task_that_is_not_in_the_listing_changes_nothing(it):
    open_create(it)
    before = raw(it)
    (result,) = journal.reconcile(
        it, two_matches(), [ruling(2, "task0009")], FACTS, ReadBack()
    )
    assert (result["outcome"], result["clickup_id"]) == (
        "ruling-task-not-found",
        "task0009",
    )
    assert raw(it) == before


def test_the_latest_adopt_ruling_for_the_item_wins_and_other_items_rulings_are_ignored(
    it,
):
    open_create(it)
    rows = [
        ruling(1, "task0002"),
        ruling(2, "task0005", key=SECOND),
        ruling(3, "task0003"),
        ruling(4, "task0002", kind="handled"),
    ]
    (result,) = journal.reconcile(
        it, two_matches(), rows, FACTS, ReadBack(two_matches())
    )
    assert result["clickup_id"] == "task0003"


def test_an_adopt_ruling_may_name_a_task_with_the_exact_name_and_no_line(it):
    open_create(it)
    named = task("task0004", NAME, parent="task0001")  # no recovery line
    (result,) = journal.reconcile(
        it, [named], [ruling(1, "task0004")], FACTS, ReadBack([named])
    )
    assert (result["outcome"], result["found_by"], result["duplicates"]) == (
        "adopted",
        "adopt",
        [],
    )
    assert words(it) == ["intent", "adopted", "verified"]


# ---------------------------------------------------------------- none carries it
def test_no_match_keeps_the_item_unknown_and_lists_the_candidates(it):
    open_create(it)
    journal.append(
        it, ev("created", SECOND, "1:p-04", clickup_id="task0005")
    )  # a mapping holds this id
    listing = [
        task(
            "task0004", NAME, parent="task0001"
        ),  # the exact name and parent, no line: a candidate
        task("task0006", NAME, parent="task0007"),  # another parent
        task("task0008", "Other name", parent="task0001"),  # another name
        task("task0005", NAME, parent="task0001"),  # exact, but a mapping holds its id
        task("task0010", NAME + " twin", parent="task0001", line=line_for(SECOND)),
    ]
    back = ReadBack(listing)
    (result,) = journal.reconcile(it, listing, [], FACTS, back)
    assert (result["outcome"], result["item_key"]) == ("unknown", TASK)
    assert [c["clickup_id"] for c in result["candidates"]] == ["task0004"]
    assert re.fullmatch(r"2027-01-04T09:30:\d\dZ", result["search"]["at"])
    assert {k: v for k, v in result["search"].items() if k != "at"} == {
        "scope": ["list0001"],
        "matches": 0,
        "candidates": 1,
    }
    assert words(it) == [
        "intent",
        "created",
        "unknown",
    ]  # one unknown event, and nothing adopted
    assert back.calls == []
    assert [i["state"] for i in mapping_of(it)["items"]] == ["unknown", "created"]
    # the next run lists it again and writes nothing more
    before = raw(it)
    (again,) = journal.reconcile(it, listing, [], FACTS, back)
    assert (again["outcome"], [c["clickup_id"] for c in again["candidates"]]) == (
        "unknown",
        ["task0004"],
    )
    assert raw(it) == before


def test_a_task_with_the_exact_name_and_no_recovery_line_is_never_adopted(it):
    open_create(it)
    listing = [task("task0004", NAME, parent="task0001")]
    (result,) = journal.reconcile(it, listing, [], FACTS, ReadBack(listing))
    assert result["outcome"] == "unknown"
    assert "created" not in words(it) and "adopted" not in words(it)


def test_the_search_record_names_the_scope_the_caller_gives(it):
    open_create(it)
    (result,) = journal.reconcile(
        it, [], [], {"run": RUN, "scope": ["list0001", "list0002"]}, ReadBack()
    )
    assert result["search"]["scope"] == ["list0001", "list0002"]
    assert result["candidates"] == []


def test_a_feature_item_has_no_parent_so_a_candidate_has_none_either(it):
    open_create(it, FEATURE, "1:p-01")
    listing = [
        task("task0004", "Name of coordinators"),
        task("task0006", "Name of coordinators", parent="task0007"),
    ]
    (result,) = journal.reconcile(it, listing, [], FACTS, ReadBack())
    assert [c["clickup_id"] for c in result["candidates"]] == ["task0004"]


# ---------------------------------------------------------------- every iteration under the state root
def test_a_task_of_an_earlier_iterations_open_create_is_settled_in_its_own_journal(
    root, it
):
    earlier = iteration_dir(root, EARLIER)
    open_create(earlier, TASK, "7:p-03", iteration=EARLIER)
    open_create(it, SECOND, "1:p-04")
    theirs = task("task0020", NAME, parent="task0001", line=line_for(TASK, EARLIER))
    back = ReadBack([theirs])
    results = journal.reconcile(it, [theirs], [], FACTS, back)
    by_iteration = {r["iteration"]: r for r in results}
    assert (
        by_iteration[EARLIER]["outcome"] == "adopted"
        and by_iteration[KEY]["outcome"] == "unknown"
    )
    assert words(earlier) == ["intent", "created", "verified"]
    assert (
        journal.events(earlier)[1]["action"] == "7:p-03"
        and journal.events(earlier)[1]["run"] == RUN
    )
    assert words(it) == [
        "intent",
        "unknown",
    ]  # this iteration's journal holds nothing of the other
    assert mapping_of(earlier)["items"][0]["clickup_id"] == "task0020"
    assert back.calls == ["task0020"]


def test_another_iterations_adopt_ruling_comes_from_its_own_rulings_file(root, it):
    earlier = iteration_dir(root, EARLIER)
    open_create(earlier, TASK, "7:p-03", iteration=EARLIER)
    listing = [
        task("task0020", NAME, parent="task0001", line=line_for(TASK, EARLIER)),
        task(
            "task0021",
            NAME,
            parent="task0001",
            line=line_for(TASK, EARLIER),
            created=EARLY,
        ),
    ]
    key = json.dumps(TASK)
    row = "\t".join(
        [
            "2027-01-04T10:00:00Z",
            RUN,
            "adopt",
            key,
            "task0021",
            "adopt it",
            "chat",
            "",
            "robin",
        ]
    )
    (earlier / "rulings.tsv").write_text(HEADER + "\n" + row + "\n", encoding="utf-8")
    wrong = [
        ruling(1, "task0020")
    ]  # this run's rulings never apply to the earlier iteration
    (result,) = journal.reconcile(it, listing, wrong, FACTS, ReadBack(listing))
    assert (result["iteration"], result["clickup_id"], result["duplicates"]) == (
        EARLIER,
        "task0021",
        ["task0020"],
    )
    assert words(earlier) == ["intent", "adopted", "duplicate", "verified"]
    assert journal.events(earlier)[1]["action"] == "ruling:1"


NOT_OPEN = {
    "a create that never left the process": [
        intent(TASK),
        ev("failed", reason="not-sent"),
    ],
    "a create the rate limit refused": [
        intent(TASK),
        ev("failed", reason="rate_limited"),
    ],
    "a create ClickUp refused": [intent(TASK), ev("failed", reason="http_400")],
    "a recreate that was ruled but not yet sent": [
        intent(TASK),
        ev("unknown", reason="timeout"),
        ev("released", quoted="recreate"),
    ],
    "a created item": [intent(TASK), ev("created", clickup_id="task0002")],
    "a verified item": [
        intent(TASK),
        ev("created", clickup_id="task0002"),
        ev("verified"),
    ],
    "an unknown that came after the task was created": [
        intent(TASK),
        ev("created", clickup_id="task0002"),
        ev("unknown", reason="timeout"),
    ],
    "a close that has no answer": [
        intent(TASK),
        ev("created", clickup_id="task0002"),
        ev("verified"),
        ev("intent", op="close"),
    ],
    "a comment that has no answer": [
        ev("imported", clickup_id="task0002"),
        ev("intent", op="comment"),
    ],
    "a task item imported without a create": [ev("imported", clickup_id="task0002")],
    "an item whose first event is unknown": [ev("unknown", reason="timeout")],
}


@pytest.mark.parametrize("why", sorted(NOT_OPEN))
def test_only_an_open_create_is_reconciled(it, why):
    write_journal(it, NOT_OPEN[why])
    before = raw(it)
    assert journal.reconcile(it, [mine()], [], FACTS, ReadBack([mine()])) == []
    assert raw(it) == before and not (it / "mapping.json").exists()


def test_a_journal_that_cannot_be_read_stops_the_reconcile_before_anything_is_written(
    root, it
):
    open_create(it)
    broken = iteration_dir(root, EARLIER)
    (broken / "journal.jsonl").write_bytes(b"{not json\n")
    before = raw(it)
    with pytest.raises(state.StateError) as caught:
        journal.reconcile(it, [mine()], [], FACTS, ReadBack([mine()]))
    assert (caught.value.code, caught.value.iteration) == (
        "E-CLK-STATE-INVALID",
        EARLIER,
    )
    assert raw(it) == before


def test_a_create_intent_with_no_readable_recovery_line_is_refused(it):
    bad = {**intent(TASK), "recovery_line": "nothing here"}
    write_journal(it, [bad])
    with pytest.raises(state.StateError) as caught:
        journal.reconcile(it, [mine()], [], FACTS, ReadBack())
    assert caught.value.code == "E-CLK-STATE-INVALID" and caught.value.iteration == KEY


def test_the_reconcile_never_resends_and_its_only_read_is_the_callable_it_is_given(it):
    assert list(inspect.signature(journal.reconcile).parameters) == [
        "iter_dir",
        "listing",
        "rulings",
        "facts",
        "read_back",
    ]
    open_create(it)
    reads = []
    journal.reconcile(it, [mine()], [], FACTS, lambda task_id: reads.append(task_id))
    assert reads == [
        "task0002"
    ]  # one read for the one adoption, nothing else asked of anyone
    assert words(it) == [
        "intent",
        "created",
    ]  # a read that gives nothing leaves the item created, not verified


# ---------------------------------------------------------------- the pre-create search
def populated(root):
    """KEY has a verified task item; EARLIER has a mapping file only; the probe journal holds one scratch task."""
    folder = iteration_dir(root)
    for event in (intent(TASK), ev("created", clickup_id="task0002"), ev("verified")):
        journal.append(folder, event)
    earlier = iteration_dir(root, EARLIER)
    (earlier / "mapping.json").write_text(
        json.dumps(
            {
                "schema": journal.SCHEMA,
                "items": [
                    {
                        "clickup_id": "task0005",
                        "duplicates": [{"clickup_id": "task0006"}],
                    }
                ],
            }
        ),
        encoding="utf-8",
    )
    probe = root / "_probe"
    write_journal(
        probe,
        [
            ev(
                "intent",
                PROBE,
                "probe:create",
                op="create",
                recovery_line=line_for(PROBE),
            ),
            ev("created", PROBE, "probe:create", clickup_id="task0900"),
        ],
    )
    return folder


def test_a_task_no_record_names_is_an_unmapped_match_and_every_named_id_is_not(root):
    populated(root)
    here = line_for(TASK)
    listing = [
        task("task0002", NAME, parent="task0001", line=here),  # in the journal
        task(
            "task0005", "Whatever", line=line_for(FEATURE, EARLIER)
        ),  # in a mapping file
        task(
            "task0006", "Whatever", line=line_for(FEATURE, EARLIER)
        ),  # a duplicate in a mapping file
        task(
            "task0007", "Whatever", line=line_for(FEATURE, EARLIER)
        ),  # named by an imported receipt
        task(
            "task0900", "Scratch", line=line_for(PROBE)
        ),  # the probe's scratch task, moved into the list
        task(
            "task0010", "Stray", line=line_for(SECOND, "teamone-iteration-5")
        ),  # this team's line, no record
        task(
            "task0011", "Stray", line=line_for(SECOND).replace(TEAM, "othersquad")
        ),  # another team's line
        task("task0012", "Unrelated"),
    ]
    found = journal.unmapped_matches(listing, root, ["task0007"], [], TEAM)
    assert [(m["clickup_id"], m["found_by"], m["item_key"]) for m in found] == [
        ("task0010", "recovery-line", SECOND)
    ]
    assert (
        found[0]["url"] == "https://app.clickup.com/t/task0010"
        and found[0]["created"] == LATE_ISO
    )


def test_a_probe_scratch_task_is_a_match_only_when_the_probe_journal_does_not_name_it(
    root,
):
    populated(root)
    scratch = task("task0900", "Scratch", line=line_for(PROBE))
    assert journal.unmapped_matches([scratch], root, [], [], TEAM) == []
    (root / "_probe" / "journal.jsonl").unlink()
    assert [
        m["clickup_id"] for m in journal.unmapped_matches([scratch], root, [], [], TEAM)
    ] == ["task0900"]


def test_a_task_with_the_planned_name_under_the_planned_parent_is_a_match_without_a_line(
    root,
):
    populated(root)
    desired = [
        {"item_key": TASK, "name": NAME, "parent_clickup_id": "task0001"},
        {
            "item_key": FEATURE,
            "name": "Name of coordinators",
            "parent_clickup_id": None,
        },
    ]
    listing = [
        task("task0030", NAME, parent="task0001"),
        task("task0031", NAME, parent="task0099"),  # another parent
        task(
            "task0032", "Name of coordinators", parent="task0098"
        ),  # no parent condition for this row
        task("task0033", "Another name", parent="task0001"),
        task("task0002", NAME, parent="task0001"),  # the mapped one
    ]
    found = journal.unmapped_matches(listing, root, [], desired, TEAM)
    assert [(m["clickup_id"], m["found_by"], m["item_key"]) for m in found] == [
        ("task0030", "name", TASK),
        ("task0032", "name", FEATURE),
    ]


def test_an_empty_state_root_proves_nothing_so_every_live_item_is_a_match(root):
    live = [
        task("task0040", NAME, parent="task0001", line=line_for(TASK)),
        task("task0041", NAME, parent="task0001"),
    ]
    desired = [{"item_key": TASK, "name": NAME, "parent_clickup_id": "task0001"}]
    found = journal.unmapped_matches(live, root, [], desired, TEAM)
    assert [(m["clickup_id"], m["found_by"]) for m in found] == [
        ("task0040", "recovery-line"),
        ("task0041", "name"),
    ]
    # the paired passing case: the mapping present, nothing unmapped
    folder = iteration_dir(root)
    journal.append(folder, intent(TASK))
    journal.append(folder, ev("created", TASK, clickup_id="task0040"))
    journal.append(folder, ev("created", SECOND, "1:p-04", clickup_id="task0041"))
    assert journal.unmapped_matches(live, root, [], desired, TEAM) == []


def test_a_state_root_that_cannot_be_read_is_refused_not_taken_as_empty(root):
    folder = iteration_dir(root)
    (folder / "journal.jsonl").write_bytes(b"{not json\n")
    with pytest.raises(state.StateError) as caught:
        journal.unmapped_matches([mine()], root, [], [], TEAM)
    assert (caught.value.code, caught.value.iteration) == ("E-CLK-STATE-INVALID", KEY)
    (folder / "journal.jsonl").unlink()
    (folder / "mapping.json").write_text('{"schema": "other/9"}', encoding="utf-8")
    with pytest.raises(state.StateError):
        journal.unmapped_matches([mine()], root, [], [], TEAM)
    with pytest.raises(state.StateError):
        journal.unmapped_matches([mine()], root / "absent", [], [], TEAM)


def test_the_search_takes_no_client(root):
    names = list(inspect.signature(journal.unmapped_matches).parameters)
    assert names == ["listing", "state_root", "imports", "desired", "team_slug"]
