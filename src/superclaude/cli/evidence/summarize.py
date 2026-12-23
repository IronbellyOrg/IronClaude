"""Make the committed summary of a captured output, one function per kind.

``summarize(kind, raw, ...)`` reads the sanitized raw copy line by line and returns a
``Summary``; publish the raw copy with its ``result`` and ``complete``, then
``render(record)`` gives the bytes of the summary file. A new kind is one function
that returns a ``Pick`` and one row in ``KINDS``.

A summarizer is given ``(line number, chunk, starts a line)`` for every chunk of the
raw copy, through one shared reader that records failing lines and unread bytes itself:
a kind can add a failure or withhold success, never skip or clear those two checks.
Every kind but ``prompt`` matches on text with the terminal codes removed, and only
marks line numbers by rank, in sets with no cap and no text. One function then re-reads
the raw copy, copies the marked lines as they are there and is the only place one is
left out: an output over the limit keeps the outcome line, then one line per failure,
then the end and the start of the output, then the rest (tracebacks, context). A kind
that names no failing line gets the ones the shared reader found.

Limits of that order:
- More short failure lines than there is room still go in before the first and last
  lines, as the rule for a reached cap asks.
- A failure line over 1,000 bytes goes in after the short first and last lines but
  before long ones, and is counted if it does not fit.
- An output over the cap is read several more times: that costs time, not memory.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import shlex
from collections import deque
from collections.abc import Callable, Iterator, Sequence
from dataclasses import dataclass, field
from pathlib import Path

from superclaude.cli.evidence.secrets import redact
from superclaude.cli.evidence.spool import Record

# Equal to the guard's limits in vcs_evidence.py (a test keeps them so).
LINE_LIMIT = 1000
BYTE_LIMIT = 200000

OUTCOME, FAILING, END, START, REST, WHOLE = range(6)  # WHOLE: only if all fits

_CHUNK = BYTE_LIMIT + 2  # a longer line comes in several chunks and is never kept
_HEADER_BYTES = 512  # the header without its ``argv:`` line
_BLOCK_BYTES = 128  # one ``@@ raw`` line
_NOTE_BYTES = 160  # the two lines that say what was left out
_CLIP = 1000  # the longest line of an error summary
_LONG = 1000  # a longer line waits until the short failures and both ends are in


def _clean(line: bytes) -> bytes:
    """The line as a summary holds it: no line end, any other CR spelled ``\\r``."""
    if line.endswith(b"\r\n"):
        line = line[:-2]
    elif line.endswith(b"\n"):
        line = line[:-1]
    return line.replace(b"\r", b"\\r")


def _chunks(path: Path | str) -> Iterator[tuple[int, bytes, bool]]:
    number, starts = 0, True
    with open(path, "rb") as handle:
        while chunk := handle.readline(_CHUNK):
            number += starts
            yield number, chunk, starts
            starts = chunk.endswith(b"\n")


# Colour codes, and the hyperlink and character-set codes coloured tools write too.
_ANSI = re.compile(
    rb"\x1b(?:\[[0-?]*[ -/]*[@-~]|\][^\x07\x1b]*(?:\x07|\x1b\\)|\([0-9A-Za-z])"
)


def _plain(line: bytes) -> bytes:
    """The line without its terminal codes, for matching; never what is copied."""
    return _ANSI.sub(b"", line) if b"\x1b" in line else line


def _lines(chunks) -> Iterator[tuple[int, bytes, list]]:
    """``(number, the plain text of the line, the parts a CR splits it into)``."""
    for number, chunk, starts in chunks:
        if starts:
            line = _plain(chunk)
            yield number, _clean(line), line.removesuffix(b"\n").split(b"\r")


# A line that reports a failure or counts one, whatever the kind of output.
_FAILING = re.compile(
    rb"\s*(?:\xe2\x9d\x8c|(?:FAIL(?:ED|URE)?|BATCH_FAIL|ERROR|INTERNALERROR)\b|"
    rb"[\w.]*(?:Error|Exception):|(?i:(?:fatal |internal )?error|fatal|panic):|"
    rb"(?i:failed to )|Traceback \(most recent call last\)|"
    rb"make(?:\[\d+\])?: \*\*\*|Segmentation fault|npm ERR!)|"
    rb".*(?:\b[1-9]\d* (?:failed|failures?|errors?)\b|"
    rb"(?i:\b(?:failed|failures?|errors?)\s*[:=]\s*[1-9])|"
    rb"(?i::\s(?:fatal )?error: )|\bcommand not found\b|"
    rb"\b(?:FAIL|FAILED|FAILURE|ERROR)\b|"
    rb"(?i:\b(?:build|compilation|tests?|checks?|command|job) failed\b))"
)


class _Numbers:
    """A set of line numbers, one bit each, in pages made on first use."""

    def __init__(self):
        self.pages: dict[int, bytearray] = {}
        self.size = self.last = 0

    def add(self, number: int) -> None:
        page = self.pages.get(number >> 15)
        if page is None:
            page = self.pages[number >> 15] = bytearray(4096)
        at, bit = (number >> 3) & 4095, 1 << (number & 7)
        if not page[at] & bit:
            page[at] |= bit
            self.size += 1
            self.last = max(self.last, number)

    def __contains__(self, number: int) -> bool:
        page = self.pages.get(number >> 15)
        return page is not None and bool(page[(number >> 3) & 4095] & 1 << (number & 7))

    def numbers(self, step: int = 1) -> Iterator[int]:
        """The members in order; ``step=-1`` gives them backwards."""
        for key in sorted(self.pages)[::step]:
            for at in range(4096)[::step]:
                if byte := self.pages[key][at]:
                    for bit in range(8)[::step]:
                        if byte >> bit & 1:
                            yield (key << 15) + (at << 3) + bit


@dataclass
class _Seen:
    """What the shared reader records; no kind can clear it."""

    failures: _Numbers = field(default_factory=_Numbers)  # lines that report one
    unread: bool = True  # until the last byte was read
    lines: int = 0


def _read(path: Path | str, quoted: re.Pattern[bytes] | None, seen: _Seen):
    """``_chunks(path)``, checking every line for a failure on the way to the kind."""
    skipped = False
    for number, chunk, starts in _chunks(path):
        seen.lines = number
        if not starts:
            # A diff line over ``_CHUNK`` bytes makes its exit-zero run ``error``.
            skipped = True  # the rest of an over-long line is not examined
        else:
            # A transcript or review that recovered from a failure still cannot pass.
            line = _plain(chunk).removesuffix(b"\n")
            if quoted:
                line = quoted.sub(b"", line)
            if any(map(_FAILING.match, line.split(b"\r"))):
                seen.failures.add(number)
        yield number, chunk, starts
    seen.unread = skipped


class Keep:
    """The line numbers a kind picked, by rank; nothing is dropped here."""

    def __init__(self):
        self.ranks = [_Numbers() for _ in range(6)]
        self.tails = _Numbers()  # location lines: kept only with the line above

    def add(self, rank: int, number: int) -> None:
        self.ranks[rank].add(number)


@dataclass(frozen=True)
class _Elided:
    """A slot of a saved prompt; its line names the spool copy, known at render."""

    label: bytes
    name: str
    sha256: str
    lines: int

    def line(self, raw: str) -> bytes:
        marker = (
            f"<<slot elided: name={self.name} sha256={self.sha256} "
            f"lines={self.lines} raw={raw}>>"
        )
        return self.label + b" " + marker.encode()


@dataclass
class Pick:
    """What a summarizer found: the lines to keep and what the output says."""

    keep: Keep = field(default_factory=Keep)
    recognized: bool = True  # False: the output does not say how the run ended
    failing: bool = False
    passed: bool = False  # True: the kind saw its success signal (or has none)
    # A saved prompt only: lines above the header, and a body with no ``@@ raw``.
    lead: list[bytes] = field(default_factory=list)
    text: list[bytes | _Elided] | None = None
    copied: int = 0


# --- pytest ---------------------------------------------------------------------

_PY_TITLE = re.compile(
    rb"=+ (FAILURES|ERRORS|short test summary info|test session starts|"
    rb"warnings summary|PASSES|XPASSES|slowest .*durations|.*coverage.*)"
    rb"(?: \(.*\))? =+"
)
_PY_SECTIONS = {
    b"FAILURES": ("trace", REST),
    b"ERRORS": ("trace", REST),
    b"short test summary info": ("short", END),
    b"test session starts": ("head", END),
}
_PY_RESULT = re.compile(
    rb"(?:=+ )?(?:\d+ [a-z ]+(?:, \d+ [a-z ]+)*|no tests ran) in [0-9.]+s"
    rb"(?: \([^)]*\))?(?: =+)?"
)
_PY_COUNTED = re.compile(rb"\b\d+ (?:passed|failed|errors?|skipped|xfailed|xpassed)\b")
_PY_FAILED = re.compile(rb"\b[1-9]\d* (?:failed|errors?)\b")
_PY_COLLECTED = re.compile(rb"collected \d+ items?|workers? \[\d+ items?\]")
_PY_NAME = re.compile(rb"_{3,} .+ _{3,}")
_PY_PASSED = re.compile(rb"\b[1-9]\d* passed\b")
_PY_FAILING = re.compile(rb".*(?:::\S+ (?:FAILED|ERROR)\b|\] (?:FAILED|ERROR) )|!{3,} ")
# A passing test's parameter id may read like a count, as in ``[3 failed]``.
_PY_PASSED_ID = re.compile(rb"::\w+\[[^\]\r]*\](?= PASSED\b)")


def _pytest(chunks) -> Pick:
    pick, names = Pick(), _Numbers()
    keep, tail = pick.keep, deque(maxlen=40)
    section, outcome, ids = "", None, False
    session, unfinished = False, False  # a session header; one with no result yet
    for number, text, parts in _lines(chunks):
        tail.append(number)
        if not pick.failing:
            pick.failing = any(map(_PY_FAILING.match, parts))
        if text.startswith(b"=") and (title := _PY_TITLE.fullmatch(text)):
            section, rank = _PY_SECTIONS.get(title[1], ("", None))
            if section == "head":
                session = unfinished = True
            pick.failing |= section == "trace"
            if section:
                keep.add(rank, number)
        elif (
            _PY_RESULT.fullmatch(text)
            and _PY_COUNTED.search(text)
            and (not session or text.startswith(b"="))  # else a test printed it
        ):
            if outcome:  # an earlier run in the same output
                keep.add(END, outcome[0])
            outcome, section, unfinished = (number, text), "", False
            pick.failing |= bool(_PY_FAILED.search(text))
        elif section == "head":
            keep.add(END, number)
            if _PY_COLLECTED.search(text):
                section = ""
        elif section == "short":
            failed = text.startswith((b"FAILED ", b"ERROR "))
            ids |= failed
            pick.failing |= failed
            keep.add(FAILING if failed else REST, number)
        elif section == "trace":
            keep.add(REST, number)
            if _PY_NAME.fullmatch(text):
                names.add(number)
    if not ids:  # no short summary: the traceback titles name the failures
        keep.ranks[FAILING] = names
    if outcome:
        keep.add(OUTCOME, outcome[0])
        pick.recognized = not unfinished
        pick.passed = bool(_PY_PASSED.search(outcome[1]))
    else:
        pick.recognized = False
        for number in tail:
            keep.add(END, number)
    return pick


# --- lint -----------------------------------------------------------------------

_LINT_DIAGNOSTIC = re.compile(
    rb"\S.*?:\d+(?::\d+)?: |\s*--> .+:\d+:\d+|[A-Z]{1,5}\d{2,4} |Would reformat: |"
    rb"(?:error|fatal): |"
    rb"\s*\S.*?:\d+:\d+ - error\b|\S.*?\(\d+,\d+\): error\b"  # pyright, tsc
)
_LINT_RESULT = re.compile(
    rb"All checks passed!|Found \d+ .*|Success: no issues found.*|"
    rb"\d+ files? .*(?:formatted|unchanged).*|\d+ errors?, \d+ warnings?.*|"
    rb"\[\*\] .*fixable.*|No fixes available.*"
)
_LINT_FAILED = re.compile(
    rb"Found [1-9](?!.* 0 remaining)|.*would be reformatted|[1-9]\d* errors?, "
)
_LINT_FILES = (
    rb"\d+ files? (?:already formatted|reformatted|(?:would be )?left unchanged)"
)
_LINT_PASSED = re.compile(
    rb"All checks passed!|Success: no issues found.*|Found 0 errors.*|"
    rb"0 errors?, \d+ warnings?.*|Found \d+ errors? \(\d+ fixed, 0 remaining\)\.|"
    + _LINT_FILES
    + rb"(?:, "
    + _LINT_FILES
    + rb")*\.?"
)


# The one success line that the failure checks would read as a count.
_LINT_FIXED = re.compile(rb"Found \d+ errors? \(\d+ fixed, 0 remaining\)\.")


# Above a location, these name no new failure.
_LINT_NO_HEADLINE = (b"|", b"--> ", b"help:", b"info:", b"note:")


def _lint(chunks) -> Pick:
    pick, tail = Pick(), deque(maxlen=40)
    last = stated = None  # the last result line; the last one that is not a hint
    above = b""
    for number, text, parts in _lines(chunks):
        tail.append(number)
        # Every line is wanted, so an output under the cap is kept whole and no
        # tool's format is lost; over the cap, recognized failures go in first.
        pick.keep.add(REST, number)
        if _LINT_RESULT.fullmatch(text):
            if last:
                pick.keep.add(END, last)
            last = number
            if not text.startswith((b"[*] ", b"No fixes available")):
                stated = last
        elif text.lstrip().startswith(b"--> "):
            # The line above a location names the rule, whatever form that takes.
            if above.strip() and not above.lstrip().startswith(_LINT_NO_HEADLINE):
                pick.keep.add(FAILING, number - 1)
                pick.keep.add(FAILING, number)
                pick.keep.tails.add(number)
            else:
                pick.keep.add(REST, number)
            pick.failing = True
        elif _LINT_DIAGNOSTIC.match(text):
            # A note belongs to a diagnostic already counted.
            pick.keep.add(REST if b": note: " in text else FAILING, number)
            pick.failing = True
        above = text
        pick.passed |= bool(_LINT_PASSED.fullmatch(text))
        if not pick.failing:
            pick.failing = any(
                _LINT_DIAGNOSTIC.match(part) or _LINT_FAILED.match(part)
                for part in parts
            )
    if last:
        for line in (stated, last):
            if line:
                pick.keep.add(OUTCOME, line)
    else:
        pick.recognized = False
        for number in tail:
            pick.keep.add(END, number)
    return pick


# --- command --------------------------------------------------------------------

_ERRORISH = re.compile(rb"(?i)error|fail|fatal|traceback|refused|\xe2\x9d\x8c")


def _command(chunks) -> Pick:
    """An arbitrary command: exit zero is its success."""
    pick, tail, before = Pick(passed=True), deque(maxlen=40), deque(maxlen=2)
    after, last = 0, None
    for number, text, parts in _lines(chunks):
        tail.append(number)
        if text.strip():
            last = number
        if number <= 20:
            pick.keep.add(START, number)
        if _ERRORISH.search(text) or any(map(_FAILING.match, parts)):
            pick.keep.add(FAILING, number)
            for line in before:
                pick.keep.add(REST, line)
            after = 2
        elif after:
            pick.keep.add(REST, number)
            after -= 1
        before.append(number)
    if last:
        pick.keep.add(OUTCOME, last)
    for number in tail:
        pick.keep.add(END, number)
    return pick


# --- diff -----------------------------------------------------------------------

_STAT_TOTAL = re.compile(rb" \d+ files? changed")


def _diff(chunks) -> Pick:
    pick = Pick(passed=True)
    number, stat, marked = 0, True, False
    for number, text, _ in _lines(chunks):
        pick.keep.add(WHOLE, number)
        if text.startswith((b"diff ", b"--- ")):
            stat = False
        if stat or text.startswith(b"diff "):
            pick.keep.add(END, number)
        elif text.startswith(b"@@ "):
            pick.keep.add(REST, number)
        marked = marked or bool(
            text.startswith((b"diff --git ", b"@@ ")) or _STAT_TOTAL.match(text)
        )
    pick.recognized = marked or not number
    return pick


# --- prompt ---------------------------------------------------------------------

# The labels of the closed reviewer template in sc-implement-protocol/refs/qa.md, in
# order, and the fixed line that follows the last slot (a test compares the two).
PROMPT_SLOTS = (
    ("task_brief", b"Task brief:"),
    ("global_constraints", b"Global constraints:"),
    ("start_sha", b"Start sha:"),
    ("diff", b"Diff against the start snapshot:"),
    ("delta_diff", b"Delta diff from the previous reviewed tree (empty on the first review):"),
    ("prior_findings", b"Earlier blocking findings of this start (empty on the first review):"),
    ("recheck_list", b"Saved-probe re-check hit locations (may be empty):"),
)  # fmt: skip
PROMPT_END = b"Do not trust the implementer's report."


class _Slot:
    """The body of one filled slot, hashed as it streams by."""

    def __init__(self, name: str, label: bytes, head: bytes):
        self.name, self.label, self.head = name, label, head
        self.digest = hashlib.sha256()
        self.lines, self.open = 0, False
        # Blank lines are part of the body only if more text follows, so they are
        # hashed aside; only as many are held as make ``emit`` refuse the prompt.
        self.blanks: list[bytes] = []
        self.pending, self.pending_lines, self.held = None, 0, 0

    def feed(self, chunk: bytes) -> None:
        if not chunk.strip() and not self.open:  # not the tail of a long line
            if len(self.blanks) < LINE_LIMIT + 3 and self.held <= BYTE_LIMIT:
                self.held += len(_clean(chunk)) if self.blanks else 0
                self.blanks.append(chunk)
            self.pending = self.pending or self.digest.copy()
            self.pending.update(chunk)
            self.pending_lines += chunk.endswith(b"\n")
            return
        if self.pending:
            self.digest, self.lines = self.pending, self.lines + self.pending_lines
            self.pending, self.pending_lines, self.held = None, 0, 0
            self.blanks.clear()
        self.digest.update(chunk)
        self.lines += chunk.endswith(b"\n")
        self.open = not chunk.endswith(b"\n")

    def close(self) -> list[bytes | _Elided]:
        lines = self.lines + self.open
        if not lines:
            return [self.head, *map(_clean, self.blanks[1:])]
        elided = _Elided(self.label, self.name, self.digest.hexdigest(), lines)
        return [elided, *map(_clean, self.blanks)]


def _prompt(chunks) -> Pick:
    waiting = [*PROMPT_SLOTS, (None, PROMPT_END)]
    lead, slot, body, size, broken = None, None, [], 0, False

    def emit(items):
        nonlocal size, broken
        for item in items:
            size += len(item) if isinstance(item, bytes) else 0
            if len(body) > LINE_LIMIT or size > BYTE_LIMIT:
                broken = True
                return
            body.append(item)

    for number, chunk, starts in chunks:
        if number == 1 and starts:
            lead = _clean(chunk)
        elif starts and waiting and chunk.startswith(waiting[0][1]):
            if slot:
                emit(slot.close())
            name, label = waiting.pop(0)
            slot = None
            if name:
                slot = _Slot(name, label, _clean(chunk))
                rest = chunk[len(label) :]
                slot.feed(rest[1:] if rest.startswith(b" ") else rest)
            else:
                emit([_clean(chunk)])
        elif slot:
            slot.feed(chunk)
        elif starts:
            broken |= chunk.startswith(b"@@ raw ")  # would read as a kept block
            emit([_clean(chunk)])
    if waiting or broken or lead is None:
        # Never copy an unknown prompt: its slots cannot be told from the template.
        note = b"not a saved reviewer prompt; see raw"
        return Pick(recognized=False, text=[note])
    while body and body[-1] == b"":
        body.pop()
    copied = 1 + sum(isinstance(item, bytes) for item in body)
    return Pick(lead=[lead], text=body, copied=copied)


# --- review and transcript ------------------------------------------------------

_VERDICT_WORD = re.compile(rb"(?i)(?<![a-z])verdict(?![a-z])")
_VERDICT_LEAD = rb"(?i)[\s#>*_{\"'`-]*(?:(?:overall|final)\W+)?verdict(?![a-z])"
# The only passing form: a line that is the verdict and nothing else.
_VERDICT_PASS = re.compile(
    _VERDICT_LEAD + rb"[\s:=*_\"'`-]*(?:is\b[\s*_\"'`]*)?"
    rb"(?:pass|compliant|approved?)[\s.!*_\"'`,}]*"
)
_VERDICT_FAIL = re.compile(
    rb"(?i)(?<![a-z])verdict(?![a-z]).*?(?<![a-z])(?:fail|issues|non-?compliant|"
    rb"not[ _-]+(?:compliant|approved?|pass)|blocked|cannot-verify|reject)"
)
_VERDICT_STATED = re.compile(_VERDICT_LEAD + rb"[\s*_\"'`]*(?::|=|is\b)")
_VERDICT_HEADING = re.compile(_VERDICT_LEAD + rb"(?:\s*\([^)]*\))?[\s*_:]*")
_BLOCKING = re.compile(rb"(?i)[\s*-]*F\d+\.\d+ sev=blocking\b")
_PATH_LINE = re.compile(
    rb"\bat=\S+?:\d+|(?:[\w-]\.\w+|/[\w.-]+|\.[A-Za-z][\w-]*|Makefile|Dockerfile):\d+"
)
_NO_ISSUES = re.compile(rb"(?i)\(no issues(?: found)?\)")  # says nothing failed


def _review(chunks) -> Pick:
    """Any failing verdict or blocking finding wins over any passing verdict."""
    pick, failed, stated = Pick(passed=True), None, None
    passed = unclear = heading = False
    for number, text, parts in _lines(chunks):
        # Not END: plain text would go in ahead of findings over ``_LONG`` bytes.
        pick.keep.add(REST, number)
        if _PATH_LINE.search(text):
            pick.keep.add(FAILING, number)
        for part in parts:
            part = _NO_ISSUES.sub(b"", part)
            if _BLOCKING.match(part):  # a failing id, not the outcome line
                pick.failing, heading = True, False
                pick.keep.add(FAILING, number)
                continue
            if heading and part.strip():  # the value under a "Verdict" heading
                heading = False
                if not _VERDICT_WORD.search(part):
                    part = b"verdict: " + part.strip()
            elif _VERDICT_HEADING.fullmatch(part) and not _VERDICT_FAIL.search(part):
                heading = True
                continue
            if _VERDICT_FAIL.search(part):
                failed = failed or number
            elif _VERDICT_PASS.fullmatch(part):
                passed, stated = True, number
            elif _VERDICT_STATED.match(part):
                unclear, stated = True, number
    pick.failing |= failed is not None
    pick.recognized = pick.failing or (passed and not unclear)
    for line in (failed, stated):
        if line:
            pick.keep.add(OUTCOME, line)
    return pick


_TRANSCRIPT_MATCH = re.compile(rb"(?i)error|fail|refused")
_JSON_RESULT = re.compile(rb'"type"\s*:\s*"result"')
_TEXT_RESULT = re.compile(
    rb"(?i)[\s#>*_-]*(?:(?:final|overall)\s+)?result\b[\s*_]*[:=]"
)
_TEXT_PASSED = re.compile(
    rb"(?i)[\s*_\"'`]*(?:pass(?:ed)?|success(?:ful)?|succeeded|ok|compliant)"
    rb"[\s.!*_\"'`]*"
)
_TEXT_FAILED = re.compile(
    rb"(?i)fail|error|refused|block|denied|abort|crash|time[ds]?[ _-]?out|"
    rb"non-?compliant|unsuccess|cannot|\bnot\b"
)


def _said(part: bytes) -> str | None:
    """What a transcript line says of the run: pass, fail, unknown, or None."""
    if part.lstrip().startswith(b"{") and b"result" in part:
        try:
            event = json.loads(part)
        except (ValueError, RecursionError):  # cut or broken
            return "unknown" if _JSON_RESULT.search(part) else None
        if not isinstance(event, dict) or event.get("type") != "result":
            return None
        error, subtype = event.get("is_error"), event.get("subtype")
        if error is True or str(subtype).startswith("error"):
            return "fail"
        good = subtype == "success" or (subtype is None and error is False)
        return "pass" if good else "unknown"
    if found := _TEXT_RESULT.match(part):
        value = part[found.end() :]
        if _TEXT_PASSED.fullmatch(value):
            return "pass"
        return "fail" if _TEXT_FAILED.search(value) else "unknown"
    return "unknown" if _JSON_RESULT.search(part) else None


def _transcript(chunks) -> Pick:
    """A failing result line wins; a passing one counts only if it is the last word.

    A text result must be the last line, a JSON result the last JSON line.
    """
    pick, tail, result, last = Pick(passed=True), deque(maxlen=30), None, None
    failed, unknown, final = None, False, None  # final: was the pass a JSON line?
    for number, text, parts in _lines(chunks):
        tail.append(number)
        if number <= 30:
            pick.keep.add(START, number)
        if _TRANSCRIPT_MATCH.search(text) or any(map(_FAILING.match, parts)):
            pick.keep.add(FAILING, number)
        if text.strip():
            last = number
        for part in parts:
            said = _said(part)
            if said:
                result = number
            is_json = part.lstrip().startswith(b"{")
            if said == "pass":
                final = is_json
                continue
            if said == "fail":
                failed = failed or number
            unknown |= said == "unknown"
            if part.strip() and (final is False or (final and is_json)):
                final = None  # the run went on after the pass
    pick.failing = failed is not None
    pick.recognized = pick.failing or (final is not None and not unknown)
    for line in (failed, result or last):
        if line:
            pick.keep.add(OUTCOME, line)
    for number in tail:
        pick.keep.add(END, number)
    return pick


# --- registry -------------------------------------------------------------------


@dataclass(frozen=True)
class Kind:
    pick: Callable[[Iterator[tuple[int, bytes, bool]]], Pick]
    allow_empty: bool = False  # True: no output at all can be a success
    not_run_exit: int | None = None  # this exit code means nothing ran
    # Text the kind repeats rather than reports; None checks every line for a failure.
    quoted: re.Pattern[bytes] | None = None


# Diff content, and the header lines that name files.
_DIFF_QUOTED = re.compile(
    rb"(?s)^(?:[+\- ].*|(?:diff |@@|index |Binary files |rename |copy )[^\r]*)"
)
_PROMPT_QUOTED = re.compile(rb"(?s).+")
# Finding lines; ``_BLOCKING`` in ``_review`` still catches the blocking ones.
_REVIEW_QUOTED = re.compile(rb"^[\s*-]*F\d+\.\d+\b[^\r]*")
# JSON events, but not text after a real carriage return.
_TRANSCRIPT_QUOTED = re.compile(rb"^\s*\{[^\r]*")


KINDS: dict[str, Kind] = {
    "pytest": Kind(_pytest, not_run_exit=5, quoted=_PY_PASSED_ID),
    "lint": Kind(_lint, quoted=_LINT_FIXED),
    "command": Kind(_command, allow_empty=True),
    "diff": Kind(_diff, allow_empty=True, quoted=_DIFF_QUOTED),
    "prompt": Kind(_prompt, quoted=_PROMPT_QUOTED),
    "review": Kind(_review, quoted=_REVIEW_QUOTED),
    "transcript": Kind(_transcript, quoted=_TRANSCRIPT_QUOTED),
}


# --- the summary ----------------------------------------------------------------


@dataclass(frozen=True)
class Summary:
    kind: str
    result: str
    complete: bool
    kept: int
    truncated: bool
    first_lines: tuple[bytes, ...]
    argv_line: bytes
    body: tuple[bytes | _Elided, ...]

    def render(self, record: Record) -> bytes:
        """The summary file for the published raw copy of the same output."""
        code = "none" if record.exit_code is None else record.exit_code
        redactions = "unknown" if record.redactions is None else record.redactions
        header = (
            f"exit code: {code}",
            f"result: {self.result}",
            f"complete: {'yes' if self.complete else 'no'}",
            f"summary: kind={self.kind} kept={self.kept} of={record.lines} "
            f"truncated={'yes' if self.truncated else 'no'}",
            f"raw: {record.path} sha256={record.sha256} bytes={record.bytes} "
            f"lines={record.lines} redactions={redactions}",
        )
        lines = [*self.first_lines, self.argv_line]
        lines += [line.encode() for line in header]
        lines += [
            item.line(record.path) if isinstance(item, _Elided) else item
            for item in self.body
        ]
        return b"\n".join(lines) + b"\n"


def _result(
    row: Kind,
    pick: Pick,
    seen: _Seen,
    exit_code: int | None,
    complete: bool,
    empty: bool,
) -> tuple[str, bool]:
    """``(result, complete)``: any failing signal wins, and a ``pass`` needs the
    kind's success signal (for ``command`` and ``diff`` that is exit zero)."""
    if row.not_run_exit is not None and exit_code == row.not_run_exit:
        return "not-run", complete
    if not complete or (exit_code is not None and exit_code < 0):
        return "interrupted", False
    recognized = pick.recognized and (row.allow_empty or not empty)
    if exit_code is None:
        return "not-run", recognized
    if empty and not row.allow_empty:
        return "error", False
    if pick.failing or seen.failures.size or exit_code:
        return "fail", recognized
    proven = recognized and pick.passed and not seen.unread
    return ("pass" if proven else "error"), recognized


