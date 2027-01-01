"""Real credential scanning with safe redaction in output.

Implements AC7: credential scanning that distinguishes real secrets from
template placeholders, with safe redaction to prevent secret leakage.

Detection patterns: API keys, tokens, passwords, env var values.
Exclusion patterns: ${VAR}, <YOUR_KEY>, xxx, placeholder templates.
Redaction: replaces detected secret values with [REDACTED] in all output.
"""

from __future__ import annotations

import re
from collections.abc import Iterator
from dataclasses import dataclass, field
from typing import Any

# Real secret patterns (compiled for performance)
_SECRET_PATTERNS: list[tuple[str, re.Pattern]] = [
    ("aws_access_key", re.compile(r"AKIA[0-9A-Z]{16}")),
    (
        "aws_secret_key",
        re.compile(r"(?:aws_secret_access_key|AWS_SECRET)\s*[=:]\s*[A-Za-z0-9/+=]{40}"),
    ),
    ("github_token", re.compile(r"(?:gh[pousr]_|github_pat_)[A-Za-z0-9_]{36,}")),
    ("github_classic_token", re.compile(r"ghp_[A-Za-z0-9_]{36}")),
    (
        "generic_api_key",
        re.compile(
            r"""(?:api[_-]?key|apikey|api[_-]?secret)\s*[=:"']\s*[A-Za-z0-9_\-]{20,}""",
            re.IGNORECASE,
        ),
    ),
    (
        "generic_token",
        re.compile(
            r"""(?:token|bearer|auth[_-]?token)\s*[=:"']\s*[A-Za-z0-9_\-\.]{20,}""",
            re.IGNORECASE,
        ),
    ),
    (
        "generic_password",
        re.compile(
            r"""(?:password|passwd|pwd)\s*[=:]\s*["']?([^\s"']{8,})""", re.IGNORECASE
        ),
    ),
    ("private_key", re.compile(r"-----BEGIN (?:RSA |EC |DSA )?PRIVATE KEY-----")),
    ("slack_token", re.compile(r"xox[baprs]-[0-9a-zA-Z\-]{10,}")),
    ("stripe_key", re.compile(r"sk_(?:live|test)_[0-9a-zA-Z]{24,}")),
]

# Template/placeholder patterns to exclude
_PLACEHOLDER_PATTERNS: list[re.Pattern] = [
    re.compile(r"\$\{[A-Z_]+\}"),  # ${VAR_NAME}
    re.compile(r"<YOUR[_\-]?[A-Z_]*>", re.IGNORECASE),  # <YOUR_API_KEY>
    re.compile(
        r"(?:xxx+|XXX+|placeholder|PLACEHOLDER|changeme|CHANGEME|your[_-]?(?:key|token|password|secret))",
        re.IGNORECASE,
    ),
    re.compile(r"process\.env\.[A-Z_]+"),  # process.env.VAR
    re.compile(r"os\.environ\.get\("),  # os.environ.get(
    re.compile(r"os\.getenv\("),  # os.getenv(
]

REDACTION_MARKER = "[REDACTED]"

# Patterns that match "key, separator, value"; the value decides placeholder or not.
_KEYED_PATTERNS = frozenset(
    {"aws_secret_key", "generic_api_key", "generic_token", "generic_password"}
)
_SEPARATOR = re.compile(r"""[=:"']\s*""")
_VALUE = re.compile(r"""[^\s"']*""")
_FIXED_PREFIX = re.compile(r"AKIA|gh[pousr]_|github_pat_|xox[baprs]-|sk_(?:live|test)_")
_LOOKUP_CALL = re.compile(r"os\.(?:getenv|environ\.get)\(\w*")


@dataclass
class SecretDetection:
    """A single detected secret."""

    pattern_name: str
    line_number: int
    line_content: str
    match_text: str
    is_placeholder: bool = False

    def to_dict(self) -> dict[str, Any]:
        return {
            "pattern_name": self.pattern_name,
            "line_number": self.line_number,
            "is_placeholder": self.is_placeholder,
            # Every real secret on the line, also in a placeholder's entry.
            "redacted_line": _redact_spans(
                self.line_content,
                [(s, e) for _, s, e, fake in _matches(self.line_content) if not fake],
            ),
        }


