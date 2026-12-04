"""Files retired by the routing consolidation stay retired and unlinked."""

from __future__ import annotations

import os
import re
from pathlib import Path

import pytest

_REPO = Path(__file__).resolve().parents[2]

_RETIRED = [
    "src/superclaude/core/ORCHESTRATOR.md",
    "src/superclaude/core/COMMANDS.md",
    "src/superclaude/core/PERSONAS.md",
    "src/superclaude/core/MODES.md",
    "src/superclaude/core/FLAGS.md",
    "src/superclaude/core/MCP.md",
    "plugins/superclaude/core/FLAGS.md",
    "docs/reference/examples-cookbook.md",
    "docs/reference/basic-examples.md",
    "docs/reference/advanced-workflows.md",
    "docs/reference/advanced-patterns.md",
    "docs/reference/integration-patterns.md",
    "docs/reference/commands-list.md",
    "docs/reference/suggested-commands.md",
    "docs/reference/comprehensive-features.md",
    "docs/guides/SuperClaude-Developer-Guide-Commands-Skills-Agents.md",
    "docs/generated/contributor-knowledge-base/commands-skills-cross-reference.md",
    "commands/sc-git.md",
]
_LINK_RE = re.compile(r"\]\(([^)\s#]+)")


def test_retired_files_are_gone():
    present = [p for p in _RETIRED if (_REPO / p).exists()]
    assert not present, present


def _points_at_retired_file(path: Path, target: str, retired: set[Path]) -> bool:
    # Normalize '..' without filesystem access. Historical working-record links
    # are references, not shipped inputs, and must never be stat'ed or opened.
    lexical = Path(os.path.abspath(path.parent / target))
    if lexical in retired:
        return True
    if lexical.is_relative_to(_REPO / ".dev"):
        return False
    # Keep real resolution for shipped links, including symlinks to retired files.
    return lexical.resolve() in retired


def test_no_markdown_link_points_at_a_retired_file():
    retired = {(_REPO / p).resolve() for p in _RETIRED}
    files = [_REPO / "README.md"]
    for root in ("src/superclaude", "plugins/superclaude", "docs"):
        files += sorted((_REPO / root).rglob("*.md"))
    bad = []
    for path in files:
        for target in _LINK_RE.findall(path.read_text(encoding="utf-8")):
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            if _points_at_retired_file(path, target, retired):
                bad.append(f"{path.relative_to(_REPO)} -> {target}")
    assert not bad, bad


@pytest.mark.parametrize(
    "target",
    [
        "../.dev/releases/current/cliEval/decisions.md",
        "../.dev/issues/923/rescore/missing.md",
    ],
)
def test_historical_links_do_not_probe_working_records(target):
    # The ordinary test guard makes any stat/open of these paths an error.
    assert not _points_at_retired_file(_REPO / "docs/example.md", target, set())


@pytest.mark.parametrize(
    "target",
    [
        "../src/superclaude/core/ORCHESTRATOR.md",
        "../.dev/../src/superclaude/core/ORCHESTRATOR.md",
    ],
)
def test_missing_retired_link_is_still_rejected(target):
    retired = {_REPO / "src/superclaude/core/ORCHESTRATOR.md"}
    assert _points_at_retired_file(_REPO / "docs/example.md", target, retired)


def test_symlink_to_retired_file_is_still_rejected(tmp_path):
    missing = tmp_path / "retired.md"
    alias = tmp_path / "alias.md"
    alias.symlink_to(missing)
    assert _points_at_retired_file(tmp_path / "index.md", "alias.md", {missing})
