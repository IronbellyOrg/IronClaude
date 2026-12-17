"""Drift, the read side (design 7 "Unknown creates, missing items and ``recreate``", 11.2 rows "A text of this skill's
item edited by hand" and "A mapped item not found, or not readable"; test list of design 16, ``test_drift.py``).

Built here, in increment C-1: what a mapped item that cannot be read, or whose text a person edited, does to the preview.
The ``read`` verb reads each mapped id the listing lacks directly; a not found answer is ``missing`` and a refused one is
``inaccessible``. Each keeps its mapping entry, is no create row and no change row, and is listed in part 4 with its state.
A text edited by hand (the live hash is not the one the mapping holds) is a finding and never a row.

NOT BUILT here (increments C-2 and C-3, which write to ClickUp): the write-time cases of design 16, that is drift at
apply (the read before each ``PUT`` or comment shows a status, assignee, name, parent or description that is neither the
value seen at preview nor the wanted one: ``drift`` event with both values, nothing sent, a dependent row not attempted),
``already-correct`` on the read before a write, the ``recreate`` ruling that replaces a ``missing`` item, and the
``E-CLK-DRIFT`` finding of ``finish``. Every id, name and url is made up.
"""

import json

import pytest

from .fake_clickup import Response
from .journal_kit import install_clock
from .loader import load_lib
from .preview_kit import (
    ALPHA,
    CERI,
    DESC,
    LISTING,
    RHEA,
    TOKEN,
    WEB,
    Gh,
    ctask,
    github_ok,
    imported,
    made,
    make,
)

api = load_lib("clickup_api")
journal = load_lib("journal")
state = load_lib("state")


@pytest.fixture(autouse=True)
def clock(monkeypatch):
    install_clock(monkeypatch)
    monkeypatch.setenv(api.TOKEN_VARIABLE, TOKEN)


def answers(mapping):
    """The ``GET /task/{id}`` route: a task id to a task dict or a ``Response``."""

    def answer(request):
        return mapping[request["path"].rsplit("/", 1)[1]]

    return {
        ("GET", "/task/{task_id}"): answer,
        LISTING: {"tasks": [], "last_page": True},
    }


def world(tmp_path, capsys, found):
    """Items already made for Ceri (by the skill) and Rhea (imported); the listing shows nobody and a direct read of each
    id answers as ``found`` says. The read verb makes the snapshot, then ``derive``, ``fill`` and ``preview`` follow."""
    kit = make(tmp_path, capsys, routes=answers(found), gh=Gh())
    assert kit.derive().code == 0
    ceri, rhea = kit.item(CERI), kit.item(RHEA)
    kit.own_journal(
        made(CERI, "task0302", ceri["name"], ceri["issues"], "ceri", None)
        + [
            imported(
                RHEA,
                "task0303",
                name="A hand-written name",
                person_id="rhea",
                issues=rhea["issues"],
            )
        ]
    )
    return kit


def test_a_mapped_item_read_as_not_found_is_missing_and_one_refused_is_inaccessible(
    tmp_path, capsys
):
    kit = world(
        tmp_path,
        capsys,
        {
            "task0302": Response({"err": "Task not found"}, 404),
            "task0303": Response({"err": "no access"}, 403),
        },
    )
    done = kit.runner.run("read", "--run", str(kit.run_dir))
    assert done.code == 0 and "missing=1 inaccessible=1" in done.line
    rows = {r["id"]: r for r in kit.load("live/clickup-2.json")["tasks"]}
    assert (rows["task0302"]["read"], rows["task0303"]["read"]) == (
        "missing",
        "inaccessible",
    )
    mapping_before = kit.run.iteration_dir / "mapping.json"
    held = {
        "mapping": mapping_before.read_bytes(),
        "journal": (kit.run.iteration_dir / "journal.jsonl").read_bytes(),
    }
    done = kit.to_preview()
    assert " creates=3 " in done.line and " findings=2 " in done.line
    desired = kit.desired()
    states = {
        i["key"][-1]: i["mapping"]["state"] for i in desired["items"] if i["mapping"]
    }
    assert states == {"ceri": "missing", "rhea": "inaccessible"}
    assert {
        i["key"][-1]: i["mapping"]["origin"] for i in desired["items"] if i["mapping"]
    } == {
        "ceri": "skill",
        "rhea": "imported",
    }
    # neither is a create row, and neither is a change row; the others are creates as before
    data = kit.load("preview.json")
    assert [r["item_key"] for r in data["rows"]] == [
        ALPHA,
        ["feature", "beta"],
        ["task", "beta", "wren"],
    ]
    assert CERI not in data["unchanged"] and RHEA not in data["unchanged"]
    assert kit.load("changes.json")["rows"] == []
    assert kit.codes()["rollover"] is None
    # each keeps its mapping entry: the journal and the mapping were not touched
    assert mapping_before.read_bytes() == held["mapping"]
    assert (kit.run.iteration_dir / "journal.jsonl").read_bytes() == held["journal"]
    kept = {
        tuple(i["item_key"]): i["clickup_id"]
        for i in json.loads(held["mapping"])["items"]
    }
    assert kept[tuple(CERI)] == "task0302" and kept[tuple(RHEA)] == "task0303"
    # both are in part 4 with what the read returned, and nothing offers a replacement
    part_4 = kit.read("preview.md").split("## Part 4")[1]
    assert (
        "(ClickUp id task0302): its read answered not found. The skill keeps its record and creates nothing in its place"
        in part_4
    )
    assert "(ClickUp id task0303): its read answered refused." in part_4
    assert (
        "a replacement needs a recreate ruling, which is not built in this version"
        in part_4
    )
    assert part_4.count("ClickUp id task03") == 2
    # a missing or refused read is no proof of deletion and plans no create under the item's name
    assert "Row p-0" in kit.read("preview.md")
    assert not any("task0302" in r["body"]["name"] for r in data["rows"])
    assert kit.runner.fake.writes() == []


