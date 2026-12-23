"""The transcript summary: both ends, every error line and the result line."""

from __future__ import annotations


def test_keeps_ends_error_lines_and_result_line(capture):
    lines = [b"turn %d" % i for i in range(1, 501)]
    lines[99] = b"tool Error: nope"
    lines[199] = b"the test FAIL-ed"
    lines[299] = b"request Refused"
    lines[399] = b'{"type":"result","is_error":false}'
    done = capture("transcript", b"\n".join(lines) + b"\n", exit_code=0)
    assert done.kept == (
        lines[:30] + [lines[99], lines[199], lines[299], lines[399]] + lines[-30:]
    )
    assert done.header["result"] == "fail"  # the plain ``FAIL-ed`` line


def test_keeps_both_the_result_line_and_a_later_failure(capture):
    filler = [b"turn %d" % i for i in range(40)]
    middle = [b'{"type":"result","subtype":"success"}', b"error: boom"]
    data = b"\n".join(filler + middle + filler) + b"\n"
    done = capture("transcript", data)
    assert done.header["result"] == "fail"
    assert set(middle) <= set(done.kept)


def test_without_a_result_line_it_is_not_a_pass(capture):
    assert capture("transcript", b"turn 1\n").header["result"] == "error"
    data = b'{"type":"result","is_error":true}\n'
    assert capture("transcript", data).header["result"] == "fail"
