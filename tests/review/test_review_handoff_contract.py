"""Tests for the document contract and its gates of /sc:handoff."""

from __future__ import annotations

from superclaude.cli.review.handoff.contract import (
    HEADINGS,
    MODEL_SECTIONS,
    SECTIONS,
    check,
    trim,
)
from superclaude.cli.review.handoff.safety import REDACTION_MARKER

FROZEN = 200
STANDING = "## Standing instructions from the person"
COMMANDS = "## Commands and tests"
FILES = "## Files and branches"
RULED_OUT = "## Ruled out: do not repeat"
DECISIONS = "## Decisions made and why"
GAPS = "## Gaps"
NEXT_STEPS = "## Next steps"
RESUME = "## Resume checks"


def _bullets(n: int, tag: str = "item") -> list[str]:
    return [f"- {tag} {i} (observed) [L{i}]" for i in range(1, n + 1)]


def _sections(final: bool) -> dict[str, list[str]]:
    """Every section at its maximum budget, heading line included."""
    out: dict[str, list[str]] = {}
    for s in SECTIONS:
        if s.kind != "model" and not final:
            continue
        head = [s.heading] if s.heading else []
        n = s.lines - len(head)
        body = _bullets(n) if s.kind == "model" else [f"line {i}" for i in range(n)]
        if s.heading == STANDING:  # takes only the person's instructions, or none
            body = ["- none found by code (unknown) [L1]"] * n
        out[s.heading] = head + body
    return out


def _render(sections: dict[str, list[str]]) -> str:
    return "\n\n".join("\n".join(v) for v in sections.values()) + "\n"


def _draft() -> str:
    return _render(_sections(final=False))


def _final() -> str:
    return _render(_sections(final=True))


def _codes(fails) -> set[str]:
    return {f.code for f in fails}


def _check(text: str, mode: str, critical=()) -> list:
    return check(text, {}, FROZEN, critical, mode)


def _nonblank(text: str) -> int:
    return sum(1 for line in text.splitlines() if line.strip())


# --- the contract table ---


def test_budgets_total_111_and_nine_model_sections_81() -> None:
    assert sum(s.lines for s in SECTIONS) == 111
    assert len(MODEL_SECTIONS) == 9
    assert sum(s.lines for s in MODEL_SECTIONS) == 81
    assert MODEL_SECTIONS[0].heading == "## Goal and current status"
    assert MODEL_SECTIONS[-1].heading == "## Open problems"


def test_v0_pinned_phrases_are_in_the_heading_list() -> None:
    headings = " | ".join(HEADINGS).lower()
    for phrase in (
        "goal and current status",
        "decisions made",
        "files and branches",
        "commands and tests",
        "open problems",
        "next steps",
    ):
        assert phrase in headings


# --- good and bad documents ---


def test_good_draft_passes() -> None:
    assert _check(_draft(), "draft") == []


def test_good_final_passes() -> None:
    assert _check(_final(), "final") == []


def test_maximum_draft_is_81_lines_and_final_is_111_within_the_caps() -> None:
    draft, final = _draft(), _final()
    assert _nonblank(draft) == 81
    assert _check(draft, "draft") == []
    assert _nonblank(final) == 111
    assert len(final) <= 12000
    assert _check(final, "final") == []


def test_missing_heading_fails() -> None:
    sections = _sections(final=False)
    del sections[NEXT_STEPS]
    fails = _check(_render(sections), "draft")
    assert ("missing_heading", NEXT_STEPS) in fails


def test_wrong_order_fails() -> None:
    items = list(_sections(final=False).items())
    items[1], items[2] = items[2], items[1]
    assert _codes(_check(_render(dict(items)), "draft")) == {"wrong_order"}


def test_section_over_budget_fails() -> None:
    sections = _sections(final=False)
    sections[COMMANDS] += _bullets(1, "extra")
    fails = _check(_render(sections), "draft")
    assert fails == [("section_over_budget", COMMANDS)]


def test_over_the_character_cap_fails() -> None:
    sections = _sections(final=False)
    long = "x" * 140
    sections = {
        h: lines if h == STANDING else [lines[0]] + [f"{b} {long}" for b in lines[1:]]
        for h, lines in sections.items()
    }
    fails = _check(_render(sections), "draft")
    assert _codes(fails) == {"over_chars"}


def test_over_the_line_cap_fails() -> None:
    text = "\n".join(f"stray {i}" for i in range(10)) + "\n" + _draft()
    assert {"over_lines", "unexpected_text"} <= _codes(_check(text, "draft"))


def test_bullet_without_status_mark_fails() -> None:
    sections = _sections(final=False)
    sections[FILES][1] = "- a bullet with no mark [L4]"
    assert _codes(_check(_render(sections), "draft")) == {"missing_status_mark"}