# Rank and longest line, in the order a summary over the cap fills up.
_ORDER = (
    (OUTCOME, BYTE_LIMIT),
    (FAILING, _LONG), (END, _LONG), (START, _LONG),
    (FAILING, BYTE_LIMIT), (END, BYTE_LIMIT), (START, BYTE_LIMIT), (REST, BYTE_LIMIT),
)  # fmt: skip


def _take(
    raw: Path | str,
    chosen: dict[int, bytes],
    wanted: list[_Numbers],
    longest: int,
    room: list[int],
    tails: _Numbers,
) -> bool:
    """Copy into ``chosen`` each wanted line that fits; False if one did not.

    Each line is judged on its own: one that is too long never shuts out the next.
    A line in ``tails`` goes in together with the line above it, or not at all.
    ``room`` is the [lines, bytes] left, and is used up.
    """
    whole, last = True, max(numbers.last for numbers in wanted)
    head = None  # a line waiting for the location line under it
    for number, chunk, starts in _chunks(raw):
        if number > last:
            break
        if not starts or number in chosen or not any(number in n for n in wanted):
            continue
        group = [(number, _clean(chunk))]
        if head and head[0] == number - 1 and number in tails:
            group.insert(0, head)
        elif number + 1 in tails and any(number + 1 in n for n in wanted):
            head = group[0]
            continue
        head = None
        first, end = group[0][0], group[-1][0]
        # Lines start a block, extend one, or join two into one.
        blocks = 1 - (first - 1 in chosen) - (end + 1 in chosen)
        size = sum(len(text) + 1 for _, text in group) + blocks * _BLOCK_BYTES
        fits = len(group) + blocks <= room[0] and size <= room[1]
        if fits and all(len(text) <= longest for _, text in group):
            chosen.update(group)
            room[0] -= len(group) + blocks
            room[1] -= size
        else:
            whole = False
            if room[0] <= 0:
                break
    return whole


