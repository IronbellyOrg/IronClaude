"""The pinned copy of the workflow in the private home of a job."""

import difflib
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest
import sandbox
from test_sandbox import build, make_world

SUITE = Path(__file__).resolve().parents[1]
TARGET = "src/superclaude/commands/workflow.md"
SENTENCE = "STANDIN-MARKER: this harmless sentence shows which workflow copy a session read."
PLAN = "/sc:workflow ISSUE.md --unattended --depth quick --report-dir .dev/job/1-plan"


def write_patch(folder, old_line=None):
    """A patch against the workflow command file at HEAD that adds one sentence at its end."""
    show = subprocess.run(
        ["git", "show", f"HEAD:{TARGET}"], cwd=SUITE, capture_output=True, text=True, check=True
    )
    old = show.stdout.splitlines(keepends=True)
    if old_line:  # a patch whose context is not in the file
        old = [*old[:-1], old_line]
    diff = difflib.unified_diff(old, [*old, SENTENCE + "\n"], f"a/{TARGET}", f"b/{TARGET}")
    patch = folder / "fault.patch"
    patch.write_text("".join(diff))
    return patch


@pytest.fixture(scope="module")
def patched(tmp_path_factory):
    tmp = tmp_path_factory.mktemp("copy")
    world = make_world(tmp)
    world.box = build(world, fault_patch=write_patch(tmp))
    return world


def test_commands_and_skills_are_laid_out_as_an_install_does(patched):
    claude = patched.box.home / ".claude"
    assert (claude / "commands/sc/workflow.md").is_file()
    assert (claude / "skills/sc-workflow-protocol/SKILL.md").is_file()
    assert (claude / "WORKER-CONTRACT.md").is_file()
    assert (claude / "rules").is_dir() and (claude / "templates").is_dir()
    assert not (claude / "hooks").exists() and not (claude / "output-styles").exists()
    assert (patched.box.root / "workflow" / TARGET).is_file()


def test_every_agent_inherits_its_model_except_the_grader(patched):
    agents = sorted((patched.box.home / ".claude/agents").glob("*.md"))
    with_header = [p for p in agents if p.read_text().startswith("---\n")]
    assert len(with_header) > 50
    for path in with_header:
        header = path.read_text().split("\n---", 1)[0]
        want = "model: haiku" if path.name == "finding-grader.md" else "model: inherit"
        assert re.findall(r"(?m)^model:.*$", header) == [want], path.name


def test_no_skill_or_command_grants_tools(patched):
    claude = patched.box.home / ".claude"
    files = [*(claude / "skills").rglob("*.md"), *(claude / "commands").rglob("*.md")]
    assert len(files) > 100
    assert not [p for p in files if re.search(r"(?m)^allowed-tools:", p.read_text())]


def test_the_fault_patch_reaches_the_installed_command(patched):
    assert SENTENCE in (patched.box.home / ".claude/commands/sc/workflow.md").read_text()


def test_a_patch_that_does_not_apply_stops_the_build(tmp_path):
    world = make_world(tmp_path)
    with pytest.raises(sandbox.SandboxError) as caught:
        build(world, fault_patch=write_patch(tmp_path, "a line the file does not hold\n"))
    assert caught.value.code == "E-PATCH"
    assert not list(world.base.glob("job-*"))


def test_a_second_patch_is_refused(tmp_path):
    world = make_world(tmp_path)
    patch = write_patch(tmp_path)
    with pytest.raises(sandbox.SandboxError) as caught:
        build(world, fault_patch=[patch, patch])
    assert caught.value.code == "E-PATCH"
    assert not list(world.base.glob("job-*"))


def test_the_starter_runs_the_code_of_the_copy(patched):
    box = patched.box
    assert shutil.which("superclaude", path=box.env["PATH"]) == str(box.bin / "superclaude")
    done = subprocess.run(["superclaude", "--help"], env=box.env, cwd=box.repo, capture_output=True, text=True)
    assert done.returncode == 0, done.stderr
    assert "Usage" in done.stdout


def test_the_interpreter_imports_superclaude_from_the_copy(patched):
    box = patched.box
    source = box.root / "workflow" / "src"
    assert f'PYTHONPATH="{source}"' in (box.bin / "superclaude").read_text()
    done = subprocess.run(
        [sys.executable, "-c", "import superclaude; print(superclaude.__file__)"],
        env={**box.env, "PYTHONPATH": str(source)},
        cwd=box.repo,
        capture_output=True,
        text=True,
        check=True,
    )
    assert source in Path(done.stdout.strip()).parents


def test_a_session_file_quotes_the_marker_of_the_patched_copy(patched):
    box = patched.box
    env = {**box.env, "STANDIN_SCENARIO": "marker", "STANDIN_LOG": str(box.root / "standin-claude.log")}
    done = subprocess.run(
        [str(SUITE / "standin" / "claude")], input=PLAN, env=env, cwd=box.repo, capture_output=True, text=True
    )
    assert done.returncode == 0, done.stderr
    sessions = [p for p in (box.home / ".claude/projects").rglob("*") if p.is_file()]
    assert sessions and any(SENTENCE in p.read_text() for p in sessions)
