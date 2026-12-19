"""The wanted items: names, text, the create body, the due date and the comments."""

import json
from datetime import datetime, timezone

import pytest

from . import planrun
from .loader import FIXTURES, SKILL, load_lib

items = load_lib("items")
plan_lib = load_lib("plan")
team = load_lib("config")
TEMPLATES = {
    "feature": (SKILL / "templates" / "item-parent.md").read_text(encoding="utf-8"),
    "task": (SKILL / "templates" / "item-subtask.md").read_text(encoding="utf-8"),
    "close-comment.md": (SKILL / "templates" / "close-comment.md").read_text(
        encoding="utf-8"
    ),
    "parent-close-comment.md": (
        SKILL / "templates" / "parent-close-comment.md"
    ).read_text(encoding="utf-8"),
}
WHAT = "This work covers the stories listed below. It keeps the plan moving."
DUE = int(datetime(2027, 1, 15, 10, tzinfo=timezone.utc).timestamp()) * 1000


@pytest.fixture
def world(tmp_path):
    plan = plan_lib.read_plan(
        planrun.build_planning_run(tmp_path / "run"), planrun.ITERATION["id"]
    )
    config = team.load(FIXTURES / "config" / "team-example.json")
    facts = items.facts_for(config, plan)
    return (
        plan,
        config,
        facts,
        items.name_items(items.build_items(plan), facts, TEMPLATES),
    )


def test_items_are_a_feature_then_its_person_tasks_with_the_names_of_the_real_items(
    world,
):
    _, _, _, wanted = world
    assert [i["name"] for i in wanted] == [
        "Sample iteration 4: Alpha work",
        "Ceri: iteration 4, Alpha work (2 issues)",
        "Rhea: iteration 4, Alpha work (1 issue)",
        "Sample iteration 4: Beta work",
        "Rhea: iteration 4, Beta work (1 issue)",
    ]
    assert wanted[1]["parent_key"] == wanted[0]["key"]


def test_a_task_body_has_one_assignee_the_due_date_the_department_and_no_parent_yet(
    world,
):
    plan, config, facts, wanted = world
    task = wanted[1]
    rendered = items.render(
        task, {"what_why": WHAT, "acceptance": ["It is done"]}, facts, TEMPLATES["task"]
    )
    body = items.create_body(
        config, rendered, task, items.due_ms(plan["end"], "10:00", "UTC")
    )
    assert body["assignees"] == [9000201] and body["due_date"] == DUE
    assert "parent" not in body and body["tags"] == ["internal", "subtask"]
    assert body["custom_fields"] == [
        {
            "id": config["department"]["field_id"],
            "value": config["department"]["option_id"],
        }
    ]
    assert (
        "- web #1: first story - https://github.com/sample-org/web/issues/1"
        in body["markdown_description"]
    )
    assert body["markdown_description"].endswith(
        "- Time for this work is logged on this task"
    )


def test_a_due_time_that_does_not_exist_on_the_end_date_is_refused():
    assert items.due_ms("2027-01-15", "10:00", "UTC") == DUE
    with pytest.raises(ValueError):
        items.due_ms(
            "2027-03-14", "02:30", "America/Chicago"
        )  # skipped by the clock change


def test_the_text_check_passes_a_good_file_and_names_each_block_that_fails(world):
    _, _, _, wanted = world
    stub = items.make_stub(wanted)
    assert (
        items.check_text(stub, wanted)[0]["detail"] == "the fill marker is still there"
    )
    good = stub.replace("WHAT_WHY: {{FILL}}", f"WHAT_WHY: {WHAT}").replace(
        "{{FILL}}", "- It is done"
    )
    assert items.check_text(good, wanted) == []
    bad = good.replace(WHAT, "See https://example.test now. It is done.", 1)
    assert [f["detail"] for f in items.check_text(bad, wanted)] == [
        "the what and why holds a web address or an issue number"
    ]


def test_a_comment_carries_its_marker_and_a_link_is_filled_only_when_the_task_exists():
    token = f"<link of {json.dumps(['task', 'alpha', 'ceri'])}>"
    made = items.comment_text(
        TEMPLATES, "close", "iter-four", "t9", [f"o/r #1: continues on {token}."]
    )
    assert made["text"].endswith("Sync record: iter-four close t9")
    assert items.fill_links(made["text"], {}) is None
    assert "https://x/t1" in items.fill_links(
        made["text"], {json.dumps(["task", "alpha", "ceri"]): "https://x/t1"}
    )