@dataclass
class ScanResult:
    """Result of scanning a file for credentials."""

    file_path: str
    secrets_found: list[SecretDetection] = field(default_factory=list)
    placeholders_excluded: list[SecretDetection] = field(default_factory=list)

    @property
    def real_secret_count(self) -> int:
        return len(self.secrets_found)

    @property
    def placeholder_count(self) -> int:
        return len(self.placeholders_excluded)

    def to_dict(self) -> dict[str, Any]:
        return {
            "file_path": self.file_path,
            "real_secrets": [s.to_dict() for s in self.secrets_found],
            "placeholders_excluded": [s.to_dict() for s in self.placeholders_excluded],
            "real_secret_count": self.real_secret_count,
            "placeholder_count": self.placeholder_count,
        }


def _is_placeholder(value: str) -> bool:
    """Check if a whole value (not just a part of it) is a template placeholder."""
    return bool(_LOOKUP_CALL.fullmatch(value)) or any(
        pat.fullmatch(value) for pat in _PLACEHOLDER_PATTERNS
    )


def _matches(line: str) -> Iterator[tuple[str, int, int, bool]]:
    """Yield (pattern name, start, end, is_placeholder) for every match on a line."""
    for name, pattern in _SECRET_PATTERNS:
        keyed = name in _KEYED_PATTERNS
        pos = 0
        seen: set[int] = set()  # value starts already recorded
        while (match := pattern.search(line, pos)) is not None:
            start, end = match.span()
            # A value can swallow the next keyword, so keyed searches restart inside it.
            pos = start + 1 if keyed else end
            if keyed:
                if pattern.groups:
                    value_start = match.start(1)
                else:
                    value_start = start + _SEPARATOR.search(match.group(0)).end()
                # "auth_token=" also matches at "token=": same value, count it once.
                if value_start in seen:
                    continue
                seen.add(value_start)
                value = _VALUE.match(line, value_start).group(0).rstrip(",;)")
                placeholder = _is_placeholder(value)
                if not placeholder:
                    end = max(end, value_start + len(value))
            else:
                prefix = _FIXED_PREFIX.match(match.group(0))
                # A private key header has no prefix and is never a placeholder.
                placeholder = prefix is not None and _is_placeholder(
                    match.group(0)[prefix.end() :]
                )
            yield name, start, end, placeholder


def _redact_spans(text: str, spans: list[tuple[int, int]]) -> str:
    """Join overlapping spans, then replace each joined span with the marker."""
    joined: list[tuple[int, int]] = []
    for start, end in sorted(spans):
        if joined and start < joined[-1][1]:
            joined[-1] = (joined[-1][0], max(joined[-1][1], end))
        else:
            joined.append((start, end))
    for start, end in reversed(joined):
        text = text[:start] + REDACTION_MARKER + text[end:]
    return text


def scan_content(file_path: str, content: str) -> ScanResult:
    """Scan file content for real secrets, excluding template placeholders.

    Every match of every pattern is recorded and judged on its own. Known limit:
    a second fixed-prefix token written against a first with no separator may be
    missed when the first match consumed its prefix.

    Args:
        file_path: Path to the file being scanned.
        content: File content to scan.

    Returns:
        ScanResult with real secrets and excluded placeholders.
    """
    result = ScanResult(file_path=file_path)

    for line_num, line in enumerate(content.splitlines(), start=1):
        for pattern_name, start, end, placeholder in _matches(line):
            detection = SecretDetection(
                pattern_name=pattern_name,
                line_number=line_num,
                line_content=line,
                match_text=line[start:end],
                is_placeholder=placeholder,
            )
            if placeholder:
                result.placeholders_excluded.append(detection)
            else:
                result.secrets_found.append(detection)

    return result


def redact_output(text: str, detections: list[SecretDetection]) -> str:
    """Replace all detected secret values with [REDACTED] in output text."""
    # Positions are taken from the original text, so one match cannot hide another.
    spans = [
        found.span()
        for det in detections
        if not det.is_placeholder
        for found in re.finditer(re.escape(det.match_text), text)
    ]
    return _redact_spans(text, spans)
