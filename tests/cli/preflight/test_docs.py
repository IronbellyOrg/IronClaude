"""The user guide's preflight section says what the code does (issue 612)."""

from __future__ import annotations

import re
from pathlib import Path

import pytest

from superclaude.cli.preflight import screen

ROOT = Path(__file__).resolve().parents[3]
GUIDE = ROOT / "docs/user-guide/cli-groups.md"
INSTALL = ROOT / "docs/getting-started/installation.md"
RESULT = "https://github.com/IronbellyOrg/IronClaude/issues/611#issuecomment-7388192555"

ROWS = [
    ("`answered`", "none", "`yes`"),
    ("`abstained`", "`unsure`", "`yes`"),
    ("`abstained`", "`none_fit`", "`yes`"),
    ("`overridden`", "none", "`no`"),
    ("`fallback`", "`type_given`", "`no`"),
    ("`fallback`", "`no_mcp`", "`no`"),
    ("`fallback`", "`unattended`", "`no`"),
    ("`fallback`", "`no_description`", "`no`"),
    ("`fallback`", "`too_long`", "`no`"),
    ("`fallback`", "`secret_like`", "`no`"),
    ("`fallback`", "`no_key`", "`no`"),
    ("`fallback`", "`unsafe_address`", "`no`"),
    ("`error`", "`timeout`", "`unknown`"),
    ("`error`", "`connection_failed`", "`unknown`"),
    ("`error`", "`http_<code>`", "`yes`"),
    ("`error`", "`connection_lost`", "`yes`"),
    ("`error`", "`bad_reply`", "`yes`"),
    ("`error`", "`internal`", "`no` or `unknown`"),
]

# Every number in the section, in order. A new number fails the timing test
# whatever its unit; add it here only when it is not a timing figure.
NUMBERS = (
    "611 611 7388192555 one one ten 1 0 2 one two one one two 4 one one "
    "200 200 2,000 8 64 six 8 three one 200 six one 8 2 0.7 0.3 0.7 0.3 "
    "2,000 1,048,576 200 299 1 2 3 4"
).split()
NUMBER = (
    r"(?:\d+(?:[.,]\d+)*|[\u00bc-\u00be]"
    r"|(?<![a-z])(?:zero|one|two|three|four|five|six|seven|eight|nine|ten"
    r"|eleven|twelve|(?:thir|four|fif|six|seven|eigh|nine)teen"
    r"|(?:twen|thir|for|fif|six|seven|eigh|nine)ty"
    r"|hundred|thousand|million|half|quarter|couple|dozen)s?(?![a-z]))"
)
UNIT = (
    r"second|minute|hour"
    r"|(?<![a-z])(?:[mnu\u00b5\u03bc]?secs?|[mn\u00b5\u03bc]s|mins?|hrs?"
    r"|days?|daily|weeks?|weekly|wks?|fortnights?|months?|monthly"
    r"|years?|yearly|yrs?)(?![a-z])"
    rf"|{NUMBER}[\s-]*(?:us|[smhd])(?![a-z])"
)


def _section() -> str:
    text = GUIDE.read_text(encoding="utf-8")
    begin = text.index("\n## `superclaude preflight`\n")
    after = text.find("\n## ", begin + 1)
    return text[begin : after if after != -1 else len(text)]


def test_the_secret_check_lists_are_copied_word_for_word() -> None:
    doc = screen.__doc__
    held, misses = doc.split("\nHeld:\n")[1].split("\nKnown misses:\n")
    section = _section().splitlines()
    for block in (held, misses):
        lines = [line for line in block.splitlines() if line.startswith("- ")]
        assert lines
        for line in lines:
            assert line in section, line


def test_the_section_states_what_a_reader_needs() -> None:
    section = _section()
    for needed in (
        "`JEV_API_URL`",
        "`JEV_API_KEY`",
        "`TYPESAFE_API_KEY` is not read",
        "leave `JEV_API_KEY` unset",
        "not an off switch",
        "one paid call",
        "no limit for public repositories or private content",
        "passes the text, address and key checks below",
        "not yet confirmed live",
        "Use an `https` address in `JEV_API_URL` whenever the gateway offers it.",
        "the access key and the typed text travel unencrypted",
        RESULT,
    ):
        assert needed in section, needed


def test_the_section_says_the_typed_text_is_still_recorded() -> None:
    (paragraph,) = [
        line for line in _section().splitlines() if line.startswith("Held or not")
    ]
    assert "Held or not, the typed text is still recorded." in paragraph
    assert "The app keeps it in its transcript." in paragraph
    assert "Troubleshoot itself copies" in paragraph
    for place in (
        "header `issue:` line",
        "folder name",
        "the report",
        "evidence card",
        "code search",
        "web search",
    ):
        assert place in paragraph, place


def _units(text: str) -> list[str]:
    return [found.group() for found in re.finditer(UNIT, text, re.IGNORECASE)]


def _numbers(text: str) -> list[str]:
    return [found.group() for found in re.finditer(NUMBER, text, re.IGNORECASE)]


def test_the_section_holds_no_timing_figure() -> None:
    section = _section()
    assert _units(section) == []
    assert _numbers(section) == NUMBERS


@pytest.mark.parametrize(
    "form",
    [
        "4-7 min",
        "2 mins",
        "1 hour",
        "3 hours",
        "an hour",
        "an hr",
        "2 h",
        "half a second",
        "a 5-second limit",
        "sub-second",
        "a few secs",
        "5s",
        "200 s",
        "5 ms",
        "five s",
        "five-minute",
        "a couple of days",
    ],
)  # made-up samples
def test_a_time_unit_is_caught_in_any_form(form: str) -> None:
    assert _units(form)


@pytest.mark.parametrize("form", ["0:05", "a limit of 5", "after five", "5 ticks"])
def test_a_new_number_is_caught_without_a_known_unit(form: str) -> None:
    assert _numbers(f"{_section()} {form}") != NUMBERS


def test_the_status_table_lists_every_status_reason_and_sent_value() -> None:
    rows = []
    for line in _section().splitlines():
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if line.startswith("| `") and len(cells) == 4 and cells[0] != "`sent`":
            rows.append((cells[0], cells[1], cells[3]))
    assert rows == ROWS


def test_the_type_rules_are_given_in_order() -> None:
    section = _section()
    rules = [
        "1. A `--type` you gave is used.",
        "2. An `answered` result gives its type.",
        "3. An `abstained` result leaves the type unset.",
        "4. In every other case, a missing result included, the keyword list is used.",
    ]
    places = [section.index(rule) for rule in rules]
    assert places == sorted(places)
    assert "For `fallback` and `error`" not in section


def test_the_guide_table_and_the_install_guide_point_to_the_section() -> None:
    guide = GUIDE.read_text(encoding="utf-8")
    assert "\n| `preflight` (new since 6.5.0) |" in guide
    link = "../user-guide/cli-groups.md#superclaude-preflight"
    assert link in INSTALL.read_text(encoding="utf-8")
