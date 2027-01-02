"""A rejected ``---`` block must not swallow the delimiter of the real one."""

from __future__ import annotations

import pytest

from superclaude.cli.pipeline.frontmatter import extract_frontmatter


@pytest.mark.parametrize("rules", [1, 3])
def test_horizontal_rules_before_the_frontmatter(rules):
    content = "Intro\n\n" + "---\n\nprose\n\n" * rules + "---\ntitle: x\n---\nbody\n"
    assert extract_frontmatter(content) == {"title": "x"}
