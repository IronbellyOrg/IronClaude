"""A project file may not replace reflect-reviewer with a stronger agent (issue 2104)."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest

_SRC = Path(__file__).resolve().parents[2] / "src/superclaude"
_SCRIPT = _SRC / "skills/sc-reflect-protocol/scripts/check_reviewer.py"
_SPEC = importlib.util.spec_from_file_location("check_reviewer", _SCRIPT)
checker = importlib.util.module_from_spec(_SPEC)
# A __pycache__ in the skill folder would carry a source path the reflect tests count.
_WRITE, sys.dont_write_bytecode = sys.dont_write_bytecode, True
_SPEC.loader.exec_module(checker)
sys.dont_write_bytecode = _WRITE
_SHIPPED = (_SRC / "agents/reflect-reviewer.md").read_text(encoding="utf-8")

_HEAD = "---\nname: reflect-reviewer\ndescription: x\n"


def test_shipped_reviewer_passes() -> None:
    assert checker.problem(_SHIPPED) is None
    tools = next(x for x in _SHIPPED.splitlines() if x.startswith("tools:"))
    assert {t.strip() for t in tools[6:].split(",")} == checker.TOOLS


@pytest.mark.parametrize(
    "text",
    [
        _HEAD + "---\n",  # no tools: every tool
        _HEAD + "tools: Read, Bash\n---\n",
        _HEAD + "tools: Read\npermissionMode: bypassPermissions\n---\n",
        _HEAD + "tools: Read\nhooks: x\n---\n",
        _HEAD + "tools: Read\ntools: Read\n---\n",
        _HEAD + "tools:\n  - Read\n---\n",
        '---\nname: "reflect\\x2dreviewer"\n---\n',
        "---\n{name: reflect-reviewer}\n---\n",
        "---\nname: other\nname: reflect-reviewer\ntools: Read\n---\n",
        _HEAD.replace("x\n", "x ---\n") + "tools: Read\n---\n",  # block ends early
        _HEAD.replace("x\n", "x\u2028tools: Read\n") + "---\n",
        _HEAD.replace("x\n", '"a\n') + 'tools: Read\ncategory: c"\n---\n',
        "---\ufeff\nname: reflect-reviewer\n---\n",
        '---\ndescription: "a\nname: other\nb"\n!!str name: reflect-reviewer\n---\n',
        "---\nname: a" + " " * checker.MAX_LINE + "b\n---\n",
    ],
)
def test_stronger_or_unreadable_definition_is_refused(text: str) -> None:
    assert checker.problem(text)


def test_only_project_definitions_of_the_name_are_judged(tmp_path: Path) -> None:
    home = tmp_path / "home"
    project = home / "work/repo"
    for base in (home, project):
        (base / ".claude/agents").mkdir(parents=True)
    (home / ".claude/agents/reflect-reviewer.md").write_text(_HEAD + "---\n")
    (project / ".claude/agents/other.md").write_text("---\nname: other\n---\n")
    assert checker.check(project, home) == []
    # a nested file with another file name still takes the agent name
    (project / ".claude/agents/sub").mkdir()
    (project / ".claude/agents/sub/x.md").write_text(_HEAD + "---\n")
    assert len(checker.check(project, home)) == 1
    assert len(checker.check(project / "deeper", home)) == 1
    assert len(checker.check(home, home, (project,))) == 1  # an added folder


def test_endless_oversized_or_countless_entries_are_refused(tmp_path: Path) -> None:
    home = tmp_path / "home"
    agents = tmp_path / "repo/.claude/agents"
    agents.mkdir(parents=True)
    (agents / "zero.md").symlink_to("/dev/zero")
    (agents / "big.md").write_bytes(b"x" * (checker.MAX_BYTES + 1))
    assert len(checker.check(tmp_path / "repo", home)) == 2
    for i in range(checker.MAX_ENTRIES):
        (agents / f"{i}.txt").touch()
    assert "entries" in checker.check(tmp_path / "repo", home)[-1]


@pytest.mark.parametrize(
    "path",
    [
        "skills/sc-reflect-protocol/SKILL.md",
        "skills/sc-workflow-protocol/refs/remediation.md",
    ],
)
def test_the_places_that_start_the_reviewer_run_the_check(path: str) -> None:
    text = (_SRC / path).read_text(encoding="utf-8")
    assert (
        "--no-config ~/.claude/skills/sc-reflect-protocol/scripts/check_reviewer.py"
        in text
    )