def test_a_missing_item_is_never_planned_again_even_when_the_listing_would_show_a_twin(
    tmp_path, capsys
):
    # a task with the same name sits in the listing, but the mapped id answers not found: still no create row
    kit = world(
        tmp_path,
        capsys,
        {
            "task0302": Response({"err": "Task not found"}, 404),
            "task0303": ctask("task0303", "A hand-written name", parent=None),
        },
    )
    assert kit.runner.run("read", "--run", str(kit.run_dir)).code == 0
    kit.to_preview()
    keys = [r["item_key"] for r in kit.load("preview.json")["rows"]]
    assert CERI not in keys and RHEA not in keys
    part_4 = kit.read("preview.md").split("## Part 4")[1]
    assert (
        "task0302" in part_4 and "task0303" not in part_4
    )  # the readable one is no finding


def test_an_item_that_reads_again_is_no_longer_missing(tmp_path, capsys):
    kit = world(
        tmp_path,
        capsys,
        {
            "task0302": Response({"err": "Task not found"}, 404),
            "task0303": Response({}, 403),
        },
    )
    assert kit.runner.run("read", "--run", str(kit.run_dir)).code == 0
    kit.to_preview()
    assert "task0302" in kit.read("preview.md").split("## Part 4")[1]
    # the record is kept, so the next read finds the task again and the finding is gone
    again = {
        "task0302": ctask("task0302", kit.item(CERI)["name"]),
        "task0303": ctask("task0303", "A hand-written name"),
    }
    kit.runner.fake.routes[("GET", "/task/{task_id}")] = lambda r: again[
        r["path"].rsplit("/", 1)[1]
    ]
    assert kit.runner.run("read", "--run", str(kit.run_dir)).code == 0
    done = kit.to_preview()
    assert " findings=0 " in done.line and " unchanged=2 " in done.line


def test_a_text_edited_by_hand_is_a_finding_and_the_plan_keeps_it_as_it_is(
    tmp_path, capsys
):
    kit = make(tmp_path, capsys)
    assert kit.derive().code == 0
    item = kit.item(RHEA)
    stale = [
        f"{WEB}#3",
        f"{WEB}#60",
    ]  # the mapping holds one more story than the plan wants
    kit.own_journal(
        made(RHEA, "task0303", item["name"], stale, "rhea", None, desc="as sent")
    )
    kit.live([ctask("task0303", item["name"])], github={f"{WEB}#60": github_ok()})
    done = kit.to_preview()
    assert " updates=0 changes=0 " in done.line and " findings=1 " in done.line
    assert kit.load("changes.json")["rows"] == []
    page = kit.read("preview.md").split("## Part 4")[1]
    assert (
        "its text was edited by hand; the text is left as it is and no change is planned"
        in page
    )
    # with the text as the skill left it, the same difference is an update row
    kit.own_journal(made(RHEA, "task0303", item["name"], stale, "rhea", None))
    kit.to_preview()
    assert [r["kind"] for r in kit.load("changes.json")["rows"]] == ["update-text"]


def test_the_mapping_of_a_run_is_never_rewritten_by_the_preview(tmp_path, capsys):
    kit = make(tmp_path, capsys)
    assert kit.derive().code == 0
    ceri = kit.item(CERI)
    kit.own_journal(made(CERI, "task0302", ceri["name"], ceri["issues"], "ceri", None))
    kit.live([ctask("task0302", ceri["name"])])
    before = {
        n: (kit.run.iteration_dir / n).read_bytes()
        for n in ("mapping.json", "journal.jsonl")
    }
    kit.to_preview()
    after = {
        n: (kit.run.iteration_dir / n).read_bytes()
        for n in ("mapping.json", "journal.jsonl")
    }
    assert before == after
    assert DESC not in kit.read("changes.json")
    assert state.read_state(kit.run_dir)["steps"]["S4"]["ended"] is True
    assert (
        journal._read_mapping(kit.run.iteration_dir)["items"][0]["state"] == "verified"
    )
