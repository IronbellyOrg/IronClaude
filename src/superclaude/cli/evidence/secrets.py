"""Redact token-shaped values from evidence before it is kept or quoted."""

from __future__ import annotations

import hashlib
import io
import re
from dataclasses import dataclass
from typing import BinaryIO

# What may stand before a token: no word character, or an escape that ends in one (``\n``,
# ``\x1b``, ``\u000a``, octal) or a terminal code (``ESC[31m``, ``ESC(B``).
_TOKEN_LEADS = (
    rb"![A-Za-z0-9_-]",
    rb"=\\[0efnrtv]",
    rb"=\\[0-7]{3}",
    rb"=\\x[0-9A-Fa-f]{2}",
    rb"=\\u[0-9A-Fa-f]{4}",
    rb"=\\U[0-9A-Fa-f]{8}",
    rb"=[0-9][ABCDGHJKhlm]",
    # A code with no digit needs its escape, raw or written out: ``[m`` alone is text.
    rb"=\x1b\[[ABCDGHJKhlm]",
    rb"=\\e\[[ABCDGHJKhlm]",
    rb"=\\033\[[ABCDGHJKhlm]",
    rb"=\\x1[Bb]\[[ABCDGHJKhlm]",
    rb"=\\u001[Bb]\[[ABCDGHJKhlm]",
    rb"=\x1b[0-9A-Za-z]",
    rb"=\x1b[()][0-9A-Z]",
)


def _token_start(prefix: bytes) -> bytes:
    """``prefix`` where a token may begin; the literal comes first, which is fast."""
    leads = b"|".join(rb"(?<" + lead + prefix + rb")" for lead in _TOKEN_LEADS)
    return prefix + rb"(?:" + leads + rb")"


