"""Exit zero with a failing, unknown or unfinished output is never a ``pass``."""

from __future__ import annotations

import pytest

from superclaude.cli.evidence.summarize import KINDS

OK = b"===== 3 passed in 1.00s =====\n"
START = b"===== test session starts =====\ncollected 3 items\n"
JSON_OK = b'{"type":"result","subtype":"success","is_error":false}\n'

NOT_PASS = {
    "command": [
        b"Found 1 error.\n",
        b"1 passed, 1 error\n",
        b"50%\rerror: build failed\n",
        b"\x1b[31mFAILED\x1b[0m tests/x.py\n",
        b"BUILD FAILED\n",
        b"Build failed\n",
        b"[ERROR] no such module\n",
        b"sh: 1: ruff: command not found\n",
        b"Segmentation fault\n",
        b"x" * 300_000 + b"\rerror: hidden past the line limit\n",
        b"Errors: 3\n",
        b"a.c:3:5: error: x\n",
    ],
    "pytest": [
        b"===== 3 skipped in 1.00s =====\n",
        b"===== 1 passed, 1 error in 1.00s =====\n",
        b"===== 1 failed in 1.00s =====\n" + OK,
        OK + START,  # a later run never finished
        START + b"3 passed in 1.00s\n",  # printed by a test, not the result line
        START + b"a.py::test_x FAILED [ 50%]\n" + OK,
        b"50%\rINTERNALERROR> boom\n" + OK,
        START + b"a.py::test_x[\rerror: boom] PASSED [ 50%]\n" + OK,
        b"!!!!! _pytest.outcomes.Exit: stop !!!!!\n" + OK,
        OK + b"make: *** [test] Error 1\n",
    ],
    "lint": [
        b"[*] 1 fixable with the `--fix` option.\n",
        b"No fixes available\n",
        b"error: Failed to parse a.py\nAll checks passed!\n",
        b"All checks passed!\nTraceback (most recent call last):\n",
        b"All checks passed!\n50%\rFound 2 errors.\n",
        b"Found 3 errors (1 fixed, 2 remaining).\n",
        b"Success: no issues found\rerror: boom\n",
    ],
    "diff": [b"diff --git a/a b/a\nfatal: bad revision 'x'\n"],
    "review": [
        b"Verdict: issues\nF1.1 at=a.py:1 the report quotes `verdict: pass`\n",
        b"Verdict: fail\nVerdict: pass\n",
        b"Verdict: pass\n## Verdict\n\n**FAIL**\n",
        b"Verdict: pass\nVerdict: not compliant\n",
        b"Verdict: compliant\nF1.1 sev=blocking at=a.py:1 x\n",
        b"Verdict: pass|needs work\n",
        b"Verdict: passable\n",
        b"Verdict: pass with reservations\n",
        b"the finding quotes `verdict: pass`\n",
        b"## Verdict (FAIL)\npass\n",
        b"Verdict: fail (no issues)\n",
    ],
    "transcript": [
        b"result: refused\n",
        b"result: blocked\n",
        b"result: 3 failed\n",
        b"result: maybe\n",
        b"**Result:** FAIL\nresult: pass\n",
        b"result: pass\nthen the run went on\n",
        b"result: refused\n" + JSON_OK,
        JSON_OK + b'{"type":"assistant"}\n',
        b'{"type":"result","subtype":"error_max_turns","is_error":false}\n',
        b'{"type":"result","is_error":false,"subtype":"cancelled"}\n',
        b'{"type":"result","is_error":true,"x":{"is_error":false}}\n',
        b'{"type":"result","is_error":false',  # cut
        JSON_OK + b"Traceback (most recent call last):\n",
        JSON_OK + b"error: boom\n",
        JSON_OK + b"50%\rBUILD FAILED\n",
    ],
}


@pytest.mark.parametrize(
    "kind, data", [(kind, data) for kind, all_ in NOT_PASS.items() for data in all_]
)
def test_is_not_a_pass(capture, kind, data):
    assert capture(kind, data).header["result"] in ("fail", "error")