def _blocks(
    raw: Path | str, keep: Keep, of: int, lines_left: int, bytes_left: int
) -> tuple[list[bytes], int, bool] | None:
    """(body, raw lines kept, truncated), or None when the outcome does not fit."""
    chosen: dict[int, bytes] = {}
    room = [lines_left, bytes_left]
    whole = _take(raw, chosen, keep.ranks, BYTE_LIMIT, room, keep.tails)
    if not whole:  # start again, with room for the two notes on what was left out
        chosen, room = {}, [lines_left - 2, bytes_left - _NOTE_BYTES]
        for rank, longest in _ORDER:
            _take(raw, chosen, [keep.ranks[rank]], longest, room, keep.tails)
    if any(number not in chosen for number in keep.ranks[OUTCOME].numbers()):
        return None

    numbers = sorted(chosen)
    while numbers and not _plain(chosen[numbers[-1]]):  # no blank line at the end
        numbers.pop()
    body: list[bytes] = []
    start = 0
    for end, number in enumerate(numbers, 1):
        if end < len(numbers) and numbers[end] == number + 1:
            continue
        excerpt = [chosen[n] for n in numbers[start:end]]
        digest = hashlib.sha256(b"".join(line + b"\n" for line in excerpt)).hexdigest()
        body.append(f"@@ raw {numbers[start]}-{number} sha256={digest}".encode())
        body += excerpt
        start = end

    if not whole:
        printed, failing = set(numbers), keep.ranks[FAILING]
        heads = sum(n in failing and n not in keep.tails for n in numbers)
        elided = failing.size - keep.tails.size - heads
        cut = of - len(numbers) - elided
        if cut:
            body.append(f"@@ cut {cut} lines; see raw".encode())
        if elided:
            first = next(n for n in failing.numbers() if n not in printed)
            last = next(n for n in failing.numbers(-1) if n not in printed)
            body.append(f"failures-elided: {elided} raw: {first}-{last}".encode())
    return body, len(numbers), not whole


