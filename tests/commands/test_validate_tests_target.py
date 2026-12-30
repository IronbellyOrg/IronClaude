"""validate-tests needs a target and names no missing default folder (issue 1783)."""

import re
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[2]
_FILES = [
    "src/superclaude/commands/validate-tests.md",
    "src/superclaude/skills/sc-validate-tests-protocol/SKILL.md",
    "src/superclaude/core/HOW-WE-WORK.md",
    "docs/testing/release/G10-eval.md",
]


def test_no_missing_default_folder_is_named():
    for name in _FILES:
        assert "tests/sc-task" not in (_ROOT / name).read_text(encoding="utf-8"), name


def test_command_says_the_target_is_required():
    text = (_ROOT / _FILES[0]).read_text(encoding="utf-8")
    assert "required; there is no default" in text


def test_no_test_suite_is_invented():
    """The repository ships no suite, so neither file states counts (issue 1781)."""
    for name in _FILES[:2]:
        text = (_ROOT / name).read_text(encoding="utf-8")
        for pattern in (
            r"\d+ tests",
            r"\d+/\d+",
            r"\d+ test cases",
            r"\|\s*`\w+`\s*\|\s*\d+\s*\|",
        ):
            assert not re.search(pattern, text), (name, pattern)
        assert "tier-keywords" not in text and "strict_wins" not in text, name
        assert "ships no test files" in text, name


def test_report_flag_has_a_tool_that_writes():
    for name in _FILES[:2]:
        lines = (_ROOT / name).read_text(encoding="utf-8").splitlines()
        tools = next(line for line in lines if line.startswith("allowed-tools:"))
        assert "Write" in [t.strip() for t in tools.split(":", 1)[1].split(",")], name
