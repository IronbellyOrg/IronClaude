"""The pytest summary: what it keeps, when it may say ``pass``, and its memory use."""

from __future__ import annotations

import os
import re
import subprocess
import sys

import pytest

from superclaude.cli.evidence import summarize as module

from .conftest import GUARD


def log(passed=10_000, failures=2, trace=20) -> bytes:
    """A verbose pytest log."""
    total = passed + failures
    out = [
        "============================= test session starts ==============================",
        "platform linux -- Python 3.12.0, pytest-8.0.0, pluggy-1.0.0",
        "rootdir: /repo",
        f"collecting ... collected {total} items",
        "",
    ]
    out += [f"tests/test_a.py::test_ok_{i} PASSED [ 50%]" for i in range(passed)]
    out += [f"tests/test_a.py::test_bad_{i} FAILED [ 99%]" for i in range(failures)]
    if failures:
        out += [
            "",
            "=================================== FAILURES ===================================",
        ]
        for i in range(failures):
            out.append(f"__________________________________ test_bad_{i} __________")
            out += [f"    frame {i}.{n}" for n in range(trace)]
            out.append("E   assert 1 == 2")
        out.append(
            "=========================== short test summary info ============================"
        )
        out += [
            f"FAILED tests/test_a.py::test_bad_{i} - assert 1 == 2"
            for i in range(failures)
        ]
        out.append(f"===== {failures} failed, {passed} passed in 12.34s =====")
    else:
        out.append(f"===== {passed} passed in 12.34s =====")
    return ("\n".join(out) + "\n").encode()


def test_keeps_header_failures_and_result_line(capture):
    done = capture("pytest", log(), exit_code=1)
    assert done.header["result"] == "fail" and done.header["complete"]
    assert not done.header["truncated"]
    assert done.header["kept"] == len(done.kept) < 100
    assert b"collecting ... collected 10002 items" in done.kept
    assert b"E   assert 1 == 2" in done.kept
    assert b"FAILED tests/test_a.py::test_bad_1 - assert 1 == 2" in done.kept
    assert done.kept[-1] == b"===== 2 failed, 10000 passed in 12.34s ====="
    assert not any(b"PASSED" in line for line in done.kept)


def test_a_passing_run_is_a_pass(capture):
    done = capture("pytest", log(passed=3, failures=0))
    assert (done.header["result"], done.header["complete"]) == ("pass", True)


def test_exit_five_is_not_run(capture):
    data = b"collected 0 items\n\n===== no tests ran in 0.01s =====\n"
    done = capture("pytest", data, exit_code=5)
    assert (done.header["result"], done.header["exit_code"]) == ("not-run", 5)
    assert b"===== no tests ran in 0.01s =====" in done.kept


@pytest.mark.parametrize(
    "data, result",
    [
        (log(passed=3, failures=1), "fail"),  # failing output
        (b"something odd happened\n", "error"),  # unrecognized
        (log(passed=50, failures=0)[:900], "error"),  # cut before the result line
        (b"", "error"),
    ],
)
def test_exit_zero_alone_is_never_a_pass(capture, data, result):
    header = capture("pytest", data, exit_code=0).header
    assert header["result"] == result


@pytest.mark.parametrize(
    "data, options",
    [
        (log(passed=3, failures=0), {"complete": False}),
        (log(passed=3, failures=0), {"exit_code": -9}),
        (log(passed=50, failures=0)[:900], {"exit_code": None, "complete": False}),
    ],
)
def test_interrupted_or_incomplete_is_no_launch_success(capture, data, options):
    header = capture("pytest", data, **options).header
    assert (header["result"], header["complete"]) == ("interrupted", False)


def test_unrecognized_diagnostics_are_incomplete(capture):
    header = capture("pytest", b"no idea what happened\n").header
    assert (header["result"], header["complete"]) == ("error", False)


def test_tracebacks_go_first_over_the_cap(capture):
    done = capture("pytest", log(passed=10, failures=50, trace=100), exit_code=1)
    assert done.header["truncated"]
    ids = [line for line in done.kept if line.startswith(b"FAILED ")]
    assert len(ids) == 50
    assert b"===== 50 failed, 10 passed in 12.34s =====" in done.kept
    assert b"\n@@ cut " in done.text
    assert b"failures-elided" not in done.text


def test_failing_ids_past_the_cap_are_counted(capture):
    data = log(passed=0, failures=2000, trace=1)
    done = capture("pytest", data, exit_code=1)
    ids = [line for line in done.kept if line.startswith(b"FAILED ")]
    line = next(
        line for line in done.text.split(b"\n") if line.startswith(b"failures-elided: ")
    )
    assert len(ids) + int(line.split()[1]) == 2000
    assert b"===== 2000 failed, 0 passed in 12.34s =====" in done.kept
    assert done.header["result"] == "fail"


