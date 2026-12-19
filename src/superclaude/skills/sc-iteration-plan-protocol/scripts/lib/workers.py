"""The stub a worker fills: the fill markers and the check that a worker changed nothing outside them.

A worker is the `iterplan-worker` agent. The driver writes a stub (and keeps a copy under `stubs/`); the worker replaces each
fill marker with `Edit`; the checker verb of the wave then checks the filled file once.
"""

from __future__ import annotations

import re

FILL = re.compile(r"\{\{RF_PLACEHOLDER:[^{}]*\}\}|<!-- fill -->")
STUB_FIRST_LINE = "Status: incomplete"


def matches_stub(original: str, filled: str, flipped_ok: bool = False) -> bool:
    """True when `filled` equals `original` outside the fill markers, each marker standing for any text. Every byte counts, the first
    line too; `flipped_ok` accepts `Status: complete` in place of the stub's first line (the checker flips it). A linear match:
    prefix, suffix, then each fixed piece in order."""
    if (
        flipped_ok
        and original.startswith(STUB_FIRST_LINE + "\n")
        and filled.startswith("Status: complete\n")
    ):
        filled = STUB_FIRST_LINE + filled[len("Status: complete") :]
    # Blank space next to a marker is the worker's to shape: a many-line value goes on the lines under its label, and a marker with
    # nothing to put in it may be removed with its line. Every other byte counts.
    pieces = FILL.split(original)
    if len(pieces) > 1:
        pieces = (
            [pieces[0].rstrip()]
            + [p.strip() for p in pieces[1:-1]]
            + [pieces[-1].lstrip()]
        )
    if len(pieces) == 1:
        return filled == pieces[0]
    if (
        not filled.startswith(pieces[0])
        or not filled.endswith(pieces[-1])
        or len(filled) < len(pieces[0]) + len(pieces[-1])
    ):
        return False
    pos, limit = len(pieces[0]), len(filled) - len(pieces[-1])
    for piece in pieces[1:-1]:
        at = filled.find(piece, pos, limit)
        if at < 0:
            return False
        pos = at + len(piece)
    return True
