"""Document contract and gates for /sc:handoff (design section 5.4 C8, MR section 5).

``SECTIONS`` lists the parts of the handoff document once: heading, line budget and
kind. ``check`` judges a document and returns a list of ``Failure`` (empty list means
it passes). ``trim`` drops the oldest items of four sections to meet the total caps.
Sections are named, never numbered.

Kinds: ``header`` (built by code, no heading line), ``built`` (built by code) and
``model`` (written by a model, so it carries the status mark and citation rules).
A line budget counts non-blank lines, the heading line included.
"""

from __future__ import annotations

import re
from collections.abc import Iterable, Mapping
from typing import Any, NamedTuple

from superclaude.cli.review.handoff.safety import REDACTION_MARKER


class Section(NamedTuple):
    heading: str  # "" for the header block, which has no heading line (PQ-4)
    lines: int
    kind: str


class Failure(NamedTuple):
    code: str
    detail: str


SECTIONS: tuple[Section, ...] = (
    Section("", 14, "header"),
    Section("## Resume checks", 6, "built"),
    Section("## Goal and current status", 8, "model"),
    Section("## Next steps", 8, "model"),
    Section("## Pending question or permission prompt", 5, "model"),
    Section("## Standing instructions from the person", 8, "model"),
    Section("## Decisions made and why", 12, "model"),
    Section("## Ruled out: do not repeat", 8, "model"),
    Section("## Files and branches", 12, "model"),
    Section("## Commands and tests", 12, "model"),
    Section("## Open problems", 8, "model"),
    Section("## Gaps", 10, "built"),
)
MODEL_SECTIONS = tuple(s for s in SECTIONS if s.kind == "model")
HEADINGS = tuple(s.heading for s in SECTIONS if s.heading)
STANDING_HEADING = "## Standing instructions from the person"

# mode -> (most non-blank lines, most characters); draft leaves room for the code-built parts
CAPS = {"draft": (90, 9000), "final": (120, 12000)}
TRIM_ORDER = (
    "## Commands and tests",
    "## Files and branches",
    "## Ruled out: do not repeat",
    "## Decisions made and why",
)

BULLET = re.compile(r"^\s*(?:[-*]|\d+[.)])\s+")
STATUS = re.compile(r"\((?:observed|reported|unknown)\)")
CITATION = re.compile(r"\[L(\d+)(?:-(\d+))?\]")
NEEDLE_CHARS = 80  # how much of a critical fact must appear in the document
QUOTE_CHARS = 200  # the document quotes at most this much; a marker inside it must stay


def _words(text: str) -> str:
    return " ".join(text.split())


def _count(lines: Iterable[str]) -> int:
    return sum(1 for line in lines if line.strip())


def _chars(lines: list[str]) -> int:
    return len("\n".join(lines))


def _split(text: str) -> tuple[list[str], list[tuple[str, list[str]]]]:
    """Lines before the first heading, and (heading, its lines with the heading)."""
    pre: list[str] = []
    sections: list[tuple[str, list[str]]] = []
    for line in text.splitlines():
        if line.startswith("## "):
            sections.append((line.rstrip(), [line]))
        elif sections:
            sections[-1][1].append(line)
        else:
            pre.append(line)
    return pre, sections


def _needle(fact: Mapping[str, Any]) -> str:
    """The start of a critical fact, long enough to include a marker in its quote."""
    words = _words(str(fact.get("text", "")))
    end = NEEDLE_CHARS
    for m in re.finditer(re.escape(REDACTION_MARKER), words[:QUOTE_CHARS]):
        end = max(end, m.end())
    return words[:end]


def _check_bullet(line: str, frozen_lines: int, out: list[Failure]) -> None:
    shown = line.strip()[:60]
    if not STATUS.search(line):
        out.append(Failure("missing_status_mark", shown))
    cites = list(CITATION.finditer(line))
    if not cites:
        out.append(Failure("uncited_bullet", shown))
    for m in cites:
        a = int(m.group(1))
        b = int(m.group(2) or a)
        if not 1 <= a <= b <= frozen_lines:
            out.append(Failure("citation_out_of_range", f"{m.group(0)} in {shown}"))


def _quotes_only(line: str, quotes: list[str]) -> bool:
    """True when ``line`` of the standing-instructions section adds no words of its
    own to the instructions code extracted from the person."""
    rest = _words(BULLET.sub("", CITATION.sub("", STATUS.sub("", line))))
    while True:  # the longest match first: one instruction can sit inside another
        length, at = 0, 0
        for quote in quotes:
            needle = quote[:NEEDLE_CHARS]
            i = rest.find(needle) if needle else -1
            if i < 0:
                continue
            n = len(needle)
            while n < len(quote) and rest[i : i + n + 1] == quote[: n + 1]:
                n += 1
            if n > length:
                length, at = n, i
        if not length:
            break
        rest = rest[:at] + rest[at + length :]
    rest = re.sub(r"standing instruction:|[\W_]", "", rest.lower())
    return rest in ("", "none", "nonefoundbycode")


