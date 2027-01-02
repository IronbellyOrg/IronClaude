"""``finish``: sign-off, watcher state, and a set-up project through the watcher's own checks."""

import json
from pathlib import Path

import pytest

from superclaude.cli.issue_watch import (
    audit,
    cycle,
    defaults,
    first_run,
    generate,
    github,
    repos,
)
from superclaude.cli.issue_watch.record import FileStore
from superclaude.cli.project_setup import check
from tests.issue_watch.conftest import (
    CYCLE_NOW,
    FakeClock,
    FakeLauncher,
    GhWorld,
    default_which,
    launched_outcome,
    result,
    role_reply,
)

from .conftest import REPO, World
from .test_apply import confirm
from .test_cli_check import by_hand_world


def watcher_config(paths, **values):
    folder = paths.config_dir / "issue-watch.d"
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "demo.json").write_text(json.dumps(values), "utf-8")


@pytest.mark.parametrize(
    ("config", "line", "shown"),
    [
        (None, "demo: would_run", "not checked on this computer"),
        ({"enabled": True, "project_id": "PVT_1"}, "demo: would_run", "enabled"),
        (
            {"enabled": True, "project_id": "PVT_1"},
            "demo: would_run dry_run",
            "not started",
        ),
        ({"enabled": True, "project_id": "PVT_1"}, "demo: held", "not started"),
        (
            {"enabled": True, "project_id": "PVT_other"},
            "demo: would_run",
            "not started",
        ),
        ({"enabled": False, "project_id": "PVT_1"}, "demo: would_run", "not started"),
    ],
)
def test_finish_prints_the_watcher_state(cli_world, paths, config, line, shown):
    if config is not None:
        watcher_config(paths, **config)
    world = World()
    world.watcher_line = line
    out = cli_world(world, "finish", input="y\n" * 80).output
    assert f"Watcher: {shown}" in out, out


def test_finish_prints_the_failed_watcher_step(cli_world, paths, monkeypatch):
    from superclaude.cli.project_setup import cli

    watcher_config(paths, enabled=True)
    monkeypatch.setattr(cli, "failed_step", lambda _: ("approvers", None))
    out = cli_world(World(), "finish", input="y\n" * 80).output
    assert "Watcher: failed at approvers" in out, out


@pytest.mark.parametrize(
    ("setup", "asked"),
    [
        (lambda w: w.projects["PVT_1"].update(workflows=[]), "P-6"),
        (lambda w: w.projects["PVT_1"].update(workflows=None), "P-6"),
        (lambda w: w.projects["PVT_1"]["owner"].update(login="IronbellyGroup"), "P-1"),
    ],
)
def test_finish_asks_a_person_about_a_by_hand_row(cli_world, paths, setup, asked):
    world = World()
    setup(world)
    declined = cli_world(world, "finish", input="n\n")
    assert declined.exit_code == 1 and f"{asked} was not confirmed" in declined.output
    assert not (paths.state_dir(REPO) / "signoff.json").exists()
    done = cli_world(world, "finish", input="y\n" * 80)
    assert done.exit_code == 0, done.output
    assert "Computer rows still open" in done.output  # they never block the sign-off
    assert world.writes == []


def test_finish_refuses_a_missing_required_row(cli_world, paths):
    result = cli_world(World(complete=False), "finish", input="y\n" * 80)
    assert result.exit_code == 1
    assert not (paths.state_dir(REPO) / "signoff.json").exists()


def test_signoff_older_than_the_list_is_reported(cli_world, paths):
    world = by_hand_world()
    cli_world(world, "finish", input="y\n" * 80)
    path = paths.state_dir(REPO) / "signoff.json"
    data = json.loads(path.read_text("utf-8"))
    assert check.signoff(paths, REPO) is not None
    data["fingerprint"] = "old"
    path.write_text(json.dumps(data), "utf-8")
    result = cli_world(world, "check")
    assert result.exit_code == 1
    assert "older" in result.output, result.output


def test_the_watcher_accepts_the_project_setup_built(cli_world, tmp_path, monkeypatch):
    monkeypatch.setenv("HOME", str(tmp_path / "home"))
    monkeypatch.setenv("XDG_STATE_HOME", str(tmp_path / "xdg"))
    made = World(complete=False)
    made.org_fields, made.types = (
        World().org_fields,
        World().types,
    )  # the organization half
    assert confirm(cli_world, made).exit_code == 0
    project_id = made.linked[0]

    base = generate.Base(
        tmp_path / "config", tmp_path / "state", tmp_path / "worktrees"
    )
    nodes = {
        "nodes": [{"id": project_id, "number": 1}],
        "pageInfo": {"hasNextPage": False},
    }
    scripted = {
        tuple(generate.argv_account()): result(stdout=json.dumps({"id": 1001})),
        tuple(generate.argv_projects(REPO)): result(
            stdout=json.dumps({"data": {"repository": {"projectsV2": nodes}}})
        ),
    }

    class Scripted:
        def run(self, argv, timeout, *, cwd=None):
            return scripted[tuple(argv)]

    record = repos.OrcaRepo("id-1", "demo", "/work/demo", REPO)
    generated = generate.ensure_config(record, defaults.Defaults(), Scripted(), base)
    assert generated.status == "generated", generated.reason
    raw = json.loads(generated.config_path.read_text("utf-8"))
    assert raw["project_id"] == project_id
    Path(raw["worktree"]).mkdir(parents=True)

    world = GhWorld(FakeClock(CYCLE_NOW), cycle.load_config(generated.config_path))
    created = []

    holders = {}
    for permission, ids in (("maintain", (33,)), ("admin", ())):
        argv = tuple(github.argv_role_holders(REPO, permission, 1))
        rows = [
            {"login": f"u{i}", "id": i, "type": "User", "role_name": permission}
            for i in ids
        ]
        holders[argv] = role_reply(rows, ["Content-Type: application/json"], argv=argv)

    class Router:
        def run(self, argv, timeout, *, cwd=None):
            if argv[:3] == ["gh", "label", "list"] or "issue-fields" in " ".join(argv):
                return made.run(argv, timeout)
            if argv[:3] == ["gh", "label", "create"]:
                created.append(argv[3])
                return result()
            if tuple(argv) in holders:
                return holders[tuple(argv)]
            return world.runner.run(argv, timeout, cwd=cwd)

    def factory(cfg):
        return cycle.Deps(
            runner=Router(),
            store=FileStore(cfg.state_dir),
            launcher=FakeLauncher([launched_outcome()]),
            clock=world.clock,
            audit=audit.AuditLog(cfg.state_dir),
            config=cfg,
            which=default_which,
            host="test-host",
        )

    first_run.first_run(
        generated.config_path,
        defaults.Defaults(),
        Router(),
        factory,
        now=lambda: CYCLE_NOW,
    )
    assert first_run.failed_step(generated.config_path) is None
    assert cycle.load_config(generated.config_path).enabled is True
    assert created == []  # setup had already made every label the watcher wants