def summarize(
    kind: str,
    raw: Path | str,
    *,
    argv: Sequence[str],
    exit_code: int | None,
    complete: bool = True,
    first_lines: Sequence[bytes] = (),
) -> Summary:
    """Summarize the sanitized raw copy at ``raw``; an unknown kind is a KeyError.

    ``exit_code`` is None when no command ran, ``complete`` False when the capture was
    cut short, ``first_lines`` what the caller keeps above the header.
    """
    row = KINDS[kind]
    empty = os.path.getsize(raw) == 0
    seen = _Seen()
    pick = row.pick(_read(raw, row.quoted, seen))
    result, complete = _result(row, pick, seen, exit_code, complete, empty)
    if not pick.keep.ranks[FAILING].size:  # the kind named no failing line
        pick.keep.ranks[FAILING] = seen.failures

    # Redacted as one block: a private key spans lines.
    above_header = b"".join(line.removesuffix(b"\n") + b"\n" for line in first_lines)
    redacted = redact(above_header.decode("utf-8", "surrogateescape"))
    first = [
        _clean(line + b"\n")
        for line in redacted.encode("utf-8", "surrogateescape").split(b"\n")[:-1]
    ]
    command = " ".join(shlex.quote(redact(arg)) for arg in argv) or "(none)"
    command = command.replace("\r", "\\r").replace("\n", "\\n")
    argv_line = b"argv: " + command.encode("utf-8", "surrogateescape")

    above = [*first, *pick.lead]
    lines_left = LINE_LIMIT - len(above) - 6  # the six header lines
    bytes_left = BYTE_LIMIT - _HEADER_BYTES
    bytes_left -= sum(len(line) + 1 for line in (*above, argv_line))

    fitted = None
    if lines_left >= 2 and bytes_left >= _NOTE_BYTES:
        if pick.text is None:
            fitted = _blocks(raw, pick.keep, seen.lines, lines_left, bytes_left)
        else:
            size = sum(
                len(item) + 1 if isinstance(item, bytes) else _CLIP
                for item in pick.text
            )
            if len(pick.text) <= lines_left and size <= bytes_left:
                fitted = list(pick.text), pick.copied, False

    if fitted is None:  # an error summary, never a shortened success
        if result not in ("not-run", "interrupted") and exit_code is not None:
            result = "error"

        def clip(line: bytes) -> bytes:
            return line[:_CLIP].decode("utf-8", "ignore").encode()

        above, argv_line = [clip(line) for line in first[:10]], clip(argv_line)
        note = b"error: the header and the outcome line do not fit; see raw"
        fitted, complete = ([note], 0, True), False

    body, kept, truncated = fitted
    return Summary(
        kind=kind,
        result=result,
        complete=complete,
        kept=kept,
        truncated=truncated,
        first_lines=tuple(above),
        argv_line=argv_line,
        body=tuple(body),
    )
