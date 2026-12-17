"""The Iteration 3 items against the Iteration 4 plan (design section 8 "Worked example", C-1 acceptance 2).

The scrubbed Iteration 3 receipt (``fixtures/receipts/iteration3-shape.json``: one parent item, a person item of twelve
stories and a person item of two, all with bare issue numbers) is imported through a ``receipt_imports`` entry with a
``default_repo``, and the verbs run on the Iteration 4 shaped plan, the Iteration 3 handoff folder as the previous
handoff and a fake GitHub reader that gives each issue its state.

The made-up plan has the same shape as the published one (5 features, 12 tasks, 129 stories), but its story numbers are
1 to 129, so ``renumber`` gives eight of its stories the numbers of the receipt's stories. The twelve stories of the
larger item then end like the twelve of the design's table, with these made-up states (the design's counts, not its
numbers): four closed as completed (one of them in the new plan), one closed as not planned, seven open in the new
plan under other people on three tasks. The smaller item's two stories are closed as completed. Nothing here is a
real issue, person or task id.
"""

import json
import re
from collections import Counter

import pytest

from . import planrun
from .loader import load_lib
from .replay_kit import HANDOFF, THREE, Gh, Replay, entry_three, renumber, shaped_plan
from .runs import EARLIER_KEY, OWN_KEY

inputs = load_lib("inputs")
rollover = load_lib("rollover")

WEB = "sample-org/web"
PARENT, BIG, SMALL = "task0301", "task0302", "task0303"
# old issue number -> (outcome, rule that fired) for the twelve stories of the big item and the two of the small one
RR = ("rolled-over-reassigned", 10)
DONE = ("done", 6)
OUTCOMES = {
    301: RR,
    302: DONE,
    303: RR,
    304: RR,
    305: RR,
    306: RR,
    307: RR,
    308: DONE,
    309: ("cancelled", 7),
    310: DONE,
    311: DONE,
    552: RR,
    321: DONE,
    322: DONE,
}
# the plan story each old number takes (task id, index in the task's story list); the others are absent from the plan
IN_PLAN = {
    301: ("worker-safety-ceri", 0),
    305: ("worker-safety-ceri", 1),
    552: ("worker-safety-ceri", 2),
    302: ("worker-safety-wren", 0),
    303: ("worker-safety-wren", 1),
    304: ("worker-safety-wren", 2),
    306: ("tooling-wren", 0),
    307: ("tooling-wren", 1),
}
CLOSED = {f"{WEB}#{n}": "completed" for n in (302, 308, 310, 311, 321, 322)}
CLOSED[f"{WEB}#309"] = "not_planned"
# the three new tasks the old items' open stories go to, as the link token the push makes real
LINKS = {
    ("worker-safety", "ceri"): '<link of ["task", "worker-safety", "ceri"]>',
    ("worker-safety", "wren"): '<link of ["task", "worker-safety", "wren"]>',
    ("tooling", "wren"): '<link of ["task", "tooling", "wren"]>',
}
PERSON_OF = {"ceri": "Ceri", "wren": "Wren"}
LINE = re.compile(
    r"^sample-org/web #(\d+): (done \(closed on GitHub\)|cancelled \(closed on GitHub as not planned\)"
    r"|continues in Iteration 4 with (\w+) on (<link of \[.*\]>))\.$"
)


def number_of(ref):
    return int(ref.rsplit("#", 1)[1])


def build(tmp_path, capsys, monkeypatch, entry=None, closed=None):
    """The replay of the Iteration 4 shaped plan against the Iteration 3 receipt as the previous iteration."""
    plan_run = shaped_plan(tmp_path / "plan-run")
    plan = inputs.plan_projection(plan_run, planrun.ITERATION["id"])
    tasks = {t["id"]: t["stories"] for t in plan["tasks"]}
    renumber(
        plan_run,
        {number_of(tasks[t][i]): n for n, (t, i) in IN_PLAN.items()},
    )
    return Replay(
        tmp_path,
        capsys,
        monkeypatch,
        plan_run=plan_run,
        imports=[entry or entry_three()],
        receipts=[THREE],
        gh=Gh(closed=CLOSED if closed is None else closed),
        previous=HANDOFF / "iteration-3",
    )


@pytest.fixture
def world(tmp_path, capsys, monkeypatch):
    made = build(tmp_path, capsys, monkeypatch)
    made.done = made.go()
    made.rollover = made.load("rollover.json")
    made.changes = made.load("changes.json")
    made.by_number = {
        s["number"]: s
        for s in made.rollover["stories"]
        if s["repository"] == WEB and s["old_item"]
    }
    return made