@pytest.mark.parametrize(
    "kind, data",
    [
        ("command", b"collected\n0 errors, 0 failed\n"),
        ("pytest", b"...\n3 passed in 1.00s\n"),
        ("pytest", START + b"a.py::test_x PASSED [ 50%]\n" + OK),
        ("lint", b"Found 2 errors (2 fixed, 0 remaining).\n"),
        ("lint", b"3 files already formatted\n"),
        ("lint", b"1 file reformatted, 2 files left unchanged\n"),
        ("lint", b"0 errors, 0 warnings, 0 informations \n"),
        ("lint", b"Success: no issues found in 1 source file\n"),
        ("review", b"**Verdict:** PASS\n"),
        ("review", b"## Verdict\ncompliant\n"),
        ("review", b'{"verdict": "pass"}\n'),
        ("transcript", b"turn 1\nresult: success\n"),
        ("transcript", JSON_OK),
        # a literal backslash-r is two characters, not a line break
        ("transcript", JSON_OK.replace(b"}", rb',"result":"a\r\nerror: x"}')),
        ("command", rb"the pattern is \rerror: here" + b"\n"),
        ("pytest", START + b"a.py::test_x[3 failed] PASSED [ 50%]\n" + OK),
        ("review", b"Verdict: PASS (no issues)\n"),
        # text a kind repeats rather than reports
        (
            "diff",
            b"diff --git a/ERROR.md b/ERROR.md\n--- a/ERROR.md\n+++ b/ERROR.md\n"
            b"@@ -0,0 +1 @@\n+error: boom\n",
        ),
        ("transcript", b'{"type":"assistant","text":"3 failed"}\n' + JSON_OK),
        ("review", b"Verdict: pass\nF1.1 sev=minor at=a.py:1 says 3 failed\n"),
    ],
)
def test_a_recognized_success_is_a_pass(capture, kind, data):
    assert capture(kind, data).header["result"] == "pass"


# One passing output per kind; a saved prompt has none.
SAMPLES = {
    "pytest": START + OK,
    "lint": b"All checks passed!\n",
    "command": b"done\n",
    "diff": b"diff --git a/a b/a\n@@ -0,0 +1 @@\n+x\n",
    "review": b"Verdict: pass\n",
    "transcript": JSON_OK,
}
FAILURES = {
    "traceback": b"Traceback (most recent call last):\n",
    "error": b"error: boom\n",
    "after-a-cr": b"50%\rerror: boom\n",
    "coloured": b"\x1b[31mFAILED\x1b[0m a\n",
    "past-the-line-limit": b"x" * 300_000 + b"\rerror: boom\n",
}


def test_every_kind_has_a_passing_sample(capture):
    assert {*SAMPLES, "prompt"} == set(KINDS)
    for kind, data in SAMPLES.items():
        assert capture(kind, data).header["result"] == "pass", kind


@pytest.mark.parametrize("kind", SAMPLES)
@pytest.mark.parametrize("failure", FAILURES)
def test_a_failure_before_or_after_a_success_is_not_a_pass(capture, kind, failure):
    before = FAILURES[failure] + SAMPLES[kind]
    after = SAMPLES[kind] + FAILURES[failure]
    for data in (before, after):
        assert capture(kind, data).header["result"] in ("fail", "error")


def test_a_saved_prompt_never_passes(capture):
    assert capture("prompt", b"sha\n", exit_code=0).header["result"] != "pass"


def test_kept_first_lines_redact_a_key_that_spans_lines(capture):
    body = "MIIEv" + "Q" * 40
    first = [
        ("-----BEGIN " + "PRIVATE KEY-----\n").encode(),
        f"{body}\r\n".encode(),
        ("-----END " + "PRIVATE KEY-----\n").encode(),
        b"argv: make test\n",
    ]
    done = capture("command", b"ok\n", first_lines=first)
    assert body.encode() not in done.text
    assert done.header["first_lines"] == ["[redacted:private-key]"] * 3 + [
        "argv: make test"
    ]