def check(
    text: str,
    facts: Mapping[str, Any] | None,
    frozen_lines: int,
    critical: Iterable[Mapping[str, Any]],
    mode: str,
) -> list[Failure]:
    """Judge a document; an empty list means it passes.

    ``facts`` is accepted for the call shape of the design and is not read: the
    ``critical`` list carries everything the check needs.
    """
    if mode not in CAPS:
        raise ValueError(f"mode must be 'draft' or 'final', not {mode!r}")
    fails: list[Failure] = []
    pre, sections = _split(text)
    wanted = SECTIONS if mode == "final" else MODEL_SECTIONS
    expected = [s.heading for s in wanted if s.heading]
    budgets = {s.heading: s.lines for s in wanted}

    if mode == "final":
        if not _count(pre):
            fails.append(Failure("missing_heading", "header block"))
        elif _count(pre) > budgets[""]:
            fails.append(Failure("section_over_budget", "header block"))
    elif _count(pre):
        fails.append(Failure("unexpected_text", "text before the first heading"))

    headings = [h for h, _ in sections]
    missing = [h for h in expected if h not in headings]
    seen: set[str] = set()
    unexpected = []
    for h in headings:
        if h not in expected or h in seen:
            unexpected.append(h)
        seen.add(h)
    fails += [Failure("missing_heading", h) for h in missing]
    fails += [Failure("unexpected_heading", h) for h in unexpected]
    if not missing and not unexpected and headings != expected:
        fails.append(Failure("wrong_order", " | ".join(headings)))

    model = {s.heading for s in MODEL_SECTIONS}
    critical = list(critical)
    quotes = [
        _words(CITATION.sub("", STATUS.sub("", str(f.get("text", "")))))
        for f in critical
        if f.get("kind") == "standing_instruction"
    ]
    # an instruction typed as a list item may be quoted with or without its marker
    quotes += [BULLET.sub("", q) for q in quotes]
    for heading, lines in sections:
        if heading == STANDING_HEADING:
            fails += [
                Failure("instruction_not_from_person", line.strip()[:60])
                for line in lines[1:]
                if line.strip() and not _quotes_only(line, quotes)
            ]
        if heading in expected and _count(lines) > budgets[heading]:
            fails.append(Failure("section_over_budget", heading))
        if heading in model:
            for line in lines[1:]:
                if BULLET.match(line):
                    _check_bullet(line, frozen_lines, fails)

    max_lines, max_chars = CAPS[mode]
    all_lines = text.splitlines()
    if _count(all_lines) > max_lines:
        fails.append(Failure("over_lines", f"{_count(all_lines)} > {max_lines}"))
    if _chars(all_lines) > max_chars:
        fails.append(Failure("over_chars", f"{_chars(all_lines)} > {max_chars}"))

    body = _words(text)
    for fact in critical:
        needle = _needle(fact)
        if needle and needle not in body:
            fails.append(
                Failure("critical_missing", f"{fact.get('kind')} L{fact.get('ln')}")
            )
    return fails


def _oldest_item(lines: list[str], heading: str, protected: list[str]) -> int | None:
    """Index of the first bullet of a section that holds no critical fact."""
    if heading not in lines:
        return None
    for i in range(lines.index(heading) + 1, len(lines)):
        if lines[i].startswith("## "):
            break
        if BULLET.match(lines[i]) and not any(p in _words(lines[i]) for p in protected):
            return i
    return None


def trim(
    text: str,
    *,
    critical: Iterable[Mapping[str, Any]] = (),
    mode: str = "final",
) -> str:
    """Drop the oldest bullets of the four trimmable sections until the caps hold.

    A bullet that holds a critical fact is kept; if the caps still fail, ``check``
    reports it. Without ``critical`` nothing is protected, and ``check`` reports
    any critical fact that trim removed. No other section is ever touched.
    """
    max_lines, max_chars = CAPS[mode]
    protected = [n for n in (_needle(f) for f in critical) if n]
    lines = text.splitlines()
    for heading in TRIM_ORDER:
        while _count(lines) > max_lines or _chars(lines) > max_chars:
            i = _oldest_item(lines, heading, protected)
            if i is None:
                break
            del lines[i]
    return "\n".join(lines) + ("\n" if text.endswith("\n") else "")