# ------------------------------------------------------------------------------ the old items
def test_the_receipt_gives_one_parent_item_and_two_person_items_with_the_default_repository(
    world,
):
    mapping = json.loads(
        (world.state_root / EARLIER_KEY / "mapping.json").read_text(encoding="utf-8")
    )
    items = {i["clickup_id"]: i for i in mapping["items"]}
    assert {k: i["kind"] for k, i in items.items()} == {
        PARENT: "legacy-parent",
        BIG: "legacy-task",
        SMALL: "legacy-task",
    }
    assert (len(items[BIG]["issues"]), len(items[SMALL]["issues"])) == (12, 2)
    assert items[PARENT]["issues"] == []
    assert {i["parent_clickup_id"] for i in (items[BIG], items[SMALL])} == {PARENT}
    # a bare number took the default repository and says so
    for item in (items[BIG], items[SMALL]):
        assert set(item["repo_sources"].values()) == {"default-repo"}
        assert all(ref.startswith(f"{WEB}#") for ref in item["issues"])
    index = [
        json.loads(x)
        for x in (world.state_root / "iterations.jsonl").read_text("utf-8").splitlines()
    ]
    assert [(x["ev"], x["key"]) for x in index] == [
        ("new", OWN_KEY),
        ("imported", EARLIER_KEY),
    ]
    assert world.run_dir.parent.parent.name == OWN_KEY


def test_the_replay_reads_only_and_ends_at_a_preview_with_three_closing_rows(world):
    assert {m for m, _ in world.requests()} == {"GET"}
    assert world.fake.writes() == []
    assert "creates=17 unchanged=0 updates=0 changes=3" in world.done.line
    assert [r["task_id"] for r in world.changes["rows"]] == [BIG, SMALL, PARENT]
    assert {r["kind"] for r in world.changes["rows"]} == {"close"}


# ------------------------------------------------------------------------------ the story rows
def test_each_story_of_the_two_person_items_has_its_outcome_and_the_rule_that_fired(
    world,
):
    assert len(world.by_number) == 14
    for number, (word, rule) in OUTCOMES.items():
        story = world.by_number[number]
        assert (story["word"], story["rule"]) == (word, rule), number
        assert story["unresolved"] is False
        assert story["old_item"] == (SMALL if number in (321, 322) else BIG)
    big = Counter(s["word"] for n, s in world.by_number.items() if s["old_item"] == BIG)
    assert big == {"done": 4, "cancelled": 1, "rolled-over-reassigned": 7}
    small = Counter(
        s["word"] for n, s in world.by_number.items() if s["old_item"] == SMALL
    )
    assert small == {"done": 2}


def test_every_story_row_names_the_rule_that_fired_in_the_data_and_in_the_text(world):
    text = (world.run_dir / "rollover.md").read_text(encoding="utf-8")
    for story in world.rollover["stories"]:
        assert isinstance(story["rule"], int) and 1 <= story["rule"] <= 12
        assert story["word"]
    lines = [x for x in text.splitlines() if x.startswith("- ") and "(rule " in x]
    assert len(lines) == len(world.rollover["stories"]) == 142
    # one line for each story, in the order of the rows, each naming its own rule
    for story, line in zip(world.rollover["stories"], lines, strict=True):
        name = (
            story["ref"].replace("#", " #")
            if story["ref"]
            else f"Issue number {story['number']}"
        )
        assert line.startswith(f"- {name}"), name
        assert f"{story['word']} (rule {story['rule']}:" in line


def test_a_story_that_the_plan_holds_and_github_shows_closed_is_done_and_named_as_a_finding(
    world,
):
    assert world.rollover["closed_planned"] == [
        {"story": f"{WEB}#302", "task": "worker-safety-wren"}
    ]
    assert world.by_number[302]["new_task"] == "worker-safety-wren"
    assert world.by_number[302]["link"] is None
    preview = (world.run_dir / "preview.md").read_text(encoding="utf-8")
    assert "already closed on GitHub" in preview
    # the finding stays outside the item's entry: the entry's bytes are the template's
    task = next(
        r
        for r in world.load("preview.json")["rows"]
        if r["item_key"] == ["task", "worker-safety", "wren"]
    )
    assert "already closed" not in task["body"]["markdown_description"]


def test_a_bare_number_in_two_repositories_is_matched_to_the_default_repository_only(
    world,
):
    rows = [s for s in world.rollover["stories"] if s["number"] == 552]
    assert {s["repository"] for s in rows} == {WEB, "sample-org/tools"}
    here = next(s for s in rows if s["repository"] == WEB)
    other = next(s for s in rows if s["repository"] == "sample-org/tools")
    assert (here["old_item"], here["word"], here["new_task"]) == (
        BIG,
        "rolled-over-reassigned",
        "worker-safety-ceri",
    )
    assert (other["old_item"], other["new_task"], other["word"]) == (
        None,
        None,
        "dropped",
    )
    big = next(i for i in world.rollover["items"] if i["clickup_id"] == BIG)
    assert f"{WEB}#552" in big["stories"]
    assert "sample-org/tools#552" not in big["stories"]
    # the previous handoff holds both files and its own record says which repository took the default
    previous = world.load("inputs/previous-projection.json")
    files = {s["file"]: s for s in previous["stories"]}
    assert files["552.md"]["repo_source"] == "default-repo"
    assert files["552.md"]["ref"] == f"{WEB}#552"
    assert files["tools-552.md"]["ref"] == "sample-org/tools#552"


