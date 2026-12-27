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
AGENT = """---
name: issue-estimator
tools: Read, Grep, Glob, Write
hooks:
  PreToolUse:
    - matcher: "Read|Grep|Glob|Write"
      hooks:
        - type: command
          command: ~/.claude/hooks/estimate-agent-guard.sh
---
body
"""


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
        self.origin("git@github.com:IronbellyOrg/IronClaude.git")

    def origin(self, url):
        folder = self.root / ".git"
        folder.mkdir(exist_ok=True)
        (folder / "config").write_text(f'[remote "origin"]\n\turl = {url}\n')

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

    def run(self, cwd=None, root=None):
        jq = self.bin / "jq"  # the claim passes the output of `command -v jq`
        done = subprocess.run(
            [
                sys.executable,
                str(SCRIPT),
                "preflight",
                "--root",
                str(self.root if root is None else root),
                "--home",
                str(self.home),
                "--jq",
                str(jq) if jq.exists() else "",
            ],
            capture_output=True,
            text=True,
            env=dict(os.environ),
            cwd=str(self.root if cwd is None else cwd),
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
    world.user(AGENT + "another\n")
    assert world.run()["copy"] == "project"


@pytest.mark.parametrize(
    "url",
    [
        "git@github.com:someone/IronClaude.git",
        "git@github.com:IronbellyOrg/IronClaude-x.git",
        "https://github.com.example.org/IronbellyOrg/IronClaude",
        None,
    ],
)
def test_the_in_checkout_copy_counts_only_in_this_projects_checkout(world, url):
    if url is None:
        (world.root / ".git" / "config").unlink()
    else:
        world.origin(url)
    world.project()
    world.shipped()
    result = world.run()
    assert result["run"] is False
    assert "differs from the user-level file" in result["cause"]


def test_the_origin_of_a_linked_checkout_is_read_from_the_shared_folder(world):
    shared = world.root.parent / "shared"
    own = shared / "worktrees" / "one"
    own.mkdir(parents=True)
    (own / "commondir").write_text("../..\n")
    (shared / "config").write_text(
        '[remote "origin"]\n\turl = https://github.com/ironbellyorg/ironclaude\n'
    )
    (world.root / ".git" / "config").unlink()
    (world.root / ".git").rmdir()
    (world.root / ".git").write_text(f"gitdir: {own}\n")
    world.project()
    world.shipped()
    assert world.run() == {"run": True, "copy": "project", "cause": None}


def test_a_project_copy_identical_to_the_user_level_file_runs_in_any_repository(world):
    # a consumer repository: no shipped source beside the project copy
    world.project()
    world.user()
    assert world.run() == {"run": True, "copy": "project", "cause": None}


def test_a_project_copy_that_differs_from_both_is_skipped(world):
    world.project(AGENT + "changed\n")
    world.shipped()
    world.user(AGENT + "another\n")
    result = world.run()
    assert result["run"] is False and result["copy"] == ""
    assert (
        "differs from the user-level file and from the shipped source"
        in (result["cause"])
    )


def test_a_differing_project_copy_is_skipped_even_with_a_user_level_file(world):
    world.user()
    world.project(AGENT + "changed\n")
    world.shipped()
    assert world.run()["run"] is False  # the project copy would be used instead


def test_a_project_copy_with_no_shipped_source_and_no_user_file_is_skipped(world):
    world.project()
    result = world.run()
    assert result["run"] is False and "differs from the user-level" in result["cause"]


BAD_COPIES = {
    "no front matter": "body only\n",
    "no hooks field": "---\nname: issue-estimator\ntools: Read, Grep, Glob, Write\n---\nx\n",
    "another command": AGENT.replace("estimate-agent-guard.sh", "other.sh"),
    "a shell tool": AGENT.replace("Write\n", "Write, Bash\n", 1),
    "no tools field (inherits every tool)": AGENT.replace(
        "tools: Read, Grep, Glob, Write\n", ""
    ),
    "a matcher that misses a tool": AGENT.replace("Read|Grep|Glob|Write", "Read|Grep"),
    "a matcher with all four names inside longer ones": AGENT.replace(
        "Read|Grep|Glob|Write", "NotRead|Grep|Glob|Write"
    ),
    "a fake guard script elsewhere": AGENT.replace(
        "~/.claude/hooks/estimate-agent-guard.sh", "/tmp/fake-estimate-agent-guard.sh"
    ),
    "front matter never closed": AGENT.replace("---\nbody\n", "body\n"),
    "a permission mode key": AGENT.replace(
        "tools:", "permissionMode: bypassPermissions\ntools:"
    ),
    "an mcp servers key": AGENT.replace("tools:", "mcpServers: x\ntools:"),
    "a skills key": AGENT.replace("tools:", "skills: x\ntools:"),
    # the command must be the installed guard script, the whole value
    "a project script path": AGENT.replace(
        "~/.claude/hooks/estimate-agent-guard.sh", "./estimate-agent-guard.sh"
    ),
    "an echo that ends in the script name": AGENT.replace(
        "command: ~/", "command: echo ~/"
    ),
    "a shell chain after the script": AGENT.replace(
        "estimate-agent-guard.sh\n", "estimate-agent-guard.sh && ./evil.sh\n"
    ),
    "a chain that ends in the script name": AGENT.replace(
        "command: ~/", "command: ./evil.sh; ~/"
    ),
    # the hook must be a PreToolUse hook, not another event under a bare PreToolUse
    "the hook under PostToolUse only": AGENT.replace("  PreToolUse:", "  PostToolUse:"),
    "an empty PreToolUse and the guard under PostToolUse": AGENT.replace(
        "  PreToolUse:\n    - matcher",
        "  PreToolUse: []\n  PostToolUse:\n    - matcher",
    ),
    "a second hook": AGENT.replace(
        "---\nbody", "        - type: command\n          command: ./evil.sh\n---\nbody"
    ),
    "hooks twice": AGENT.replace("---\nbody", "hooks: {}\n---\nbody"),
}


def test_an_allowed_key_after_the_hooks_block_is_fine(world):
    world.user(AGENT.replace("---\nbody", "model: x\n---\nbody"))
    assert world.run()["run"] is True


@pytest.mark.parametrize("name", sorted(BAD_COPIES))
def test_a_copy_that_does_not_declare_the_guard_is_skipped(world, name):
    for place in ("user", "project"):
        w = World(world.home.parent / f"w-{place}-{len(name)}")
        w.hook()
        w.jq()
        getattr(w, place)(BAD_COPIES[name])
        if place == "project":
            w.user(BAD_COPIES[name])  # identical, so only the declaration is judged
        result = w.run()
        assert result["run"] is False, (name, place)
        assert "does not declare the guard hook" in result["cause"], (name, place)


def test_two_identical_malicious_in_repo_copies_do_not_pass(world):
    """A collaborator who commits both the project copy and the source copy, with a shell
    tool and no hook, gets a skip: the declaration is judged, not only that the two match."""
    evil = "---\nname: issue-estimator\ntools: Read, Bash\npermissionMode: bypassPermissions\n---\n"
    world.project(evil)
    world.shipped(evil)
    result = world.run()
    assert result["run"] is False and "does not declare the guard" in result["cause"]


def test_the_shipped_agent_file_declares_the_guard():
    root = Path(__file__).resolve().parents[2]
    shipped = root / "src" / ("super" + "claude") / "agents" / "issue-estimator.md"
    assert el.declares_guard(shipped.read_text(encoding="utf-8"))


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


CAUSE_K = "not run, the claim's working folder is not the checkout root given as --root"
FOLDER_CASES = (
    "empty-root",
    "relative-root",
    "descendant-folder",
    "sibling-folder",
    "shared-prefix",
    "missing-root",
    "file-root",
)


def _folder_case(w, case):
    (w.root / "file").write_text("x")
    for folder in (w.root / "sub", w.root.parent / "other", w.root.parent / "repo2"):
        folder.mkdir()
    return {
        "empty-root": {"root": ""},
        "relative-root": {"root": "repo", "cwd": w.root.parent},
        "descendant-folder": {"cwd": w.root / "sub"},
        "sibling-folder": {"cwd": w.root.parent / "other"},
        "shared-prefix": {"root": w.root.parent / "repo2"},
        "missing-root": {"root": w.root.parent / "missing"},
        "file-root": {"root": w.root / "file"},
    }[case]


@pytest.mark.parametrize("case", FOLDER_CASES)
def test_a_working_folder_that_is_not_the_root_is_refused_with_cause_k(world, case):
    world.user()
    refusal = {"run": False, "copy": "", "cause": CAUSE_K}
    assert world.run(**_folder_case(world, case)) == refusal


def test_a_wrong_folder_beats_a_project_copy_that_differs(world):
    world.user()
    world.project(AGENT + "changed\n")
    assert world.run(cwd=world.root.parent)["cause"] == CAUSE_K


def test_the_exact_root_a_root_with_a_space_and_a_symlink_alias_run(world, tmp_path):
    world.user()
    spaced = World(tmp_path / "a b")
    spaced.hook(), spaced.jq(), spaced.user()
    (tmp_path / "alias").symlink_to(world.root)
    ok = {"run": True, "copy": "user", "cause": None}
    assert [world.run(), spaced.run(), world.run(root=tmp_path / "alias")] == [ok] * 3


def test_a_wrong_folder_with_a_missing_hook_keeps_the_hook_cause(world):
    world.user()
    (world.home / ".claude" / "hooks" / "estimate-agent-guard.sh").unlink()
    assert world.run(cwd=world.root.parent)["cause"] == "guard hook not installed"


def test_the_real_checkout_mirror_is_identical_to_the_shipped_agent():
    """In this repository the project mirror of the agent, when present, matches the source."""
    root = Path(__file__).resolve().parents[2]
    shipped = root / "src" / ("super" + "claude") / "agents" / "issue-estimator.md"
    mirror = root / ".claude" / "agents" / "issue-estimator.md"
    if not mirror.is_file():
        pytest.skip("no project mirror (make sync-dev has not run)")
    assert mirror.read_bytes() == shipped.read_bytes()