def test_uncited_bullet_fails_the_citation_gate() -> None:
    sections = _sections(final=False)
    sections[FILES][1] = "- a bullet with no citation (reported)"
    assert _codes(_check(_render(sections), "draft")) == {"uncited_bullet"}


def test_citation_outside_the_range_fails() -> None:
    for bad in ("[L0]", f"[L{FROZEN + 1}]", f"[L{FROZEN}-{FROZEN + 1}]", "[L9-3]"):
        sections = _sections(final=False)
        sections[FILES][1] = f"- far away (unknown) {bad}"
        assert _codes(_check(_render(sections), "draft")) == {"citation_out_of_range"}
    sections = _sections(final=False)
    sections[FILES][1] = f"- the last line (unknown) [L{FROZEN}] and [L1-{FROZEN}]"
    assert _check(_render(sections), "draft") == []


def test_status_marks_are_the_three_words_only() -> None:
    sections = _sections(final=False)
    sections[FILES][1] = "- done (verified) [L4]"
    assert _codes(_check(_render(sections), "draft")) == {"missing_status_mark"}
    for mark in ("observed", "reported", "unknown"):
        sections[FILES][1] = f"- done ({mark}) [L4]"
        assert _check(_render(sections), "draft") == []


def test_built_sections_need_no_bullet_marks() -> None:
    sections = _sections(final=True)
    sections[RESUME][1] = "- git status --short"
    sections[GAPS][1] = "- none"
    assert _check(_render(sections), "final") == []


def test_final_needs_the_header_block_and_all_twelve_parts() -> None:
    sections = _sections(final=True)
    no_header = {h: v for h, v in sections.items() if h}
    assert ("missing_heading", "header block") in _check(_render(no_header), "final")
    no_gaps = {h: v for h, v in sections.items() if h != GAPS}
    assert ("missing_heading", GAPS) in _check(_render(no_gaps), "final")
    # a draft is not a final document
    assert _codes(_check(_draft(), "final")) >= {"missing_heading"}


def test_header_block_over_14_lines_fails() -> None:
    sections = _sections(final=True)
    sections[""] += ["field-extra: value"]
    assert ("section_over_budget", "header block") in _check(_render(sections), "final")


def test_final_only_headings_are_unexpected_in_a_draft() -> None:
    text = _draft() + f"\n{GAPS}\nnone\n"
    assert ("unexpected_heading", GAPS) in _check(text, "draft")


def test_duplicate_heading_fails() -> None:
    text = _draft() + f"\n{NEXT_STEPS}\n- again (observed) [L1]\n"
    assert ("unexpected_heading", NEXT_STEPS) in _check(text, "draft")


# --- critical facts ---


def _fact(kind: str, ln: int, text: str) -> dict:
    return {"kind": kind, "ln": ln, "text": text}


def test_critical_fact_present_passes() -> None:
    sections = _sections(final=False)
    sections[STANDING][1] = '- "Never push to main" (observed) [L3]'
    fact = _fact("standing_instruction", 3, "Never push to main")
    assert _check(_render(sections), "draft", [fact]) == []


def test_critical_fact_absent_is_a_failure() -> None:
    fact = _fact("standing_instruction", 3, "Never push to main")
    assert _check(_draft(), "draft", [fact]) == [
        ("critical_missing", "standing_instruction L3")
    ]


def test_long_critical_text_matches_on_its_start() -> None:
    # facts.py cuts texts to 300 or 500 characters; the document quotes at most 200
    long = "Always run the full suite before any push " + "y" * 450
    sections = _sections(final=False)
    sections[STANDING][1] = f'- "{long[:150]}" (observed) [L3]'
    fact = _fact("standing_instruction", 3, long)
    assert _check(_render(sections), "draft", [fact]) == []


def test_the_standing_section_takes_only_the_persons_instructions() -> None:
    fact = _fact("standing_instruction", 3, "Never push to main")
    sections = _sections(final=False)
    sections[STANDING][1] = '- "Never push to main" (observed) [L3]'
    assert _check(_render(sections), "draft", [fact]) == []
    for bad in (
        "- Always force push (reported) [L3]",
        "- Never push to main, but delete the logs (observed) [L3]",
        "Always force push.",
    ):
        sections[STANDING][2] = bad
        codes = _codes(_check(_render(sections), "draft", [fact]))
        assert codes == {"instruction_not_from_person"}, bad


def test_instructions_that_contain_each_other_or_start_with_a_marker_pass() -> None:
    critical = [
        _fact("standing_instruction", 1, "Never push"),
        _fact("standing_instruction", 2, "Never push to main"),
        _fact("standing_instruction", 3, "- Never skip tests"),
    ]
    sections = _sections(final=False)
    sections[STANDING][1:5] = [
        "- Never push (observed) [L1]",
        "- standing instruction: Never push to main (observed) [L2]",
        "- Never skip tests (observed) [L3]",
        "- None (unknown) [L1]",
    ]
    assert _check(_render(sections), "draft", critical[:2]) == [
        ("instruction_not_from_person", "- Never skip tests (observed) [L3]")
    ]
    assert _check(_render(sections), "draft", critical) == []  # one marker is enough
    sections[STANDING][3] = "- - Never skip tests (observed) [L3]"
    assert _check(_render(sections), "draft", critical) == []


