"""Cases the task reviews found, for the write plan, ``apply``, the starter files and ``finish``."""

import json

import pytest

from superclaude.cli.project_setup import apply

from .conftest import REPO, World
from .test_apply import confirm
from .test_files import BRANCHES, bare, run
from .test_finish import watcher_config
from .test_plan import status_without

# --- the write plan and apply ----------------------------------------------------------------


def test_an_unreadable_repository_plans_no_project_link_or_trigger_label(inspect_world):
    world = World(complete=False)
    world.fail = {"repo view": "boom"}
    made = apply.plan(inspect_world(world))
    assert all(
        w.kind == "label" and w.target != "issue-watch:trigger" for w in made.writes
    )


def test_a_held_label_carries_the_worktree_warning(inspect_world):
    world = World()
    status_without(world, "PVT_1", "Plan")
    world.labels.remove("issue-watch:trigger")
    assert apply.HOLD_WARNING in apply.plan(inspect_world(world)).notes


def test_a_closed_linked_project_refuses_another_number(inspect_world):
    world = World(complete=False)
    world.add_project("PVT_1", 1, linked=True, closed=True)
    world.add_project("PVT_2", 2, complete=True)
    made = apply.plan(inspect_world(world, 2))
    assert made.stop and made.writes == ()


def test_an_existing_unlinked_project_is_named_and_labels_carry_their_bodies(
    inspect_world,
):
    world = World(complete=False)
    world.add_project("PVT_5", 5, complete=True, items=2)
    made = apply.plan(inspect_world(world, 5))
    assert any("number 5, owner IronbellyOrg, 2 items" in n for n in made.notes)
    labels = [w for w in made.writes if w.kind == "label"]
    assert labels and all(w.body["color"] and w.body["description"] for w in labels)


def test_a_wrong_digest_on_a_complete_project_exits_1(cli_world):
    result = cli_world(World(), "apply", "--confirm", "0" * 64, input="apply\n")
    assert result.exit_code == 1, result.output


def test_no_new_project_is_announced_when_none_is_planned(cli_world):
    world = World()
    world.projects["PVT_1"]["closed"] = True
    world.labels.remove("bug")
    result = confirm(cli_world, world, answer="no\n")
    assert "No Project will be written to" in result.output, result.output
    assert "will be created" not in result.output


def record(paths):
    return json.loads((paths.state_dir(REPO) / "writes.json").read_text("utf-8"))


def test_a_failed_search_after_a_create_keeps_the_id_and_records_the_attempt(
    cli_world, paths
):
    class SearchFails(World):
        def _answer(self, argv):
            searching = any("query: $search" in a for a in argv)
            if searching and "CreateProject" in self.writes:
                return self._result(argv, "", 1, "boom")
            return super()._answer(argv)

    result = confirm(cli_world, SearchFails(complete=False))
    assert result.exit_code == 4, result.output
    assert "Not done: create_field Pipeline" in result.output
    saved = json.loads((paths.state_dir(REPO) / "project.json").read_text("utf-8"))
    assert saved["project_id"] == "PVT_1"
    last = record(paths)[-1]
    assert last["intent"] == "create_project" and last["returned_id"] == "PVT_1"
    assert last["outcome"] == "uncertain" and last["time"]


@pytest.mark.parametrize(
    ("kind", "read"),
    [("CreateProject", "query: $search"), ("CreateField", "items { totalCount }")],
)
def test_a_create_that_times_out_is_followed_by_a_read(cli_world, kind, read):
    world = World(complete=False)
    world.fail_write = kind
    assert confirm(cli_world, world).exit_code == 4
    create = next(i for i, argv in enumerate(world.calls) if "--input" in argv)
    for index, argv in enumerate(world.calls):
        if "--input" in argv:
            create = index  # the last mutation is the one that timed out
    assert any(read in " ".join(argv) for argv in world.calls[create + 1 :])
    assert world.writes.count(kind) == 1


def test_the_record_of_a_failed_run_survives_the_rerun(cli_world, paths):
    world = World(complete=False)
    world.fail_write = "LinkProject"
    confirm(cli_world, world)
    first = record(paths)
    world.fail_write = ""
    confirm(cli_world, world, "--project", "1", answer="1\n")
    assert record(paths)[: len(first)] == first and len(record(paths)) > len(first)


def test_a_write_stopped_before_it_is_sent_is_recorded_as_not_attempted(
    cli_world, paths
):
    class LinkedMeanwhile(World):
        def _answer(self, argv):
            if "label issue-watch:trigger" in self.writes and not self.linked:
                self.add_project("PVT_9", 9, linked=True, complete=True)
            return super()._answer(argv)

    result = confirm(cli_world, LinkedMeanwhile(complete=False))
    assert result.exit_code == 4, result.output
    assert record(paths)[-1]["outcome"] == "not attempted"


# --- starter files ---------------------------------------------------------------------------


@pytest.mark.parametrize("name", ["a//b", "main.", "a/.b", "a.lock/b", "a..b", "x/"])
def test_a_name_the_reader_refuses_is_never_written(cli_world, tmp_path, name):
    result = cli_world(bare(), "apply", "--files", "--development", name)
    assert result.exit_code == 2, result.output
    assert not (tmp_path / "demo/.github").exists()


def test_a_file_in_the_way_of_a_folder_is_not_reported_as_kept(cli_world, tmp_path):
    (tmp_path / "demo").mkdir()
    (tmp_path / "demo/.github").write_text("x", "utf-8")
    out = run(cli_world, bare()).output
    assert "kept (already there)" not in out and "not written" in out


def test_files_are_refused_below_the_top_folder(cli_world, tmp_path):
    sub = tmp_path / "demo/sub"
    sub.mkdir(parents=True)
    result = cli_world(bare(), "apply", "--files", *BRANCHES, "--repo-dir", str(sub))
    assert result.exit_code == 1 and not (sub / ".github").exists()


# --- finish ----------------------------------------------------------------------------------


def test_the_watcher_config_is_found_by_repository_not_by_name(cli_world, paths):
    folder = paths.config_dir / "issue-watch.d"
    folder.mkdir(parents=True)
    config = {"repo": REPO, "enabled": True, "project_id": "PVT_1"}
    (folder / "orca-name.json").write_text(json.dumps(config), "utf-8")
    world = World()
    world.watcher_line = "other: config_invalid\norca-name: would_run"
    out = cli_world(world, "finish", input="y\n" * 80).output
    assert "Watcher: enabled" in out, out
    assert "issue-watch-defaults.json" in out


def test_the_dry_run_reason_is_shown(cli_world, paths):
    watcher_config(paths, enabled=True, project_id="PVT_1")
    world = World()
    world.watcher_line = "demo: skipped no_project"
    out = cli_world(world, "finish", input="y\n" * 80).output
    assert "not started (dry run: demo: skipped no_project)" in out, out
