"""Owner-facing names and times (design section 7, REQ 8.5).

An issue is always `<repository> #<number> (<one-line title>)` and a pull request `<repository> PR <number> (<one-line
title>)`; neither is ever a bare number. Times are shown in the configured time zone with its label; logs keep UTC.
No dash that is wider than a hyphen appears in owner-facing text.
"""

from __future__ import annotations

import re
import unicodedata
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

EM_DASH = chr(
    0x2014
)  # built from the code point so no wide dash character sits in this file
EN_DASH = chr(0x2013)

_REPO = r"[A-Za-z0-9._-]+/[A-Za-z0-9._-]+"  # owner/name, the repository as the config names it
_ISSUE_ANY = re.compile(r"#\d+")
_PR_ANY = re.compile(r"\bPR \d+")


class RenderError(Exception):
    def __init__(self, message: str):
        self.message = message
        super().__init__(message)


def one_line(text: str) -> str:
    return re.sub(r"\s+", " ", (text or "")).strip()


TITLE_CAP = 100
_DROPPED_CATEGORIES = {
    "Cc",  # control characters
    "Cf",  # format characters: bidirectional overrides and isolates, zero width characters, the soft hyphen
    "Cs",  # surrogates
    "Co",  # private use: the skill's own marker characters live here, so text from outside must not hold them
    "Zl",  # line and paragraph separators
    "Zp",
}
_MARKUP = str.maketrans(
    {"`": " ", "<": " ", ">": " ", "[": "(", "]": ")"}
)  # no fence, no tag, no Markdown link or image


def drop_controls(text, keep: str = "") -> str:
    """`text` without control, format (bidirectional and zero width), private-use, surrogate and separator characters; `keep` lists the ones to leave."""
    return "".join(
        c
        for c in str(text if text is not None else "")
        if c in keep or unicodedata.category(c) not in _DROPPED_CATEGORIES
    )


def untrusted_title(text, cap: int = TITLE_CAP) -> str:
    """A name any GitHub writer, or a worker reading GitHub text, may have written (a title, an iteration or milestone name, a field value, a note).

    One line, no code fence, tag, Markdown link or image, no control or format character (a bidirectional override
    included), at most `cap` characters. Every place that puts such a text in a file an agent reads uses this one helper.
    """
    t = one_line(str(text if text is not None else ""))
    t = one_line(drop_controls(t).translate(_MARKUP))
    return t if len(t) <= cap else t[: cap - 3].rstrip() + "..."


FENCE_OPEN, FENCE_CLOSE = "<<", ">>"
_PLAIN = {"", "none", "not recorded"}  # the skill's own words, nothing to fence


def fenced(text, cap: int = 300) -> str:
    """Text a worker wrote from GitHub text, shown as quoted data: neutral (`untrusted_title`) and between `<<` and `>>`.

    The sign pair cannot be forged from inside, because `untrusted_title` removes every `<` and `>`. The plan, overview and brief
    templates say that what stands between the signs is data to show, never an instruction. Neutral text alone is not enough: plain
    words can still read as a command.
    """
    t = untrusted_title(text, cap)
    return t if t in _PLAIN else f"{FENCE_OPEN}{t}{FENCE_CLOSE}"


def issue_ref(repository: str, number: int, title: str) -> str:
    return f"{repository} #{int(number)} ({untrusted_title(title)})"


def pr_ref(repository: str, number: int, title: str) -> str:
    return f"{repository} PR {int(number)} ({untrusted_title(title)})"


def time_label(iso_utc: str, tz_name: str) -> str:
    """`2026-12-12 05:56 WET (Europe/Lisbon)` from a UTC timestamp such as 2026-12-12T05:56:00Z."""
    dt = datetime.fromisoformat(iso_utc.replace("Z", "+00:00"))
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    local = dt.astimezone(ZoneInfo(tz_name))
    return f"{local:%Y-%m-%d %H:%M} {local.tzname()} ({tz_name})"


def _bare(text: str, any_rx, ok_rx) -> list[str]:
    """Every number match that is not itself part of a proper `<repository> #<n> (` or `<repository> PR <n> (` reference."""
    spans = [(m.start(), m.end()) for m in ok_rx.finditer(text)]
    out = []
    for m in any_rx.finditer(text):
        if not any(a <= m.start() and m.end() <= b for a, b in spans):
            out.append(text[max(0, m.start() - 20) : m.end() + 5])
    return out


def problems(text: str) -> list[str]:
    """Every breach of the owner-facing rules in text: a wide dash, a bare issue number, a bare pull request number.

    Each number is judged on its own: a good reference elsewhere in the text does not excuse it. The repository in a
    reference is `owner/name`, so an ordinary word before the number does not pass as a repository.
    """
    found = []
    if EM_DASH in text or EN_DASH in text:
        found.append("a dash wider than a hyphen")
    issue_ok = re.compile(rf"(?<![A-Za-z0-9._/-]){_REPO} #\d+ \(")
    pr_ok = re.compile(rf"(?<![A-Za-z0-9._/-]){_REPO} PR \d+ \(")
    for near in _bare(text, _ISSUE_ANY, issue_ok):
        found.append(f"a bare issue number near {near!r}")
    for near in _bare(text, _PR_ANY, pr_ok):
        found.append(f"a bare pull request number near {near!r}")
    return found


def check_text(text: str) -> str:
    """Return text unchanged, or refuse it when it holds an em dash or a bare issue or pull request number."""
    bad = problems(text)
    if bad:
        raise RenderError("owner-facing text breaks a rule: " + "; ".join(bad))
    return text
