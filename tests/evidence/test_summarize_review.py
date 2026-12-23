"""The review summary: the report whole within the cap, else verdict and findings."""

from __future__ import annotations

import pytest


def report(filler: int) -> bytes:
    lines = [b"# Review", b"", b"Verdict: issues", b""]
    for i in range(20):
        lines.append(b"F1.%d at=src/a.py:%d anchor=x: finding %d" % (i, i + 1, i))
        lines += [b"detail line"] * filler
    return b"\n".join(lines) + b"\n"


def test_report_stays_whole_within_the_cap(capture):
    data = report(filler=40)
    done = capture("review", data, exit_code=0)
    assert done.kept == data.split(b"\n")[:-1]
    assert (done.header["result"], done.header["truncated"]) == ("fail", False)


def test_over_the_cap_keeps_the_verdict_and_every_finding(capture):
    done = capture("review", report(filler=200), exit_code=None)
    assert done.header["truncated"] and done.header["result"] == "not-run"
    assert b"Verdict: issues" in done.kept
    assert sum(b"at=src/a.py:" in line for line in done.kept) == 20


def test_over_the_cap_keeps_a_passing_verdict_and_a_blocking_finding(capture):
    closing = [b"F9.1 sev=blocking broken", b"Verdict: pass"]
    data = b"detail line\n" * 2000 + b"\n".join(closing) + b"\n"
    done = capture("review", data)
    assert done.header["truncated"] and done.header["result"] == "fail"
    assert set(closing) <= set(done.kept)


def test_long_findings_go_in_before_the_plain_text(capture):
    findings = [b"F1.%d at=src/a.py:%d " % (i, i + 1) + b"x" * 1500 for i in range(20)]
    lines = [b"Verdict: issues", *[b"detail line"] * 2000, *findings]
    done = capture("review", b"\n".join(lines) + b"\n")
    assert done.header["truncated"]
    assert set(findings) <= set(done.kept)


def test_only_a_stated_passing_verdict_passes(capture):
    assert capture("review", b"Verdict: pass\n").header["result"] == "pass"
    assert capture("review", b"## Verdict\nFAIL\n").header["result"] == "fail"


@pytest.mark.parametrize("where", [b"Makefile:3", b"src/.gitignore:3", b"at=LICENSE:3"])
def test_a_finding_at_a_path_without_an_extension_is_kept(capture, where):
    finding = b"F1.1 sev=minor " + where + b" x"
    lines = [b"Verdict: issues", *[b"detail line"] * 2000, finding]
    lines += [b"detail line"] * 2000
    done = capture("review", b"\n".join(lines) + b"\n")
    assert done.header["truncated"] and finding in done.kept
