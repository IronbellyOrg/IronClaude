"""validate-tests needs a target and names no missing default folder (issue 1783)."""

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
