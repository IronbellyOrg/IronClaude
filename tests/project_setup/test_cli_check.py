"""Exit codes and printed text of ``check``."""

import json
import stat

from .conftest import REPO, World


def test_a_bare_repository_exits_1_and_prints_the_manual_steps(cli_world):
    result = cli_world(World(complete=False), "check")
    assert result.exit_code == 1, result.output
    assert "Project workflows" in result.output or "Workflows" in result.output


def by_hand_world():
    world = World()
    world.projects["PVT_1"]["workflows"] = []
    return world


def test_an_unconfirmed_by_hand_row_exits_1_and_finish_makes_it_0(cli_world, paths):
    world = by_hand_world()
    first = cli_world(world, "check")
    assert first.exit_code == 1, first.output
    done = cli_world(world, "finish", input="y\n" * 80)
    signoff = paths.state_dir(REPO) / "signoff.json"
    assert signoff.exists(), done.output
    assert stat.S_IMODE(signoff.stat().st_mode) == 0o600
    again = cli_world(world, "check")
    assert again.exit_code == 0, again.output


def test_finish_needs_a_terminal(cli_world, paths):
    result = cli_world(World(), "finish", tty=False, input="y\n" * 80)
    assert result.exit_code == 1
    assert not (paths.state_dir(REPO) / "signoff.json").exists()


def test_an_unreadable_row_exits_3(cli_world):
    world = World()
    world.fail = {"label list": "HTTP 500"}
    assert cli_world(world, "check").exit_code == 3


def test_a_foreign_owner_exits_1_before_any_github_call(cli_world):
    world = World()
    world.origin = "git@github.com:SuperClaude-Org/x.git"
    result = cli_world(world, "check")
    assert result.exit_code == 1
    assert [c[0] for c in world.calls] == ["git"]


def test_json_output_parses_and_carries_the_warning(cli_world):
    out = cli_world(World(), "check", "--json").output
    assert "warning" in json.loads(out)


def test_a_bad_argument_exits_2(cli_world):
    assert cli_world(World(), "check", "--project", "0").exit_code == 2


def test_the_runbook_texts(cli_world):
    out = cli_world(World(complete=False), "check").output
    for text in (
        "without it:",
        "fix:",
        "Add item from repository",
        "Do not approve issues",
        "First issue:",
        "Do not edit the Project's fields",
        "removes a block",
        "direct push in the last 90 days",
        "start its watcher process",
        "Planning, Issue fields",
        "crontab line",
    ):
        assert text in out, text


def test_nothing_outstanding_says_so_and_exits_0(cli_world):
    assert cli_world(World(), "finish", input="y\n" * 80).exit_code == 0
    result = cli_world(World(), "check")
    assert result.exit_code == 0 and "Nothing required is outstanding" in result.output


def test_a_by_hand_row_points_to_finish(cli_world):
    out = cli_world(by_hand_world(), "check").output
    assert "confirm it with `project-setup finish`" in out


def test_a_conflicting_project_exits_1_not_3(cli_world):
    world = World()
    world.projects["PVT_1"]["closed"] = True
    result = cli_world(world, "check")
    assert result.exit_code == 1, result.output
