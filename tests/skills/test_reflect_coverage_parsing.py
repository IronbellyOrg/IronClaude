"""Pins reflect's requirement-ID rule and parse-density guard (issue 899).

The `/sc:issue` claim writes an `sc:issue:criteria` block whose bullets are
`REQ-<issue><ddd>` IDs. They reach reflect as ordinary parsed IDs only while
the `ID_REGEX` line of `coverage-mapping.md` and the Step 1B.2b guard of the
reflect `SKILL.md` stay as they are, so both are pinned here. No other test
pinned either before this file.
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REFLECT = ROOT / "src" / "superclaude" / "skills" / "sc-reflect-protocol"
COVERAGE_MAPPING = REFLECT / "refs" / "coverage-mapping.md"
REFLECT_SKILL = REFLECT / "SKILL.md"

EXPECTED_REGEX = r"\b(R-\d+|REQ-\d+|SPEC-\d+|T-\d+)\b"


def _id_regex_line() -> str:
    text = COVERAGE_MAPPING.read_text(encoding="utf-8")
    section = text.split("## Requirement-ID parsing rules", 1)[1]
    match = re.search(r'^ID_REGEX = r"(.*)"$', section, re.M)
    assert match, "ID_REGEX line missing from the Requirement-ID parsing rules section"
    return match.group(1)


def _compiled() -> re.Pattern:
    return re.compile(_id_regex_line())


def test_id_regex_line_is_pinned():
    assert _id_regex_line() == EXPECTED_REGEX


def test_generated_ids_parse_as_one_whole_token():
    regex = _compiled()
    assert regex.findall("- REQ-899001: first criterion") == ["REQ-899001"]
    assert regex.findall("- REQ-899002: second criterion") == ["REQ-899002"]


def test_shortened_and_foreign_forms_do_not_give_a_block_id():
    regex = _compiled()
    assert regex.findall("AC-1") == []
    # A hyphenated tail collapses to the shorter token: not a REQ-899001-style ID.
    assert regex.findall("REQ-899-1") == ["REQ-899"]


def test_incidental_token_matches_until_its_hyphen_is_neutralised():
    regex = _compiled()
    assert regex.findall("rows R-6 and T-1000") == ["R-6", "T-1000"]
    assert regex.findall("rows R‑6 and T‑1000") == []


def test_parse_density_guard_text_is_pinned():
    text = REFLECT_SKILL.read_text(encoding="utf-8")
    step = text.split("**Step 1B.2b", 1)[1].split("**Step 1B.3", 1)[0]
    assert "inferred_count > parsed_count" in step
    assert "coverage_degraded: parsed-sparse" in step
    assert "FORBID the Tier-1 stop" in step


def test_coverage_mapping_carries_the_issue_criteria_note():
    text = " ".join(COVERAGE_MAPPING.read_text(encoding="utf-8").split())
    assert "`sc:issue:criteria` block written by `/sc:issue`" in text
    assert "`REQ-<issue><ddd>` bullets are ordinary parsed IDs" in text
    assert "the block's marker line holds no ID-shaped token" in text
