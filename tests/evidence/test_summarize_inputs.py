"""Every marking kind against the same awkward inputs: colour, line ends, size, cap."""

from __future__ import annotations

import re

import pytest

from .conftest import blocks

KINDS = ("lint", "command", "transcript", "review", "diff", "pytest")
FILLERS = 1200  # more lines than a summary holds
RULE = "\x1b]8;;https://docs.astral.sh/ruff/rules/unused-import\x1b\\F401\x1b]8;;\x1b\\"
LOCATION = re.compile(rb"src/a\d+\.py:1\b|tests/test_a\d+\.py::test_x")


def failure(kind: str, i: int, more: bytes = b"") -> list[bytes]:
    """One failure and its location; ``more`` lengthens the line that names it."""
    if kind == "lint":
        rule = b"F401 [*] `os` imported but unused" + more
        return [rule, b" --> src/a%d.py:1:8" % i, b"  |", b"1 | import os", b"  |"]
    line = {
        "command": b"src/a%d.py:1: error: boom",
        "transcript": b"error at src/a%d.py:1 boom",
        "review": b"F1.1 sev=blocking at=src/a%d.py:1 broken",
        "diff": b"error: patch failed: src/a%d.py:1",
        "pytest": b"FAILED tests/test_a%d.py::test_x - boom",
    }[kind]
    return [line % i + more]


def failing(kind: str, failures: list[bytes], count: int) -> list[bytes]:
    """A failing output of the kind around the given failure lines."""
    filler = [b"detail %d" % i for i in range(40)]
    if kind == "lint":
        return [*failures, b"Found %d errors." % count]
    if kind == "command":
        return [*filler, *failures, *filler, b"done"]
    if kind == "transcript":
        return [*filler, *failures, *filler, b"result: fail"]
    if kind == "review":
        return [b"Verdict: issues", *filler, *failures, *filler]
    if kind == "diff":
        head = [b"diff --git a/x b/x", b"--- a/x", b"+++ b/x", b"@@ -0,0 +1 @@", b"+x"]
        return [*head, *failures]
    return [
        b"===== test session starts =====",
        b"collected %d items" % count,
        b"===== short test summary info =====",
        *failures,
        b"===== %d failed in 1.00s =====" % count,
    ]


def numbers(text: bytes) -> list[int]:
    return [n for first, last, *_ in blocks(text) for n in range(first, last + 1)]


@pytest.mark.parametrize(
    "shape", ["crlf", "no-final-line-feed", "long-line", "over-the-cap"]
)
@pytest.mark.parametrize("kind", KINDS)
def test_an_awkward_failing_input_keeps_a_location(capture, kind, shape):
    count = 3000 if shape == "over-the-cap" else 2
    failures = []
    for i in range(count):
        long = shape == "long-line" and i == 0
        failures += failure(kind, i, b" " + b"x" * 200_100 if long else b"")
    lines = failing(kind, failures, count)
    end = b"\r\n" if shape == "crlf" else b"\n"
    data = end.join(lines) + (b"" if shape == "no-final-line-feed" else end)
    done = capture(kind, data, exit_code=0)
    assert done.header["result"] in ("fail", "error")
    assert any(LOCATION.search(line) for line in done.kept)
    assert done.header["truncated"] == (shape in ("long-line", "over-the-cap"))


def colour(line: bytes) -> bytes:
    """Codes before, inside and after the line, so that no pattern matches it raw."""
    return b"\x1b[1m" + line[:1] + b"\x1b[0m" + line[1:] + b"\x1b[m"


# Ruff's full format as 0.17 writes it with colour forced on.
RUFF = [
    b"\x1b[1m\x1b[91m%s\x1b[0m [\x1b[96m*\x1b[0m]\x1b[1m unused\x1b[0m" % RULE.encode(),
    b" \x1b[1m\x1b[94m--> \x1b[0msrc/a1.py:1:8",
    b"  \x1b[1m\x1b[94m|\x1b[0m",
    b"\x1b[1m\x1b[91minvalid-syntax:\x1b[0m\x1b[1m Expected a parameter\x1b[0m",
    b" \x1b[1m\x1b[94m--> \x1b[0msrc/a2.py:2:7",
    b"",
    b"Found 2 errors.",
]
PLAIN_RUFF = [
    b"F401 [*] unused",
    b" --> src/a1.py:1:8",
    b"  |",
    b"invalid-syntax: Expected a parameter",
    b" --> src/a2.py:2:7",
    b"",
    b"Found 2 errors.",
]


def pair(kind: str) -> tuple[list[bytes], list[bytes]]:
    """The same failing input without and with terminal codes."""
    if kind == "lint":
        return PLAIN_RUFF, RUFF
    failures = [line for i in range(3) for line in failure(kind, i)]
    padding = [b"+more" if kind == "diff" else b"more"] * FILLERS
    plain = failing(kind, [*padding, *failures, b"", *padding], 3)
    if kind == "pytest":
        start = plain.index(b"===== short test summary info =====")
        plain[start:start] = [b"===== FAILURES =====", b"___ test_x ___", *padding]
    return plain, [colour(line) for line in plain]


@pytest.mark.parametrize("kind", KINDS)
def test_colour_codes_change_neither_the_result_nor_the_lines(capture, kind):
    plain, coloured = pair(kind)
    a = capture(kind, b"\n".join(plain) + b"\n", exit_code=0)
    b = capture(kind, b"\n".join(coloured) + b"\n", exit_code=0)
    assert a.header["result"] == b.header["result"] == "fail"
    assert numbers(a.text) == numbers(b.text)
    assert any(LOCATION.search(line) for line in a.kept)


def test_coloured_ruff_keeps_both_rule_and_location_lines(capture):
    done = capture("lint", b"\n".join(RUFF) + b"\n", exit_code=1)
    assert done.kept == RUFF  # a short output is kept whole


@pytest.mark.parametrize(
    "kind, line",
    [
        ("command", b"Segmentation fault (core dumped)"),
        ("diff", b"fatal: bad revision 'x'"),
        ("pytest", b"make: *** [test] Error 1"),
        ("lint", b"error: Failed to parse a.py"),
        ("review", b"Traceback (most recent call last):"),
    ],
)
def test_a_failing_line_in_the_middle_is_kept_over_the_cap(capture, kind, line):
    lines = [b"diff --git a/x b/x", *[b"+more"] * FILLERS, line]
    lines += [b"+more"] * FILLERS
    if kind == "pytest":
        lines += [b"===== 1 passed in 1.00s ====="]
    elif kind == "lint":
        lines += [b"a.py:1:1: E1 bad", b"Found 1 error."]
    done = capture(kind, b"\n".join(lines) + b"\n", exit_code=1)
    assert line in done.kept
