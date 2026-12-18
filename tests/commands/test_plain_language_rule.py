"""Static tests for the plain-language rule for documents a person decides on (issue 1298, design section 6).

Enforcement type: STATIC (text of the output style, the helper style and six templates).
Every test name holds ``plain_language`` so ``pytest -k plain_language`` selects them.

Red-then-green: the tests are written first and run on the unedited tree; the failing run is saved in the
task package (``artifacts/red-run.txt``). The rule text is read from RULE_FILE, the one place that the owner
decision D2 can move (the recommended D2-a answer is the Pragmatic output style).
"""

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
RULE_FILE = (
    ROOT / "src/superclaude/output-styles/pragmatic.md"
)  # owner switch D2: the file that holds the rule
HELPER_FILE = ROOT / "src/superclaude/output-styles/pragmatic-helper.md"

RULE_HEADING = "#### Documents a person decides on"
PREVIOUS_HEADING = "#### Decision requests"
NEXT_HEADING = "#### Status and wrap-ups"
SECTION_HEADING = "## In plain words"
SECTION_LINES = ("Background:", "What each answer does:", "Risks:")

# the document kinds the rule names (design decision DV-4), as the rule text writes them
IN_SET = (
    "hold files",
    "review reports",
    "issue summaries",
    "closeout comments",
    "issue bodies",
    "ask_format: 1",
)
OUT_SET = ("logs", "JSON", "ledgers", "return contracts", "other machine-read files")

# the helper sentence of FR-005; Task 10 changes this one constant if the 99-character fallback ships
HELPER_SENTENCE = "A file a person decides on opens with background, what each answer does, risks. Return asks to your parent."

# the six templates that carry the section (owner switch D1)
TEMPLATES = (
    "src/superclaude/skills/sc-issue-protocol/templates/issue-summary.md",
    "src/superclaude/skills/sc-issue-protocol/templates/flags-decision.md",
    "src/superclaude/skills/sc-reflect-protocol/refs/report-template.md",
    "src/superclaude/skills/sc-troubleshoot-protocol/refs/report-template.md",
    "src/superclaude/skills/sc-closeout-protocol/templates/closing-note.md",
    "src/superclaude/skills/sc-closeout-protocol/templates/not-done-note.md",
)


def _rule_text() -> str:
    return RULE_FILE.read_text(encoding="utf-8")


def _rule_section() -> str:
    """The text of the rule subsection: from its heading to the next heading of the same level."""
    text = _rule_text()
    assert RULE_HEADING in text, f"{RULE_HEADING!r} is missing from {RULE_FILE.name}"
    after = text.split(RULE_HEADING, 1)[1]
    return re.split(r"^#### ", after, maxsplit=1, flags=re.MULTILINE)[0]


def _plain_section(text: str) -> str:
    """The text of the `## In plain words` section: its heading to the next `## ` heading or the end."""
    assert SECTION_HEADING in text, f"{SECTION_HEADING!r} is missing"
    after = text.split(SECTION_HEADING, 1)[1]
    return re.split(r"^## ", after, maxsplit=1, flags=re.MULTILINE)[0]


def test_plain_language_rule_heading_occurs_once_and_after_decision_requests():
    text = _rule_text()
    assert text.count(RULE_HEADING) == 1
    assert text.index(PREVIOUS_HEADING) < text.index(RULE_HEADING)
    assert text.index(RULE_HEADING) < text.index(NEXT_HEADING)


@pytest.mark.parametrize("name", IN_SET)
def test_plain_language_rule_names_each_document_kind_it_covers(name):
    assert name in _rule_section()


@pytest.mark.parametrize("name", OUT_SET)
def test_plain_language_rule_names_each_document_kind_it_leaves_out(name):
    assert name in _rule_section()


def test_plain_language_rule_describes_the_section_and_its_limits():
    section = _rule_section()
    assert SECTION_HEADING in section
    for line in SECTION_LINES:
        assert line in section
    assert "No answer needed." in section
    assert "15 lines" in section


def test_plain_language_rule_keeps_a_machine_readable_header_first():
    section = _rule_section().lower()
    assert "machine-readable header" in section
    assert "first prose section" in section


def test_plain_language_helper_sentence_is_in_the_helper_style():
    assert HELPER_SENTENCE in HELPER_FILE.read_text(encoding="utf-8")


@pytest.mark.parametrize("template", TEMPLATES)
def test_plain_language_template_has_the_section_once_with_its_three_lines(template):
    text = (ROOT / template).read_text(encoding="utf-8")
    assert text.count(SECTION_HEADING) == 1, f"{template}: heading count"
    section = _plain_section(text)
    for line in SECTION_LINES:
        assert line in section, f"{template}: {line}"


def test_plain_language_reflect_template_keeps_its_machine_header_before_the_section():
    text = (ROOT / TEMPLATES[2]).read_text(encoding="utf-8")
    header_end = text.index("```", text.index("```yaml") + 3)
    assert header_end < text.index(SECTION_HEADING)
