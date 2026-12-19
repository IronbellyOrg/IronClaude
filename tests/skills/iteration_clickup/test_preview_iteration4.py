"""The recorded Iteration 4 replay: an Iteration 4 shaped plan (5 features, 12 tasks, 129 stories, 3 people) walked from
``intake`` to ``preview`` on the fake ClickUp and the fake GitHub reader, and compared with the scrubbed copy of the
hand-made Iteration 4 preview in ``fixtures/preview/``: list, due date, priority, tags, Department, assignees, status
and the issue count of each task; each name and description byte for byte with a golden file; and the fixed lines of the
two item templates against the lines of the hand-made preview. Every id, name and url here is made up.

To make the golden file again after a template changes, run this file with ``ITERCLICK_WRITE_GOLDEN=1``.
"""

import json
import os
import re
from datetime import datetime, timezone

import pytest

from . import planrun, world
from .kit import Flow
from .loader import FIXTURES, SKILL, load_lib

plan_lib = load_lib("plan")

PREVIEW_DIR = FIXTURES / "preview"
SCRUBBED = json.loads(
    (PREVIEW_DIR / "iteration4-preview-scrubbed.json").read_text(encoding="utf-8")
)
SCRUBBED_MD = (
    (PREVIEW_DIR / "iteration4-preview-scrubbed.md")
    .read_text(encoding="utf-8")
    .splitlines()
)
GOLDEN = PREVIEW_DIR / "iteration4-items-golden.json"
PRIORITY = {"urgent": 1, "high": 2, "normal": 3, "low": 4}
MARKER = re.compile(r"\{\{[A-Z_]+\}\}")
# The two header lines (status, priority, tags, Department and due on one line of the item): the hand-made preview prints
# those values once, on its "List:" line, so these lines have no counterpart there.
HEADER_LINES = (
    "No assignee; time is logged on the person tasks below.",
    "Assignee: {{PERSON}}.",
)


def wanted():
    return [i for story in SCRUBBED["stories"] for i in (story, *story["subtasks"])]


def team_change(plan):
    """Make the team file say what the scrubbed preview fixes: list, Department, priority, tags, due time, assignees."""
    first, defaults, target = (
        SCRUBBED["stories"][0],
        SCRUBBED["defaults"],
        SCRUBBED["target"],
    )
    story_tags, task_tags = first["tags"], first["subtasks"][0]["tags"]
    flat = [t for s in SCRUBBED["stories"] for t in s["subtasks"]]
    tasks = [
        t for f in plan["features"] for t in plan["tasks"] if t["feature"] == f["id"]
    ]
    users = {}
    for task, sub in zip(tasks, flat, strict=True):
        users.setdefault(task["person"], sub["assignee_ids"][0])

    def change(team):
        team["workspace_id"], team["list_id"] = (
            str(target["workspace_id"]),
            str(target["list_id"]),
        )
        team["department"] = defaults["department"]
        team["priority"] = PRIORITY[first["priority"]]
        team["status_open"] = defaults["status"]
        team["tags"] = {
            "common": [t for t in story_tags if t in task_tags],
            "feature": next(t for t in story_tags if t not in task_tags),
            "task": next(t for t in task_tags if t not in story_tags),
        }
        team["due_local_time"] = datetime.strptime(
            first["due"], "%Y-%m-%d %H:%M UTC"
        ).strftime("%H:%M")
        for pid, uid in users.items():
            team["people"][pid]["clickup_user_id"] = uid

    return change


@pytest.fixture
def replay(tmp_path, monkeypatch):
    run = planrun.build_iteration4_shaped(tmp_path / "plan-run")
    plan = plan_lib.read_plan(run, planrun.ITERATION["id"])
    flow = Flow(
        tmp_path,
        monkeypatch,
        plan_run=run,
        team_change=team_change(plan),
        w=world.World(open_word=SCRUBBED["defaults"]["status"]),
    )
    flow.to_preview()
    return flow


def test_the_replay_gives_17_items_equal_to_the_scrubbed_preview_in_the_field_families(
    replay,
):
    rows, items = replay.load("preview.json")["rows"], wanted()
    assert [r["kind"] for r in rows].count("feature") == 5 and len(rows) == len(
        items
    ) == 17
    due_ms = int(
        datetime.strptime(SCRUBBED["stories"][0]["due"], "%Y-%m-%d %H:%M UTC")
        .replace(tzinfo=timezone.utc)
        .timestamp()
        * 1000
    )
    department = SCRUBBED["defaults"]["department"]
    for row, item in zip(rows, items, strict=True):
        body = row["body"]
        assert row["kind"] == {"story": "feature", "subtask": "task"}[item["item_type"]]
        assert (
            body["due_date"] == due_ms
            and body["priority"] == PRIORITY[item["priority"]]
        )
        assert body["tags"] == item["tags"] and body["status"] == item["status"]
        assert [str(a) for a in body["assignees"]] == [
            str(a) for a in item["assignee_ids"]
        ]
        assert body["custom_fields"] == [
            {"id": department["field_id"], "value": department["option_id"]}
        ]
        if row["kind"] == "task":
            assert len(row["issues"]) == len(item["github_issues"])
    assert replay.load("preview.json")["rows"][0]["body"]["name"] == items[0]["name"]
    assert replay.load("preview.json")["list_id"] == SCRUBBED["target"]["list_id"]
    assert {r["method"] for r in replay.world.requests} == {"GET"}


def test_every_name_and_description_equals_its_golden_bytes(replay):
    rows = replay.load("preview.json")["rows"]
    made = [
        {
            "key": r["item_key"],
            "name": r["body"]["name"],
            "markdown_description": r["body"]["markdown_description"],
        }
        for r in rows
    ]
    if os.environ.get("ITERCLICK_WRITE_GOLDEN"):
        GOLDEN.write_text(
            json.dumps(made, indent=1, ensure_ascii=False) + "\n", encoding="utf-8"
        )
    golden = json.loads(GOLDEN.read_text(encoding="utf-8"))
    assert [m["key"] for m in made] == [g["key"] for g in golden]
    for got, gold in zip(made, golden, strict=True):
        assert got["name"].encode() == gold["name"].encode()
        assert (
            got["markdown_description"].encode()
            == gold["markdown_description"].encode()
        )


def missing_fixed_lines(template, lines):
    """The lines of an item template that the scrubbed preview does not hold word for word (a marker stands for any text)."""
    missing = []
    for number, line in enumerate(template.splitlines()):
        if not line.strip() or MARKER.fullmatch(line) or line.startswith(HEADER_LINES):
            continue
        body = line[4:] if number == 0 and line.startswith("### ") else line
        wanted_line = re.compile(
            ("#{2,3} " if number == 0 else "")
            + ".+".join(re.escape(p) for p in MARKER.split(body))
            + "$"
        )
        if not any(wanted_line.match(x) for x in lines):
            missing.append(line)
    return missing


def test_every_fixed_line_of_the_two_templates_is_a_line_of_the_hand_made_preview():
    for name in ("item-parent.md", "item-subtask.md"):
        assert (
            missing_fixed_lines(
                (SKILL / "templates" / name).read_text(encoding="utf-8"), SCRUBBED_MD
            )
            == []
        )


def test_the_issue_lines_of_every_task_are_lines_of_the_hand_made_preview(replay):
    lines, seen = set(SCRUBBED_MD), 0
    for row in replay.load("preview.json")["rows"]:
        for line in row["body"]["markdown_description"].splitlines():
            if row["kind"] == "task" and line.startswith("- web #"):
                assert line in lines
                seen += 1
    assert seen == 129
