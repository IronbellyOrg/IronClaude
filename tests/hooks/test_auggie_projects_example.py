"""The shipped project list example names no machine's paths (issue 1775, finding C-1403)."""

from pathlib import Path

EXAMPLE = (
    Path(__file__).resolve().parents[2]
    / "src/superclaude/hooks/auggie-projects.txt.example"
)


def test_every_line_of_the_example_is_a_comment():
    lines = [line for line in EXAMPLE.read_text().splitlines() if line.strip()]
    assert lines
    assert all(line.startswith("#") for line in lines), lines
