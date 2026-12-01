"""Behavior tests for ``estimate_lookup.py preflight``: which copy of the estimate agent may run.

Enforcement type: EXECUTABLE. Every branch of the rule has a test: the user-level agent file,
a project copy identical to the shipped source, a project copy that differs, a project copy
with no shipped source beside it, only a plugin copy (no copy at all), and the guard hook
or jq missing. The checkout, the home folder and the PATH are built in ``tmp_path``.
"""

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from tests.skills.test_issue_estimate_apply import el

SCRIPT = Path(el.__file__)
AGENT = "---\nname: issue-estimator\n---\nbody\n"


class World:
    """A fake home folder, a fake checkout and a fake PATH with or without jq."""

    def __init__(self, base: Path):
        self.home = base / "home"
        self.root = base / "repo"
        self.bin = base / "bin"
        for folder in (
            self.home / ".claude" / "agents",
            self.home / ".claude" / "hooks",
            self.root / ".claude" / "agents",
            self.root / "src" / ("super" + "claude") / "agents",
            self.bin,
        ):
            folder.mkdir(parents=True)

    def hook(self, executable=True):
        path = self.home / ".claude" / "hooks" / "estimate-agent-guard.sh"
        path.write_text("#!/bin/bash\n")
        path.chmod(0o755 if executable else 0o644)

    def jq(self):
        path = self.bin / "jq"
        path.write_text("#!/bin/bash\n")
        path.chmod(0o755)

    def user(self, text=AGENT):
        (self.home / ".claude" / "agents" / "issue-estimator.md").write_text(text)

    def project(self, text=AGENT):
        (self.root / ".claude" / "agents" / "issue-estimator.md").write_text(text)

    def shipped(self, text=AGENT):
        folder = self.root / "src" / ("super" + "claude") / "agents"
        (folder / "issue-estimator.md").write_text(text)

    def run(self):
        jq = self.bin / "jq"  # the claim passes the output of `command -v jq`
        done = subprocess.run(
            [
                sys.executable,
                str(SCRIPT),
                "preflight",
                "--root",
                str(self.root),
                "--home",
                str(self.home),
                "--jq",
                str(jq) if jq.exists() else "",
            ],
            capture_output=True,
            text=True,
            env=dict(os.environ),
        )
        assert done.returncode == 0, done.stderr
        return json.loads(done.stdout)


@pytest.fixture
def world(tmp_path):
    w = World(tmp_path)
    w.hook()
    w.jq()
    return w


def test_the_user_level_agent_file_runs_with_copy_user(world):
    world.user()
    assert world.run() == {"run": True, "copy": "user", "cause": None}


def test_a_project_copy_identical_to_the_shipped_source_runs_with_copy_project(world):
    world.project()
    world.shipped()
    assert world.run() == {"run": True, "copy": "project", "cause": None}


def test_an_identical_project_copy_runs_whether_or_not_a_user_level_file_exists(world):
    world.project()
    world.shipped()
    world.user("---\nname: another\n---\n")
    assert world.run()["copy"] == "project"


def test_a_project_copy_that_differs_from_the_shipped_source_is_skipped(world):
    world.project(AGENT + "changed\n")
    world.shipped()
    result = world.run()
    assert result["run"] is False and result["copy"] == ""
    assert "differs from the shipped source" in result["cause"]


def test_a_differing_project_copy_is_skipped_even_with_a_user_level_file(world):
    world.user()
    world.project(AGENT + "changed\n")
    world.shipped()
    assert world.run()["run"] is False  # the project copy would be used instead


def test_a_project_copy_with_no_shipped_source_beside_it_is_skipped(world):
    world.project()
    result = world.run()
    assert (
        result["run"] is False and "differs from the shipped source" in result["cause"]
    )


def test_no_copy_at_all_or_only_a_plugin_copy_is_skipped(world):
    result = world.run()
    assert result == {
        "run": False,
        "copy": "",
        "cause": "not run, the estimator is not installed as a user-level agent",
    }


def test_the_guard_hook_missing_or_not_executable_is_skipped(world):
    world.user()
    (world.home / ".claude" / "hooks" / "estimate-agent-guard.sh").unlink()
    assert world.run()["cause"] == "guard hook not installed"
    world.hook(executable=False)
    assert world.run() == {
        "run": False,
        "copy": "",
        "cause": "guard hook not installed",
    }


def test_jq_missing_is_skipped(world):
    world.user()
    (world.bin / "jq").unlink()
    assert world.run()["cause"] == "guard hook not installed"


def test_preflight_writes_nothing(world):
    world.user()
    before = sorted(str(p) for p in world.root.rglob("*")) + sorted(
        str(p) for p in world.home.rglob("*")
    )
    world.run()
    after = sorted(str(p) for p in world.root.rglob("*")) + sorted(
        str(p) for p in world.home.rglob("*")
    )
    assert before == after


def test_the_real_checkout_mirror_is_identical_to_the_shipped_agent():
    """In this repository the project mirror of the agent, when present, matches the source."""
    root = Path(__file__).resolve().parents[2]
    shipped = root / "src" / ("super" + "claude") / "agents" / "issue-estimator.md"
    mirror = root / ".claude" / "agents" / "issue-estimator.md"
    if not mirror.is_file():
        pytest.skip("no project mirror (make sync-dev has not run)")
    assert mirror.read_bytes() == shipped.read_bytes()