def test_failures_past_the_cap_are_counted_without_a_short_summary(capture):
    lines = log(passed=0, failures=1500, trace=1).split(b"\n")[:-1]
    short = next(i for i, x in enumerate(lines) if b"short test summary" in x)
    lines = lines[:short] + lines[-1:]
    done = capture("pytest", b"\n".join(lines) + b"\n", exit_code=1)
    titles = [n for n, x in enumerate(lines, 1) if x.startswith(b"___")]
    found = re.search(rb"^failures-elided: (\d+) raw: \d+-(\d+)$", done.text, re.M)
    assert sum(x.startswith(b"___") for x in done.kept) + int(found[1]) == 1500
    assert int(found[2]) == titles[-1]


def test_a_coloured_passing_run_is_a_pass(capture):
    data = (
        b"\x1b[1m===== test session starts =====\x1b[0m\n"
        b"\x1b[1mcollecting ... \x1b[0m\x1b[1mcollected 1 item\x1b[0m\n\n"
        b"a.py::test_x \x1b[32mPASSED\x1b[0m\x1b[32m [100%]\x1b[0m\n\n"
        b"\x1b[32m===== \x1b[32m\x1b[1m1 passed\x1b[0m\x1b[32m in 0.01s\x1b[0m"
        b"\x1b[32m =====\x1b[0m\n"
    )
    done = capture("pytest", data)
    assert (done.header["result"], done.header["complete"]) == ("pass", True)


def test_launch_lines_stay_above_the_header(capture):
    first = (b"LC-1 result: works\n", b"argv: make test\n")
    done = capture("pytest", log(passed=3, failures=0), first_lines=first)
    assert done.header["first_lines"] == ["LC-1 result: works", "argv: make test"]


@pytest.mark.parametrize(
    "data, argv",
    [
        (b"===== 1 passed" + b", 1 passed" * 30_000 + b" in 1s =====\n", ("make",)),
        (log(passed=3, failures=0), ("echo", "x" * 300_000)),
    ],
)
def test_outcome_or_header_over_the_cap_is_an_error_summary(capture, data, argv):
    done = capture("pytest", data, argv=argv)
    assert (done.header["result"], done.header["complete"]) == ("error", False)
    assert done.header["truncated"] and not done.kept


def test_limits_equal_the_guard():
    assert (module.LINE_LIMIT, module.BYTE_LIMIT) == (
        GUARD.LINE_LIMIT,
        GUARD.BYTE_LIMIT,
    )


_MEASURE = """
import sys
from superclaude.cli.evidence.summarize import summarize
summarize(sys.argv[1], sys.argv[2], argv=("x",), exit_code=1)
with open("/proc/self/status") as status:
    print(next(line.split()[1] for line in status if line.startswith("VmHWM:")))
"""

SIZE = 50 * 1024 * 1024
SHAPES = {
    "verbose-pytest": ("pytest", b"tests/test_a.py::test_ok PASSED [ 50%]\n"),
    "every-line-fails": ("command", b"ERROR: something failed here\n"),
    "one-line": ("command", b"x"),
    "review": ("review", b"F1 at=a.py:1 a finding\n"),
    "blank-slot": ("prompt", b" " * 63 + b"\n"),
    "lint": ("lint", b"src/superclaude/cli/module.py:120:1: E501 line is too long\n"),
    "diff": ("diff", b"+    value = compute(first_argument, second_argument)  # why\n"),
    "transcript": (
        "transcript",
        b'{"type":"assistant","text":"reading the next file now ok"}\n',
    ),
}
HEADS = {  # above the repeated lines
    "blank-slot": b"sha\nTask brief: x\n",
    "diff": b"diff --git a/a.py b/a.py\n--- a/a.py\n+++ b/a.py\n@@ -0,0 +1 @@\n",
}


@pytest.mark.skipif(not os.path.exists("/proc/self/status"), reason="needs /proc")
@pytest.mark.parametrize("shape", SHAPES)
def test_fifty_megabytes_stay_within_64_mib(tmp_path, shape):
    kind, unit = SHAPES[shape]
    raw = tmp_path / "raw.log"
    with open(raw, "wb") as handle:
        handle.write(HEADS.get(shape, b""))
        block = unit * (65536 // len(unit))
        for _ in range(SIZE // len(block) + 1):
            handle.write(block)
    run = subprocess.run(
        [sys.executable, "-c", _MEASURE, kind, str(raw)],
        capture_output=True,
        text=True,
        check=True,
    )
    peak = int(run.stdout)  # KiB
    print(f"{shape}: peak {peak} KiB")
    assert peak <= 64 * 1024


def test_a_long_session_header_is_kept_up_to_the_collected_line(capture):
    extra = [b"plugin line %d" % i for i in range(60)]
    head, rest = log(passed=3, failures=0).split(b"\n", 1)
    data = b"\n".join([head, *extra, rest])
    done = capture("pytest", data)
    assert set(extra) <= set(done.kept)
    assert b"collecting ... collected 3 items" in done.kept
    assert not any(b"PASSED" in line for line in done.kept)
