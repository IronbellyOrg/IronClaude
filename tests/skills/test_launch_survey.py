"""The launcher survey names every file that matches a launcher pattern (issue 1082)."""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "src" / "superclaude"
DOC = ROOT / "docs" / "developer-guide" / "worker-launch-survey.md"
INDEX = ROOT / "docs" / "developer-guide" / "documentation-index.md"

LAUNCHER = re.compile(
    rb"ClaudeProcess|Supervisor\(|agent launch|terminal create"
    rb"|[\[(]\s*[\"']claude[\"']\s*,"
)

# Candidates the issue names; `ccsession` starts Claude without matching the pattern.
CANDIDATES = (
    "/sc:implement",
    "/sc:reflect",
    "/sc:cli-eval",
    "`src/superclaude/cli/pipeline/process.py`",
    "`src/superclaude/cli/reflect/runner.py:669`",
    "`src/superclaude/cli/eval/claude_process.py`",
    "`src/superclaude/skills/ccsession-tag/ccsession`",
)


def _matching(root: Path) -> list[str]:
    """Every file under `root`, whatever its extension, that matches the pattern."""
    return sorted(
        path.relative_to(root).as_posix()
        for path in root.rglob("*")
        if path.is_file()
        and "__pycache__" not in path.parts
        and LAUNCHER.search(path.read_bytes())
    )


def _unnamed(text: str, files: list[str]) -> list[str]:
    """The files the document does not name as `src/superclaude/<file>[:line]`."""
    return [
        name
        for name in files
        if not re.search(rf"`src/superclaude/{re.escape(name)}(?::\d+)?`", text)
    ]


def test_every_matching_file_is_named_in_the_survey() -> None:
    files = _matching(SRC)
    assert files
    assert _unnamed(DOC.read_text(encoding="utf-8"), files) == []


def test_the_check_fails_when_a_matching_file_is_removed_from_the_document() -> None:
    text = DOC.read_text(encoding="utf-8")
    for name in _matching(SRC):
        broken = text.replace(f"src/superclaude/{name}", "")
        assert _unnamed(broken, [name]) == [name], name


def _surfaces() -> list[str]:
    """Each command with the skill it loads, and each skill that has no command."""
    commands = {p.stem for p in (SRC / "commands").glob("*.md")} - {"README"}
    paired = {f"sc-{c}-protocol" for c in commands} | {f"sc-{c}" for c in commands}
    skills = {
        p.name
        for p in (SRC / "skills").iterdir()
        if p.is_dir() and p.name != "__pycache__"
    }
    return sorted(f"/sc:{c}" for c in commands) + sorted(skills - paired)


def test_every_surface_has_one_table_row() -> None:
    lines = DOC.read_text(encoding="utf-8").splitlines()
    names = [ln.split("|")[1] for ln in lines if ln.startswith("| ")]
    for surface in _surfaces():
        assert sum(f"`{surface}`" in name for name in names) == 1, surface


def test_the_search_covers_markdown_and_extensionless_files(tmp_path: Path) -> None:
    (tmp_path / "notes.md").write_text("run orca terminal create\n")
    (tmp_path / "launcher").write_text('argv = [\n    "claude",\n    "-p",\n]\n')
    (tmp_path / "plain.py").write_text("print('claude')\n")
    cache = tmp_path / "__pycache__"
    cache.mkdir()
    (cache / "x.pyc").write_bytes(b"ClaudeProcess")
    assert _matching(tmp_path) == ["launcher", "notes.md"]


def test_the_survey_holds_the_decision_and_the_named_candidates() -> None:
    text = DOC.read_text(encoding="utf-8")
    for heading in (
        "## Placement decision",
        "## Survey",
        "## Files that match a launcher pattern but start nothing",
    ):
        assert f"\n{heading}\n" in text, heading
    for unchanged in ("Launch guard hook", "Orca helper", "New package code"):
        row = next(ln for ln in text.splitlines() if ln.startswith(f"| {unchanged}"))
        assert "**Not changed.**" in row, unchanged
    for name in CANDIDATES:
        assert name in text, name
    assert "(worker-launch-survey.md)" in INDEX.read_text(encoding="utf-8")
