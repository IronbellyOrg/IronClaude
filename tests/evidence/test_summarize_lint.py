"""The lint summary: diagnostics, the count line and the result line."""

from __future__ import annotations

import re

import pytest

FULL = b"""F401 [*] `os` imported but unused
 --> a.py:1:8
  |
1 | import os
  |        ^^
  |
Found 1 error.
[*] 1 fixable with the `--fix` option.
"""


def test_keeps_diagnostics_and_the_result_line(capture):
    done = capture("lint", FULL, exit_code=1)
    assert done.header["result"] == "fail"
    assert done.kept == FULL.splitlines()


def test_clean_run_is_a_pass(capture):
    done = capture("lint", b"Linting...\nAll checks passed!\n")
    assert done.header["result"] == "pass"
    assert done.kept == [b"Linting...", b"All checks passed!"]


@pytest.mark.parametrize(
    "data, result",
    [
        (b"a.py:1:8: F401 unused\nFound 1 error.\n", "fail"),
        (b"Would reformat: a.py\n1 file would be reformatted\n", "fail"),
        (b"ruff: command not found\n", "fail"),
        (b"", "error"),
    ],
)
def test_exit_zero_alone_is_never_a_pass(capture, data, result):
    assert capture("lint", data).header["result"] == result


def test_diagnostics_past_the_cap_are_counted(capture):
    data = b"".join(b"a.py:%d:1: E1 bad\n" % i for i in range(5000))
    done = capture("lint", data + b"Found 5000 errors.\n", exit_code=1)
    assert done.header["truncated"]
    assert done.kept[-1] == b"Found 5000 errors."
    assert f"failures-elided: {5000 - len(done.kept) + 1} raw: ".encode() in done.text


def test_both_closing_lines_survive_the_cap(capture):
    data = b"".join(b"a.py:%d:1: E1 bad\n" % i for i in range(5000))
    closing = [b"Found 5000 errors.", b"[*] 5000 fixable with the `--fix` option."]
    done = capture("lint", data + b"\n".join(closing) + b"\n", exit_code=1)
    assert done.header["truncated"]
    assert done.kept[-2:] == closing


def test_a_two_line_diagnostic_is_one_failure(capture):
    one = b"F401 [*] `os` imported but unused\n --> a.py:1:8\n"
    done = capture("lint", one * 2000 + b"Found 2000 errors.\n", exit_code=1)
    elided = re.search(rb"^failures-elided: (\d+) ", done.text, re.M)
    assert sum(x.startswith(b"F401 ") for x in done.kept) + int(elided[1]) == 2000


def test_every_kept_diagnostic_keeps_its_location(capture):
    frame = b"  |\n1 | import os\n  |        ^^\n  |\n"
    data = b"".join(
        b"F401 [*] `os` imported but unused\n --> a%d.py:1:8\n" % i + frame
        for i in range(1500)
    )
    done = capture("lint", data + b"Found 1500 errors.\n", exit_code=1)
    rules = [i for i, x in enumerate(done.kept) if x.startswith(b"F401 ")]
    assert done.header["truncated"] and rules
    assert all(done.kept[i + 1].startswith(b" --> a") for i in rules)
    assert sum(x.startswith(b" --> ") for x in done.kept) == len(rules)
    elided = re.search(rb"^failures-elided: (\d+) ", done.text, re.M)
    assert len(rules) + int(elided[1]) == 1500


@pytest.mark.parametrize(
    "line",
    [
        b"  /p/a.py:3:5 - error: bad (reportX)",  # pyright
        b"src/a.ts(3,5): error TS2322: bad",  # tsc
        b"   3:5  error  bad  no-undef",  # eslint stylish
        b"a.go: line 3, something no pattern knows",
    ],
)
def test_a_diagnostic_of_any_tool_is_kept(capture, line):
    done = capture("lint", line + b"\n1 error, 0 warnings\n", exit_code=1)
    assert done.header["result"] == "fail"
    assert line in done.kept


@pytest.mark.parametrize(
    "line", [b"  /p/a%d.py:3:5 - error: bad", b"a%d.ts(3,5): error TS1: bad"]
)
def test_type_checker_errors_past_the_cap_are_counted(capture, line):
    data = b"".join(line % i + b"\n" for i in range(3000))
    done = capture("lint", data + b"3000 errors, 0 warnings\n", exit_code=1)
    elided = re.search(rb"^failures-elided: (\d+) ", done.text, re.M)
    errors = sum(b"error" in x for x in done.kept) - 1  # the count line
    assert errors + int(elided[1]) == 3000
