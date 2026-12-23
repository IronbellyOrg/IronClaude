"""The diff summary: the whole diff, or its stat block and hunk headers."""

from __future__ import annotations


def diff(added: int) -> bytes:
    head = [
        b" a.py | 10 +++++",
        b" 1 file changed, 10 insertions(+)",
        b"",
        b"diff --git a/a.py b/a.py",
        b"--- a/a.py",
        b"+++ b/a.py",
        b"@@ -1,0 +1,%d @@" % added,
    ]
    return b"\n".join(head + [b"+line %d" % i for i in range(added)]) + b"\n"


def test_small_diff_is_kept_whole(capture):
    data = diff(20)
    done = capture("diff", data)
    assert done.kept == data.split(b"\n")[:-1]
    assert (done.header["result"], done.header["truncated"]) == ("pass", False)


def test_large_diff_keeps_the_stat_block_and_hunk_headers(capture):
    done = capture("diff", diff(5000))
    assert done.header["truncated"]
    assert done.kept == [
        b" a.py | 10 +++++",
        b" 1 file changed, 10 insertions(+)",
        b"",
        b"diff --git a/a.py b/a.py",
        b"@@ -1,0 +1,5000 @@",
    ]
    assert f"@@ cut {done.header['of'] - 5} lines; see raw".encode() in done.text


def test_empty_diff_passes_and_other_output_does_not(capture):
    assert capture("diff", b"").header["result"] == "pass"
    assert capture("diff", b"bad revision\n").header["result"] == "error"