def test_without_a_default_repository_no_bare_number_is_matched_and_nothing_closes(
    tmp_path, capsys, monkeypatch
):
    entry = {k: v for k, v in entry_three().items() if k != "default_repo"}
    made = build(tmp_path, capsys, monkeypatch, entry=entry)
    assert made.intake().code == 0
    assert made.verb("read").code == 0
    assert made.verb("derive").code == 0
    items = made.load("rollover.json")["items"]
    assert {i["action"] for i in items} == {"leave"}
    assert all(i["stories"] == [] for i in items)
    assert not any(
        s["old_item"]
        for s in made.load("rollover.json")["stories"]
        if s["number"] == 552
    )


# ------------------------------------------------------------------------------ the three closing rows
def comment_lines(world, task_id):
    row = next(r for r in world.changes["rows"] if r["task_id"] == task_id)
    lines = row["comment"]["text"].split("\n")
    marker = f"Sync record: {OWN_KEY} close {task_id}"
    assert lines[-2:] == ["Time logged on this task stays here.", marker]
    assert row["comment"]["marker"] == marker
    return row, lines


def test_the_big_item_closes_with_four_done_one_cancelled_and_seven_continues_lines(
    world,
):
    row, lines = comment_lines(world, BIG)
    stories = lines[:-2]
    assert len(stories) == 12
    kinds = Counter()
    for line in stories:
        found = LINE.match(line)
        assert found, "a comment line has another shape than the design's"
        number, what, person, link = found.groups()
        kinds[what.split(" ")[0]] += 1
        if person:
            feature, owner = IN_PLAN[int(number)][0].rsplit("-", 1)
            assert (person, link) == (PERSON_OF[owner], LINKS[(feature, owner)])
    assert kinds == {"done": 4, "cancelled": 1, "continues": 7}
    assert row["new"] == {"status": "Closed"}
    assert row["iteration_key"] == EARLIER_KEY
    # the lines name three new tasks in all: two of one feature (one for each person) and one of another
    named = {m for line in stories for m in LINKS.values() if m in line}
    assert named == set(LINKS.values())


def test_the_big_items_open_stories_go_to_two_people_so_no_reassign_is_offered(
    world, monkeypatch
):
    big = next(i for i in world.rollover["items"] if i["clickup_id"] == BIG)
    assert big["action"] == "close" and big["reassign"] is None
    assert "reassign" not in {r["kind"] for r in world.changes["rows"]}
    people = {
        s["plan_person"]
        for s in world.rollover["stories"]
        if s["old_item"] == BIG and s["word"] == "rolled-over-reassigned"
    }
    assert people == {"ceri", "wren"}
    # the same review, asked again with a reassign ruling and the write allowed, still refuses it
    seen = {}
    original = rollover.review

    def spy(*args, **kwargs):
        seen["args"] = args
        return original(*args, **kwargs)

    monkeypatch.setattr(rollover, "review", spy)
    assert world.verb("derive").code == 0
    previous, plan, github, clickup, _, vocabulary = seen["args"]
    ruling = [{"kind": "reassign", "key": BIG, "n": 1}]
    again = original(
        previous, plan, github, clickup, ruling, vocabulary, reassign_allowed=True
    )
    row = next(i for i in again["items"] if i["clickup_id"] == BIG)
    assert row["action"] == "leave" and row["reassign"] is None
    assert "more than one person" in row["reason"]


def test_the_small_item_closes_with_two_done_lines(world):
    row, lines = comment_lines(world, SMALL)
    assert lines[:-2] == [
        "sample-org/web #321: done (closed on GitHub).",
        "sample-org/web #322: done (closed on GitHub).",
    ]
    assert row["requires"] == []


def test_the_parent_closes_last_with_a_comment_naming_the_three_new_tasks(world):
    rows = world.changes["rows"]
    parent = rows[-1]
    assert parent["task_id"] == PARENT and rows.index(parent) == 2
    assert parent["requires"][-2:] == [rows[0]["action"], rows[1]["action"]]
    assert parent["comment"]["text"] == (
        "Iteration 3 ended; its 2 tasks are closed; open work continues in Iteration 4 on "
        f"{LINKS[('worker-safety', 'ceri')]}, {LINKS[('worker-safety', 'wren')]} and "
        f"{LINKS[('tooling', 'wren')]}.\n"
        f"Sync record: {OWN_KEY} close {PARENT}"
    )
    # each new task a link names is made by a create row the closing rows wait for
    creates = {
        tuple(r["item_key"][1:]): r["action"]
        for r in world.load("preview.json")["rows"]
        if r["kind"] == "task"
    }
    for key in LINKS:
        assert creates[key] in parent["requires"]
        assert creates[key] in rows[0]["requires"]