# A copy of SECRET_CONTENT_RES in scripts/worktree_cleanup.py (that script runs with
# `uv run --no-project` and cannot import this package); a test keeps the two equal.
TOKEN_PATTERNS = tuple(
    (name, re.compile(pattern))
    for name, pattern in (
        ("github-token", _token_start(rb"gh") + rb"[pousr]_[A-Za-z0-9]{20,}"),
        ("github-pat", _token_start(rb"github_pat_") + rb"[A-Za-z0-9_]{20,}"),
        ("sk-key", _token_start(rb"sk-") + rb"(?:ant-)?[A-Za-z0-9_-]{20,}"),
        ("aws-access-key", _token_start(rb"AKIA") + rb"[0-9A-Z]{16}"),
        ("slack-token", rb"xox[abprs]-[A-Za-z0-9-]{10,}"),
        ("google-api-key", rb"AIza[0-9A-Za-z_-]{35}"),
        ("private-key", rb"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
        ("jwt", rb"eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}"),
    )
)

# The private-key pattern matches the header only. ``_drop_keys`` redacts from there
# through the next end marker, whatever lies between, or else to the end of input.
_KEY_BEGIN = dict(TOKEN_PATTERNS)["private-key"]
_KEY_END = re.compile(rb"-----END [A-Z ]*PRIVATE KEY-----")
_KEY_MARKER = b"[redacted:private-key]"
_REDACTORS = tuple(item for item in TOKEN_PATTERNS if item[0] != "private-key")

_MARKER = b"[redacted:"
_CHUNK = 1 << 20
# Bytes a token can hold, and those plus what a JWT or a key header adds.
_RUN_BYTES = b"ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789_-"
# The last part is what an escape or a terminal code before a token is made of.
_TOKEN_BYTES = _RUN_BYTES + b". " + b"\\[;?()\x1b"
# The longest lead a pattern looks back over (``\U`` and eight hex digits).
_LEAD = 10
# The longest run held back to the next chunk; longer than any real token but a JWT,
# which is held whole up to ``_JWT_CAP`` while it has not matched yet (``_open_jwt``).
_WINDOW = 1 << 16
# A JWT still unfinished past this is redacted at once, to bound the memory. That can
# also redact a long run of token characters that only happens to hold ``eyJ``.
_JWT_CAP = 1 << 22
_JWT = dict(TOKEN_PATTERNS)["jwt"]
# Built here so that no line of this file looks like a token; ``_JWT`` matches it.
_JWT_STAND_IN = b"eyJ" + b".".join([b"0" * 10] * 3)


@dataclass(frozen=True)
class Sanitized:
    """Facts of the redacted bytes; ``redactions`` is None when it cannot be known."""

    sha256: str
    bytes: int
    lines: int
    redactions: int | None


def _open_jwt(data: bytes) -> int | None:
    """Where a JWT that has not matched yet may start, in the run that ends ``data``.

    A JWT has three dot-separated parts and its payload mostly starts ``eyJ`` like its
    header, so this is the earliest ``eyJ`` of the last three parts outside a match.
    """
    run = len(data.rstrip(_RUN_BYTES + b"."))
    parts = data[run:].rsplit(b".", 3)[-3:]
    at = data.find(b"eyJ", len(data) - len(b".".join(parts)))
    for match in _JWT.finditer(data, run):
        if at < match.start():
            break
        if at < match.end():
            at = data.find(b"eyJ", match.end())
    return None if at < 0 else at


def _cut_run(data: bytes) -> tuple[int, bool]:
    """Where to cut a run too long to hold, and whether a token may go on past it.

    The cut leaves ``_WINDOW`` bytes, moved past any token or key end marker it would
    split, and up to a token whose escape it would split. It then moves back to the
    start of a JWT that has not matched yet, and of any match that runs into it.
    """
    cut, unfinished = len(data) - _WINDOW, False
    spans = sorted(
        (*match.span(), name != "private-key")
        for name, rx in (*TOKEN_PATTERNS, ("private-key", _KEY_END))
        for match in rx.finditer(data)
    )
    reach = 0  # where the matches seen so far end
    for start, end, is_token in spans:
        if 0 < start - cut < _LEAD and start >= reach:
            cut = start  # the start of a piece counts as the start of a word
        elif start < cut < end:
            cut, unfinished = end, is_token and end == len(data)
        reach = max(reach, end)
    jwt = _open_jwt(data)
    if jwt is not None and jwt < cut:
        cut, unfinished = jwt, False
        for start, end, _ in reversed(spans):
            if start < cut < end:
                cut = start
    return cut, unfinished


def _pieces(source: BinaryIO):
    """Lines of ``source``; a long line's pieces split no token under ``_WINDOW``."""
    carry, skip = b"", b""  # ``skip``: the bytes a redacted token may go on with
    while chunk := source.readline(_CHUNK):
        full = len(chunk) == _CHUNK and not chunk.endswith(b"\n")
        if skip:  # the rest of a token that is already redacted
            chunk = chunk.lstrip(skip)
            if chunk or not full:
                skip = b""
        data, carry = carry + chunk, b""
        if full:
            cut = len(data.rstrip(_TOKEN_BYTES))
            if len(data) - cut > _WINDOW:
                cut, unfinished = _cut_run(data)
                skip = _RUN_BYTES if unfinished else b""
            data, carry = data[:cut], data[cut:]
            if len(carry) > _JWT_CAP and _open_jwt(carry) is not None:
                # Drop it all, with any match that runs into it, and mark it once.
                data, carry, skip = data + _JWT_STAND_IN, b"", _RUN_BYTES + b"."
        if data:
            yield data
    if carry:
        yield carry


def _replace_tokens(piece: bytes) -> tuple[bytes, int]:
    """``piece`` with every token replaced, and how many.

    All patterns look at the unchanged bytes and overlapping matches go as one, so a
    short match inside a longer secret cannot leave the rest of it behind.
    """
    spans = sorted(
        (match.start(), -match.end(), name)
        for name, rx in _REDACTORS
        for match in rx.finditer(piece)
    )
    parts, pos, end, name, count = [], 0, 0, "", 0
    for start, negated, found in [*spans, (len(piece) + 1, 0, "")]:
        if name and start >= end:  # the run of overlapping matches is over
            parts.append(f"[redacted:{name}]".encode())
            pos, count, name = end, count + 1, ""
        if found:
            if not name:
                parts.append(piece[pos:start])
                name = found
            end = max(end, -negated)
    parts.append(piece[pos:])
    return b"".join(parts), count


def _marked(part: bytes) -> bytes:
    """``part`` replaced by the key marker, its line ending kept."""
    body = part.rstrip(b"\r\n")
    return (_KEY_MARKER if body.strip() else body) + part[len(body) :]


def _drop_keys(piece: bytes, in_key: bool) -> tuple[bytes, bool, int]:
    """``piece`` with keys replaced, whether one is still open, and how many began."""
    parts, pos, began = [], 0, 0
    while pos < len(piece):
        if in_key:
            end = _KEY_END.search(piece, pos)
            stop = end.end() if end else len(piece)
            parts.append(_marked(piece[pos:stop]))
            in_key = end is None
        else:
            begin = _KEY_BEGIN.search(piece, pos)
            stop = begin.start() if begin else len(piece)
            parts.append(piece[pos:stop])
            in_key = begin is not None
            began += in_key
        pos = stop
    return b"".join(parts), in_key, began


def sanitize(source: BinaryIO, target: BinaryIO) -> Sanitized:
    """Copy ``source`` to ``target`` with every token replaced, counting each once.

    Input that already holds a marker was redacted before by an unknown amount, so the
    count is None rather than a number that is too low.
    """
    digest = hashlib.sha256()
    size = newlines = count = 0
    prior = in_key = False
    last = tail = b""
    for piece in _pieces(source):
        seen = tail + piece  # a marker can straddle two pieces
        prior = prior or _MARKER in seen
        tail = seen[1 - len(_MARKER) :]
        piece, in_key, hits = _drop_keys(piece, in_key)
        count += hits
        piece, hits = _replace_tokens(piece)
        count += hits
        target.write(piece)
        digest.update(piece)
        size += len(piece)
        newlines += piece.count(b"\n")
        last = piece[-1:] or last
    lines = newlines + (last not in (b"", b"\n"))
    return Sanitized(digest.hexdigest(), size, lines, None if prior else count)


def redact(text: str) -> str:
    """``text`` with every token replaced, for values quoted outside the spool."""
    out = io.BytesIO()
    sanitize(io.BytesIO(text.encode("utf-8", "surrogateescape")), out)
    return out.getvalue().decode("utf-8", "surrogateescape")
