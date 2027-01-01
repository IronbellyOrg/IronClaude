"""``apply --confirm`` against the fake GitHub: writes, read-back, recovery and refusals."""

import json
import re
import stat

import pytest

from superclaude.cli.project_setup import apply, github

from .conftest import REPO, World

FULL = [
    "label bug", "label enhancement", "CreateProject", "CreateField", "CreateField",
    "UpdateOptions", "label issue-watch:trigger", "LinkProject",
]  # fmt: skip


def digest(cli_world, world, *extra):
    out = cli_world(world, "check", *extra).output
    return re.search(r"digest: ([0-9a-f]{64})", out).group(1)


def confirm(cli_world, world, *extra, answer="apply\n"):
    value = digest(cli_world, world, *extra)
    return cli_world(world, "apply", "--confirm", value, *extra, input=answer)


def test_a_new_repository_is_set_up_and_a_second_run_writes_nothing(cli_world, paths):
    world = World(complete=False)
    result = confirm(cli_world, world)
    assert result.exit_code == 0, result.output
    assert world.writes == FULL
    assert result.output.index(apply.WARNING) < result.output.index("Type apply")
    names = [o["name"] for o in world.field("PVT_1", "Status")["options"]]
    ids = [o["id"] for o in world.field("PVT_1", "Status")["options"]]
    assert "In progress" in names and "In Progress" not in names
    assert ids[:3] == [
        "PVT_1_S_0",
        "PVT_1_S_1",
        "PVT_1_S_2",
    ]  # every old id was sent back
    record = paths.state_dir(REPO) / "writes.json"
    assert stat.S_IMODE(record.stat().st_mode) == 0o600
    world.writes.clear()
    again = cli_world(world, "apply", "--confirm", "0" * 64, input="apply\n")
    assert "Nothing to write" in again.output and world.writes == []


@pytest.mark.parametrize(
    "kind", ["label", "CreateProject", "CreateField", "UpdateOptions", "LinkProject"]
)
def test_a_failed_write_stops_with_4_and_a_rerun_never_duplicates(cli_world, kind):
    world = World(complete=False)
    world.fail_write = kind
    first = confirm(cli_world, world)
    assert first.exit_code == 4, first.output
    if kind == "CreateProject":
        assert "no Project id was saved" in first.output
    world.fail_write = ""
    args, answer = (), "apply\n"
    if world.projects and not world.linked:
        args, answer = ("--project", "1"), "1\n"
    second = confirm(cli_world, world, *args, answer=answer)
    assert second.exit_code in (0, 1), second.output
    assert len(world.projects) == 1 and world.linked == ["PVT_1"]
    for field in world.projects["PVT_1"]["fields"]:
        names = [o["name"] for o in field["options"]]
        assert len(names) == len(set(names))


def test_a_failed_project_create_is_not_retried(cli_world):
    world = World(complete=False)
    world.fail_write = "CreateProject"
    confirm(cli_world, world)
    assert world.writes.count("CreateProject") == 1


@pytest.mark.parametrize(
    ("digest_value", "answer", "tty"),
    [("0" * 64, "apply\n", True), (None, "no\n", True), (None, "apply\n", False)],
)
def test_stale_digest_refusal_or_no_terminal_writes_nothing(
    cli_world, digest_value, answer, tty
):
    world = World(complete=False)
    value = digest_value or digest(cli_world, world)
    result = cli_world(world, "apply", "--confirm", value, input=answer, tty=tty)
    assert result.exit_code == 1 and world.writes == []


@pytest.mark.parametrize(
    "setup",
    [
        lambda w: w.add_project("PVT_9", 9),
        lambda w: (w.linked.clear(), w.add_project("PVT_9", 9, owner="IronbellyGroup")),
        lambda w: (w.linked.clear(), w.add_project("PVT_9", 9, closed=True)),
    ],
)
def test_a_refused_project_number_writes_nothing(cli_world, setup):
    world = World()
    world.labels.remove("bug")
    setup(world)
    result = cli_world(
        world, "apply", "--project", "9", "--confirm", "0" * 64, input="9\n"
    )
    assert result.exit_code == 1 and world.writes == []


def test_an_existing_unlinked_project_is_named_and_needs_its_number(cli_world):
    world = World(complete=False)
    world.add_project("PVT_5", 5, complete=True, items=2)
    value = digest(cli_world, world, "--project", "5")
    result = cli_world(
        world, "apply", "--project", "5", "--confirm", value, input="apply\n"
    )
    assert "number 5, owner IronbellyOrg, 2 items" in result.output
    assert result.exit_code == 1 and world.writes == []


def test_another_owners_linked_project_is_never_written(cli_world):
    world = World()
    world.projects["PVT_1"]["owner"]["login"] = "IronbellyGroup"
    world.labels.remove("bug")
    before = json.dumps(world.projects, sort_keys=True)
    result = confirm(cli_world, world)
    assert result.exit_code in (0, 1)
    assert (
        world.writes == ["label bug"]
        and json.dumps(world.projects, sort_keys=True) == before
    )


def test_a_project_with_items_is_not_given_status_options(cli_world):
    world = World(complete=False)
    world.fail_write = "UpdateOptions"
    confirm(cli_world, world)
    world.fail_write = ""
    world.projects["PVT_1"]["items"] = 1
    world.writes.clear()
    result = cli_world(
        world, "apply", "--project", "1", "--confirm", "0" * 64, input="1\n"
    )
    assert "Nothing to write" in result.output, result.output
    assert world.writes == []


def test_write_refuses_anything_that_is_not_listed():
    for argv in (
        ["gh", "label", "delete", "x"],
        ["gh", "api", "--method", "DELETE", "x"],
    ):
        with pytest.raises(OSError):
            github.write(World(), argv)


def test_only_apply_writes_and_nothing_deletes():
    package = apply.__file__.rsplit("/", 1)[0]
    from pathlib import Path

    for source in Path(package).glob("*.py"):
        text = source.read_text("utf-8")
        assert '"delete"' not in text and "deleteProjectV2" not in text, source
        if source.name not in ("apply.py", "github.py"):
            assert "github.write" not in text, source


def test_the_confirmation_names_an_already_linked_project(cli_world):
    world = World()
    world.field("PVT_1", "Priority")["name"] = "Something else"
    result = confirm(cli_world, world, answer="no\n")
    assert "Project: demo (number 1, owner IronbellyOrg, 0 items)" in result.output
    assert result.exit_code == 1 and world.writes == []


def test_the_digest_check_prints_for_a_complete_project_is_accepted(cli_world):
    world = World()
    seen = cli_world(world, "check")
    digest = seen.output.split("digest: ")[1].split()[0]
    done = cli_world(world, "apply", "--confirm", digest)
    assert "Nothing to write" in done.output and "refused" not in done.output
    assert done.exit_code == seen.exit_code and world.writes == []


def test_a_full_collaborator_page_counts_only_when_it_shows_an_admin(cli_world):
    for role, state in (("admin", "present"), ("write", "unreadable")):
        world = World()
        world.people = [{"login": f"u{i}", "role_name": role} for i in range(100)]
        rows = json.loads(cli_world(world, "check", "--json").output)["rows"]
        assert rows["R-4"]["state"] == state
