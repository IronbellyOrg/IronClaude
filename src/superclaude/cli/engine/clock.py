"""Time helpers shared by the sweep and the ask net (issue 1210, Stage 1).

Moved here unchanged from ``cli/sweep/probes.py`` (``parse_time`` and its pattern) and
``cli/sweep/ledger.py`` (``iso_utc``, ``utc_now``).
"""

from __future__ import annotations

import re
from datetime import datetime, timezone

TIME_FORMAT = "%Y-%m-%dT%H:%M:%SZ"

# The two accepted time forms (DESIGN 7.2): SQLite, or ISO 8601 with seconds.
_TIME_RE = re.compile(
    r"\d{4}-\d{2}-\d{2}[ T]\d{2}:\d{2}:\d{2}(\.\d+)?(Z|z|[+-]\d{2}:\d{2})?"
)


def parse_time(value: object) -> datetime | None:
    """Aware UTC ``datetime`` from the two accepted forms (DESIGN 7.2); never raises.

    Accepted: SQLite ``YYYY-MM-DD HH:MM:SS`` (no zone, read as UTC) and ISO 8601 with
    ``Z`` or an offset. Anything else, including a non-string, is None.
    """
    if not isinstance(value, str):
        return None
    text = value.strip()
    if _TIME_RE.fullmatch(text) is None:  # date-only, no seconds or basic format
        return None
    if text.endswith(("Z", "z")):
        text = text[:-1] + "+00:00"
    try:
        parsed = datetime.fromisoformat(text)
    except ValueError:
        return None
    if parsed.tzinfo is None:
        if "T" in text:  # a naive ISO form is neither accepted form
            return None
        return parsed.replace(tzinfo=timezone.utc)
    try:
        return parsed.astimezone(timezone.utc)
    except (OverflowError, ValueError):
        return None


def iso_utc(value: datetime) -> str:
    """``YYYY-MM-DDTHH:MM:SSZ`` for an aware datetime."""
    return value.astimezone(timezone.utc).strftime(TIME_FORMAT)


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


def utc_stamp() -> str:
    """The current time as ``iso_utc`` writes it."""
    return iso_utc(utc_now())
