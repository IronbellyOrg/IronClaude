"""Pins for the Diffgate fold into the Review Loop of ``/sc:spec-panel`` (issue 877).

The fold is prose only: Review Loop bullets 5 and 6 of both command copies state
three contracts that the earlier text stated only partly (a disclosed count of
held-back critical or major findings, a fix map that names the changed hunk per
finding, and a re-review surface limited to the changed hunks plus the prior
blocking findings). Nothing from the archived Diffgate program is copied.

These are static text checks of both command copies. They do not claim that a
model obeys the prose.

Five behaviours exist only for the archived Diffgate program and are NOT written
here, because a prose fold has nothing to run them against: stale baseline,
duplicated finding id, out-of-order review, edit spanning a section boundary,
incorrect fix mapping.

Survival pins (bullets 1 to 4 and 7, the hard-gate section, the source copy's
``## Unattended mode`` section and its second usage line) were computed once from
the base commit ca3435a9bd91feccad28811a70d9d692baa1887e with the helpers below.
The plugin copy has no ``## Unattended mode`` section: that is an existing
difference this change does not fix, and no check here forces one.

Enforcement type: STATIC - assertions over the text of both spec-panel copies.
"""

from __future__ import annotations

import hashlib
from pathlib import Path

import pytest

_REPO = Path(__file__).resolve().parents[2]
SRC = "src/superclaude/commands/spec-panel.md"
PLUGIN = "plugins/superclaude/commands/spec-panel.md"
SPEC_PANELS = (SRC, PLUGIN)
spec_panel = pytest.mark.parametrize("rel", SPEC_PANELS)

# Pins computed from base commit ca3435a9bd91feccad28811a70d9d692baa1887e.
# Bullets 1 and 4 were re-pinned for issue 733 (review cap 3 to 4 reviews): the
# `review: N of 3` header reads `of 4` and the Cap bullet carries the new cap
# numbers; nothing else in them changed.
BULLET_SHA256 = {
    1: "32e5b182beff335a722ae24fc9e9d7aba128265bba5de724d2b5f6ad1b9c25d5",
    2: "d1fc3576904b647bfad0d672e3b4669a94abae498faf9082d8e9398ee89dfb05",
    3: "dceca1dd36a5500849f6a09c22ec0439b3119835c11142571d18facc46badb88",
    4: "c05f80668cc1f3f5f3e1e7355af9ab94a9091d3b751d23686e37cf6b995788d7",
    7: "0bb0fc7ffce434c4cf1d7bd16d5afe03b2e32ec09028da6aa87123de3a7e0e23",
}
HARD_GATE_SHA256 = {
    SRC: "6f14a8f760d826728cc34a2c71d32a2de789bab6606fee25f4a6b0774f654cef",
    PLUGIN: "0c9d2c9b5a901c9e41dad1744e387516efce0f167d6f62c1f7a84955ce1d7b07",
}
UNATTENDED_SECTION_SHA256 = (
    "a7138ef0106e5cf4a7815fd280a578a261aac7c06943b8c6106b0eee9f09ffc4"
)
USAGE_LINE_23_SHA256 = (
    "abaca05e25997f967fc447a3b47ba2d0bc2515bab3d323799c9d0b37cc1a4b31"
)
UNATTENDED_FLAG_LINES = {SRC: 4, PLUGIN: 1}


def _flat(text: str) -> str:
    return " ".join(text.split())


def _sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _text(rel: str) -> str:
    return (_REPO / rel).read_text(encoding="utf-8")


def _bullet_of(text: str, number: int) -> str:
    lines = text.splitlines()
    start = lines.index("## Review Loop") + 1
    return _flat(
        next(line for line in lines[start:] if line.startswith(f"{number}. **"))
    )


def _bullet(rel: str, number: int) -> str:
    return _bullet_of(_text(rel), number)


def _section(text: str, heading: str) -> str:
    """Heading line through the line before the next ``## `` heading, joined by newlines."""
    lines = text.splitlines()
    start = lines.index(heading)
    end = next(
        (i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")),
        len(lines),
    )
    return "\n".join(lines[start:end])


def _unattended_section_sha256(text: str) -> str:
    return _sha256(_section(text, "## Unattended mode"))


@spec_panel
def test_held_count_disclosure(rel):
    bullet = _bullet(rel, 5)
    line = "`scoped PASS: changed lines + prior blockers`"
    extension = "; <N> critical or major finding(s) deferred, demoted or withdrawn"
    assert line in bullet
    assert extension in bullet
    assert bullet.index(line) < bullet.index(extension)
    assert "zero is written as 0" in bullet


@spec_panel
def test_fix_map_names_the_changed_hunk(rel):
    bullet = _bullet(rel, 6)
    for phrase in (
        "fix map",
        "the changed hunk it edited",
        "declined <id>",
        "which changed hunk answers which finding",
    ):
        assert phrase in bullet, phrase


@spec_panel
def test_changed_surface_review(rel):
    bullet = _bullet(rel, 5)
    for phrase in (
        "the hunks changed against the baseline",
        "plus the prior blocking findings",
        "read-only context that cannot widen that surface",
        "an unchanged line is reviewed only when a changed hunk breaks it",
        "quotes the changed line that depends on it",
        "a finding outside the surface is never blocking",
        "an empty diff leaves every prior blocking finding open",
    ):
        assert phrase in bullet, phrase


@spec_panel
def test_survival_of_the_untouched_bullets(rel):
    for number, pin in BULLET_SHA256.items():
        assert _sha256(_bullet(rel, number)) == pin, f"bullet {number} changed"


@spec_panel
def test_survival_of_the_hard_gate_section(rel):
    section = _section(_text(rel), "## Review-loop prompts (hard gate)")
    assert _sha256(section) == HARD_GATE_SHA256[rel]


@spec_panel
def test_unattended_flag_lines_survive(rel):
    lines = _text(rel).splitlines()
    assert sum("--unattended" in line for line in lines) == UNATTENDED_FLAG_LINES[rel]


def test_unattended_section_survives_in_the_source_copy():
    text = _text(SRC)
    assert _unattended_section_sha256(text) == UNATTENDED_SECTION_SHA256
    assert _sha256(text.splitlines()[22]) == USAGE_LINE_23_SHA256
    assert "[--unattended]" in text.splitlines()[22]


def test_unattended_section_presence_is_unchanged():
    # The plugin copy lacking the section is an existing difference; never forced.
    assert "## Unattended mode" in _text(SRC).splitlines()
    assert "## Unattended mode" not in _text(PLUGIN).splitlines()


@spec_panel
def test_seven_single_line_bullets_in_order(rel):
    lines = _text(rel).splitlines()
    start = lines.index("## Review Loop") + 1
    end = next(i for i in range(start, len(lines)) if lines[i].startswith("## "))
    body = [line for line in lines[start:end] if line.strip()]
    assert len(body) == 7
    for number, line in enumerate(body, start=1):
        assert line.startswith(f"{number}. **")
