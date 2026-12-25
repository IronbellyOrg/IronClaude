"""Secret safety wrapper for /sc:handoff (design section 5.7, MR section 6.2).

Reuses the pattern lists of ``superclaude.cli.audit.credential_scanner`` but
not its scan function: that one reports only the first match of a pattern per
line and drops a match when a placeholder occurs anywhere on the line, which
hides real secrets in a one-line JSON record.

``redact_text`` and ``scan_json_line`` are the only functions here that produce
a model-visible or file-visible string. Reports carry a pattern name, a label
and a line number, never the matched text.
"""

from __future__ import annotations

import json
import re
from collections import Counter
from dataclasses import dataclass, field
from typing import Any

from superclaude.cli.audit.credential_scanner import (
    _PLACEHOLDER_PATTERNS,
    _SECRET_PATTERNS,
    REDACTION_MARKER,
)

UNSCANNABLE_MARKER = "[REDACTED: unscannable]"
MAX_PASSES = 3
KEY_DENY_NAME = "key_deny_list"
KEY_DENY_WORDS = (
    "credential",
    "token",
    "secret",
    "password",
    "authorization",
    "api_key",
)

# Extension point E3: extra patterns, no placeholder exemption (over-redaction
# is accepted). The key shapes the gateway really uses are unverified.
EXTRA_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    (
        "openai_style_key",  # also sk-ant- and sk-proj-
        re.compile(r"(?<![A-Za-z0-9])sk-[A-Za-z0-9_\-]{20,}"),
    ),
    ("google_api_key", re.compile(r"(?<![A-Za-z0-9])AIza[0-9A-Za-z_\-]{35}")),
    ("jwt", re.compile(r"eyJ[A-Za-z0-9_\-]+\.[A-Za-z0-9_\-]+\.[A-Za-z0-9_\-]+")),
    (
        "bearer_header",
        re.compile(
            r"""authorization\s*[:=]\s*["']?bearer\s+[A-Za-z0-9._~+/\-]{8,}=*""",
            re.IGNORECASE,
        ),
    ),
    (
        "url_credentials",
        re.compile(r"""[A-Za-z][A-Za-z0-9+.\-]*://[^\s/:@"']+:[^\s/@"']+@[^\s/"']+"""),
    ),
    (
        "private_key_field",
        re.compile(r""""private_key"\s*:\s*"(?:[^"\\]|\\.)*(?:"|$)"""),
    ),
)

# (name, pattern, shared). The shared private_key marker is left out: the
# block rule below covers it and would otherwise count one block twice.
_PATTERNS: list[tuple[str, re.Pattern[str], bool]] = [
    (name, pat, True) for name, pat in _SECRET_PATTERNS if name != "private_key"
] + [(name, pat, False) for name, pat in EXTRA_PATTERNS]

_KEY_OPEN = re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")
_KEY_CLOSE = re.compile(r"-----END [A-Z ]*PRIVATE KEY-----")
_VALUE_START = re.compile(r"""[=:"']""")


@dataclass(frozen=True)
class Hit:
    """One redaction: pattern name, source label and line. Never the text."""

    pattern: str
    label: str
    line: int


@dataclass
class RedactResult:
    """Redacted text, hits by pattern name (one per match), and the reports."""

    text: str
    hits: Counter = field(default_factory=Counter)
    reports: list[Hit] = field(default_factory=list)


def _value_part(match: re.Match[str]) -> str:
    if match.re.groups and match.group(1) is not None:
        return match.group(1)
    whole = match.group(0)
    start = _VALUE_START.search(whole)
    return whole[start.end() :].lstrip() if start else whole


def _is_placeholder(match: re.Match[str]) -> bool:
    value = _value_part(match)
    return any(p.fullmatch(value) for p in _PLACEHOLDER_PATTERNS)


def _find_spans(text: str) -> list[tuple[int, int, str]]:
    spans: list[tuple[int, int, str]] = []
    pos = 0
    while (opening := _KEY_OPEN.search(text, pos)) is not None:
        closing = _KEY_CLOSE.search(text, opening.end())
        end = closing.end() if closing else len(text)  # no close: rest of value
        spans.append((opening.start(), end, "private_key"))
        pos = end
    for name, pattern, shared in _PATTERNS:
        for match in pattern.finditer(text):
            if shared and _is_placeholder(match):
                continue
            spans.append((match.start(), match.end(), name))
    return spans


def _cut(text: str, spans: list[tuple[int, int, str]]) -> str:
    out: list[str] = []
    last = 0
    for start, end, _ in sorted(spans):
        if start > last:
            out.append(text[last:start])
        if end > last:
            out.append(REDACTION_MARKER)
            last = end
    out.append(text[last:])
    return "".join(out)


def _redact(text: str, label: str, fixed_line: int | None) -> RedactResult:
    result = RedactResult(text)
    for _ in range(MAX_PASSES):
        spans = _find_spans(result.text)
        if not spans:
            return result
        for start, _end, name in spans:
            line = fixed_line or result.text.count("\n", 0, start) + 1
            result.hits[name] += 1
            result.reports.append(Hit(name, label, line))
        result.text = _cut(result.text, spans)
    if _find_spans(result.text):
        result.text = UNSCANNABLE_MARKER
    return result


def redact_text(text: str, *, source_label: str) -> RedactResult:
    """Redact every secret in ``text``; the result never reveals a match."""
    if not isinstance(text, str):
        raise TypeError(f"redact_text needs str, got {type(text).__name__}")
    return _redact(text, source_label, None)


def _walk(obj: Any, label: str, line: int, total: RedactResult) -> Any:
    if isinstance(obj, str):
        part = _redact(obj, label, line)
        total.hits.update(part.hits)
        total.reports.extend(part.reports)
        return part.text
    if isinstance(obj, list):
        return [_walk(item, label, line, total) for item in obj]
    if not isinstance(obj, dict):
        return obj
    out: dict[str, Any] = {}
    for key, value in obj.items():
        new_key = _walk(key, label, line, total)
        while new_key in out:  # two redacted keys must not overwrite each other
            new_key += "'"
        if any(word in key.lower() for word in KEY_DENY_WORDS):
            out[new_key] = REDACTION_MARKER
            total.hits[KEY_DENY_NAME] += 1
            total.reports.append(Hit(KEY_DENY_NAME, label, line))
        else:
            out[new_key] = _walk(value, label, line, total)
    return out


def scan_json_line(
    line: str, *, source_label: str = "json", line_number: int = 1
) -> RedactResult:
    """Redact one JSON record: every decoded string value and every key.

    A line that is not valid JSON is redacted as plain text instead.
    """
    try:
        record = json.loads(line)
        total = RedactResult("")
        clean = _walk(record, source_label, line_number, total)
    except (ValueError, RecursionError):
        return _redact(line, source_label, line_number)
    total.text = json.dumps(clean, separators=(",", ":"))
    return total
