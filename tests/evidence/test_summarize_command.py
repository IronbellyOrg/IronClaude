"""The generic command summary, the line rule and the kind registry."""

from __future__ import annotations

import re

import pytest

from superclaude.cli.evidence.summarize import KINDS, Kind, Pick


def test_keeps_first_lines_errors_with_context_and_last_lines(capture):
    lines = [b"step %d" % i for i in range(1, 501)]
    lines[249] = b"an error happened"
    done = capture("command", b"\n".join(lines) + b"\n")
    expected = lines[:20] + lines[247:252] + lines[-40:]
    assert done.kept == expected
    assert (done.header["result"], done.header["of"]) == ("pass", 500)
    assert not done.header["truncated"]


@pytest.mark.parametrize(
    "line",
    [b"FAILED tests/x.py", b"make: *** [all] Error 2", b"3 failed", b"error: no"],
)
def test_exit_zero_with_failing_output_is_not_a_pass(capture, line):
    assert capture("command", b"start\n" + line + b"\n").header["result"] == "fail"


def test_silent_success_is_a_pass(capture):
    assert capture("command", b"").header["result"] == "pass"


@pytest.mark.parametrize(
    "data, line",
    [
        (b"a crlf line\r\n", b"a crlf line"),
        (b"a lone\rcarriage\n", b"a lone\\rcarriage"),
    ],
)
def test_carriage_returns(capture, data, line):
    done = capture("command", data)
    assert done.kept == [line]
    assert b"\r" not in done.text


def test_blank_tail_does_not_end_the_summary_blank(capture):
    assert capture("command", b"done\n\n\r\n\n").kept == [b"done"]


def test_over_the_byte_cap_keeps_the_end(capture):
    data = b"".join(b"%04d " % i + b"x" * 8000 + b"\n" for i in range(100))
    done = capture("command", data)
    assert done.header["truncated"]
    assert done.kept[-1].startswith(b"0099 ")
    assert b"\n@@ cut " in done.text


@pytest.mark.parametrize(
    "block, errors", [([b"ERROR: x"], 5000), ([b"a", b"ERROR: x", b"b"], 2000)]
)
def test_left_out_lines_are_counted_once(capture, block, errors):
    lines = block * errors
    done = capture("command", b"\n".join(lines) + b"\n")
    cut = re.search(rb"^@@ cut (\d+) lines", done.text, re.M)
    elided = re.search(rb"^failures-elided: (\d+) ", done.text, re.M)
    cut, elided = (int(found[1]) if found else 0 for found in (cut, elided))
    assert len(done.kept) + cut + elided == len(lines)
    assert elided == errors - done.kept.count(b"ERROR: x")


@pytest.mark.parametrize("sizes", [(200_100,), (199_000,), (150_000, 150_000)])
@pytest.mark.parametrize(
    "kind, first, last", [("command", 20, 40), ("transcript", 30, 30)]
)
def test_a_line_too_long_to_fit_shuts_out_no_other(capture, kind, first, last, sizes):
    short = [b"step %d" % i for i in range(100)]
    errors = [b"error " + b"x" * (size - 6) for size in sizes]
    lines = short[:50] + errors + short[50:]
    done = capture(kind, b"\n".join(lines) + b"\n", exit_code=1)
    assert set(short[:first] + short[-last:]) <= set(done.kept)
    assert re.search(rb"^failures-elided: 1 raw: ", done.text, re.M)


def test_argv_with_line_breaks_is_one_line(capture):
    done = capture("command", b"ok\n", argv=("sh", "-c", "echo a\necho b\r"))
    assert done.header["argv"] == "sh -c 'echo a\\necho b\\r'"


def test_a_new_kind_is_one_function_and_one_row(capture, monkeypatch):
    def first_line(chunks):
        pick = Pick()
        for number, chunk, _ in chunks:
            if number == 1:
                pick.keep.add(0, number)
        return pick

    monkeypatch.setitem(KINDS, "fake", Kind(first_line))
    done = capture("fake", b"one\ntwo\n")
    assert (done.header["kind"], done.kept) == ("fake", [b"one"])
