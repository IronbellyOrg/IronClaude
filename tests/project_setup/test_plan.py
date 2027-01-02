import pytest

from superclaude.cli.project_setup import apply
from superclaude.cli.project_setup.requirements import State

from .conftest import World


def kinds(made):
    return [f"{w.kind} {w.target}" for w in made.writes]


def status_without(world, pid, name):
    field = world.field(pid, "Status")
    field["options"] = [o for o in field["options"] if o["name"] != name]


def drop_field(world, pid, name):
    world.projects[pid]["fields"] = [
        f for f in world.projects[pid]["fields"] if f["name"] != name
    ]


def test_a_complete_project_gives_an_empty_plan(inspect_world):
    assert apply.plan(inspect_world(World())).writes == ()


def test_a_new_repository_plans_labels_project_fields_label_then_link(inspect_world):
    made = apply.plan(inspect_world(World(complete=False)))
    assert kinds(made) == [
        "label bug", "label enhancement", "create_project demo", "create_field Pipeline",
        "create_field Priority", "status_options Status", "label issue-watch:trigger", "link Project",
    ]  # fmt: skip


def test_missing_options_on_an_existing_project_are_manual_and_hold_the_label(
    inspect_world,
):
    world = World()
    status_without(world, "PVT_1", "Plan")
    world.labels.remove("issue-watch:trigger")
    made = apply.plan(inspect_world(world))
    assert made.writes == ()
    assert any("held back" in n for n in made.notes)


@pytest.mark.parametrize("number", [1, None])
def test_another_owners_project_gets_no_write(inspect_world, number):
    world = World()
    world.projects["PVT_1"]["owner"]["login"] = "IronbellyGroup"
    drop_field(world, "PVT_1", "Priority")
    made = apply.plan(inspect_world(world, number))
    assert made.writes == ()


@pytest.mark.parametrize(
    ("setup", "word"),
    [
        (lambda w: w.add_project("PVT_9", 9), "already linked"),
        (
            lambda w: (
                w.linked.clear(),
                w.add_project("PVT_9", 9, owner="IronbellyGroup"),
            ),
            "another owner",
        ),
        (
            lambda w: (w.linked.clear(), w.add_project("PVT_9", 9, closed=True)),
            "closed",
        ),
    ],
)
def test_project_number_is_refused(inspect_world, setup, word):
    world = World()
    setup(world)
    made = apply.plan(inspect_world(world, 9))
    assert word in made.stop and made.writes == ()


def test_a_title_match_without_the_number_stops_everything(inspect_world):
    world = World(complete=False)
    world.add_project("PVT_5", 5)
    made = apply.plan(inspect_world(world))
    assert "--project" in made.stop and made.writes == ()


@pytest.mark.parametrize("wrong", ["type", "missing option"])
def test_a_wrong_priority_field_stops_the_link(inspect_world, wrong):
    """Coordinator F1."""
    world = World(complete=False)
    p = world.add_project("PVT_5", 5, complete=True)
    if wrong == "type":
        world.field("PVT_5", "Priority")["dataType"] = "TEXT"
    else:
        world.field("PVT_5", "Priority")["options"].pop()
    made = apply.plan(inspect_world(world, p["number"]))
    assert "link Project" not in kinds(made)


def test_unlinked_project_with_items_missing_an_option_gets_no_label_or_link(
    inspect_world,
):
    world = World(complete=False)
    world.add_project("PVT_5", 5, complete=True, items=3)
    status_without(world, "PVT_5", "Plan")
    made = apply.plan(inspect_world(world, 5))
    assert "link Project" not in kinds(made)
    assert "label issue-watch:trigger" not in kinds(made)


def test_only_the_pipeline_field_missing_is_created_then_label_and_link(inspect_world):
    world = World(complete=False)
    world.add_project("PVT_5", 5, complete=True, items=3)
    drop_field(world, "PVT_5", "Pipeline")
    made = apply.plan(inspect_world(world, 5))
    assert kinds(made)[-3:] == [
        "create_field Pipeline",
        "label issue-watch:trigger",
        "link Project",
    ]


def test_the_digest_follows_what_was_observed(inspect_world):
    world = World()
    drop_field(world, "PVT_1", "Priority")
    first = apply.plan(inspect_world(world)).digest
    assert apply.plan(inspect_world(world)).digest == first
    world.field("PVT_1", "Status")["options"][0]["id"] = "changed"
    assert apply.plan(inspect_world(world)).digest != first


@pytest.mark.parametrize("trigger", ["bug", "Enhancement"])
def test_a_standard_label_that_is_the_trigger_label_is_written_once_and_last(
    inspect_world, paths, trigger
):
    paths.config_dir.mkdir(parents=True)
    defaults = paths.config_dir / "issue-watch-defaults.json"
    defaults.write_text('{"trigger_label": "%s"}' % trigger, "utf-8")
    world = World()
    world.labels = []
    labels = [
        w for w in kinds(apply.plan(inspect_world(world))) if w.startswith("label")
    ]
    assert [w.casefold() for w in labels].count(f"label {trigger.casefold()}") == 1
    assert labels[-1] == f"label {trigger}" and len(labels) == 2


def test_a_trigger_label_differing_only_by_case_satisfies_the_standard_row(
    inspect_world, paths
):
    paths.config_dir.mkdir(parents=True)
    defaults = paths.config_dir / "issue-watch-defaults.json"
    defaults.write_text('{"trigger_label": "Enhancement"}', "utf-8")
    world = World()
    world.labels = ["bug", "Enhancement"]  # what `apply` leaves behind
    found = inspect_world(world)
    assert found.state("R-1") is found.state("R-3") is State.PRESENT
    assert not [w for w in kinds(apply.plan(found)) if w.startswith("label")]
