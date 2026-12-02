"""Every distributable command must open with a frontmatter delimiter."""

from pathlib import Path

from superclaude.cli.install_commands import _EXCLUDE_FILES

ROOT = Path(__file__).resolve().parents[2]
COMMANDS = ROOT / "src/superclaude/commands"


def test_distributable_commands_have_opening_frontmatter_delimiters():
    commands = [
        path
        for path in sorted(COMMANDS.glob("*.md"))
        if path.name not in _EXCLUDE_FILES
    ]
    assert commands, f"No distributable commands found in {COMMANDS}"
    missing = [
        str(path.relative_to(ROOT))
        for path in commands
        if not path.read_text(encoding="utf-8").startswith("---\n")
    ]
    assert not missing, "Commands missing opening frontmatter delimiter:\n" + "\n".join(
        missing
    )