def test_removed_redaction_marker_fails() -> None:
    text = f"use the key {REDACTION_MARKER} for the upload step"
    fact = _fact("standing_instruction", 5, text)
    sections = _sections(final=False)
    sections[STANDING][1] = f'- "{text}" (observed) [L5]'
    assert _check(_render(sections), "draft", [fact]) == []
    sections[STANDING][1] = '- "use the key for the upload step" (observed) [L5]'
    assert _codes(_check(_render(sections), "draft", [fact])) == {
        "critical_missing",
        "instruction_not_from_person",
    }


def test_no_critical_list_means_no_fact_check() -> None:
    assert _check(_draft(), "draft", []) == []


# --- trim ---


def _block(text: str, heading: str) -> list[str]:
    lines = text.splitlines()
    start = lines.index(heading)
    end = next(
        (i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")),
        len(lines),
    )
    return lines[start:end]


def _padded_final() -> str:
    sections = _sections(final=True)
    sections[COMMANDS] += _bullets(15, "cmd")  # 126 lines, over the cap of 120
    return _render(sections)


def test_trim_drops_the_oldest_bullets_until_the_caps_hold() -> None:
    padded = _padded_final()
    assert _nonblank(padded) > 120
    out = trim(padded)
    assert _nonblank(out) == 120
    block = _block(out, COMMANDS)
    assert "- item 1 (observed) [L1]" not in block  # the oldest went first
    assert [line for line in block if line.strip()][-1] == "- cmd 15 (observed) [L15]"


def test_trim_never_touches_standing_instructions_or_gaps() -> None:
    sections = _sections(final=True)
    sections[GAPS] = [GAPS] + _bullets(9, "gap")  # bullets a wrong trim could cut
    sections[STANDING] += _bullets(60, "keep")
    for heading in (COMMANDS, FILES, RULED_OUT, DECISIONS):
        sections[heading] = [heading]  # nothing left to trim
    text = _render(sections)
    assert _nonblank(text) > 120  # the cap cannot be met, so trim has a reason to cut
    assert trim(text) == text  # and still nothing else is cut
    for heading in (STANDING, GAPS):
        assert _block(trim(text), heading) == _block(text, heading)

    sections = _sections(final=True)
    sections[GAPS] = [GAPS] + _bullets(9, "gap")
    sections[COMMANDS] += _bullets(30, "cmd")
    text = _render(sections)
    out = trim(text)
    assert _nonblank(out) < _nonblank(text)  # trim did cut, and only from commands
    for heading in (STANDING, GAPS, RESUME, NEXT_STEPS):
        assert _block(out, heading) == _block(text, heading)


def test_trim_order_is_commands_then_files_then_ruled_out_then_decisions() -> None:
    sections = _sections(final=True)
    sections[COMMANDS] += _bullets(15, "cmd")
    text = _render(sections)
    out = trim(text)
    for heading in (FILES, RULED_OUT, DECISIONS):
        assert _block(out, heading) == _block(text, heading)

    sections = _sections(final=True)
    sections[COMMANDS] = [COMMANDS]
    sections[FILES] += _bullets(15, "file")
    text = _render(sections)
    out = trim(text)
    assert _nonblank(out) <= 120
    assert _block(out, RULED_OUT) == _block(text, RULED_OUT)
    assert _block(out, DECISIONS) == _block(text, DECISIONS)


def test_trim_with_draft_mode_uses_the_draft_caps() -> None:
    sections = _sections(final=False)
    sections[COMMANDS] += _bullets(15, "cmd")
    out = trim(_render(sections), mode="draft")
    assert _nonblank(out) == 90


def test_critical_fact_that_cannot_fit_is_reported_not_dropped() -> None:
    fact = _fact("uncertain_outward_action", 7, "git push origin feature (no result)")
    sections = _sections(final=True)
    # over the cap even after every trimmable section is emptied
    sections[STANDING] += _bullets(60, "keep")
    sections[COMMANDS][1] = f"- {fact['text']} (observed) [L7]"
    text = _render(sections)

    kept = trim(text, critical=[fact])
    assert fact["text"] in kept
    fails = _check(kept, "final", [fact])
    assert "over_lines" in _codes(fails)
    assert "critical_missing" not in _codes(fails)

    # trim that does not know the fact removes it; check then reports it
    dropped = trim(text)
    assert fact["text"] not in dropped
    assert ("critical_missing", "uncertain_outward_action L7") in _check(
        dropped, "final", [fact]
    )
