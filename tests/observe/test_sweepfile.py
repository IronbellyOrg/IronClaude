"""Tests of the sweep-file reader (issue 706, Task 10, T10.AC1 to AC9)."""

from __future__ import annotations

import ast
import errno
import json
import os
from datetime import datetime, timezone
from pathlib import Path

import pytest

import superclaude.cli.observe.sweepfile as sweepfile
from superclaude.cli.observe.sweepfile import (
    ABSENT,
    LATEST_NAME,
    NOT_CONFIGURED,
    OK,
    SWEEP_FILE_FACTOR,
    SWEEP_FILE_MAX_BYTES,
    UNAVAILABLE,
    SweepRead,
    SweepRowFacts,
    read_sweep,
)

NAME = "latest.json"  # the one file the reader opens (the sweep rewrites it in place)
END_ISO = "2026-12-03T12:00:05Z"
END_EPOCH = datetime(2026, 12, 3, 12, 0, 5, tzinfo=timezone.utc).timestamp()
MARKER = "ASK-MARKER-9f3a"
ESC = "\x1b[31m"
OSC = "\x1b]0;title\x07"


def orca_row(i: int, **over) -> dict:
    row = {
        "row_id": f"orca:disp_{i:04d}",
        "class": "working",
        "waiting_kind": None,
        "rule": "R3",
        "evidence": f"worker {i} active, last output 30s ago",
        "notes": [],
        "policy": "leave-running",
        "person_started": False,
        "safe_to_close": {
            "terminal": False,
            "worktree": False,
            "reason": "the worker is still running",
        },
        "detail": {
            "worktree_path": f"/home/coder/workspaces/worktrees/IronClaude/issue-{i}",
            "branch": f"ironbelly/issue-{i}-words",
            "origin_repo": "ironbellyorg/ironclaude",
            "links": {
                "issue": {
                    "number": i,
                    "url": f"https://github.com/IronbellyOrg/IronClaude/issues/{i}",
                    "basis": "branch name",
                },
                "pull_request": None,
            },
            "dimensions": {
                "lifecycle": "running",
                "health": "ok",
                "result": "none",
                "freshness": "fresh",
            },
            "summary": f"working: worker {i} active, last output 30s ago",
            "source": {"summary": "derived"},
        },
    }
    row.update(over)
    return row


def person_row(i: int) -> dict:
    row = orca_row(i, row_id=f"transcript:{i:08x}-aaaa-bbbb-cccc-dddddddddddd")
    row["person_started"] = True
    return row


def doc(rows=None, **over) -> dict:
    out = {
        "schema_version": 1,
        "observed_at": "2026-12-03T12:00:06Z",
        "collected": {"start": "2026-12-03T12:00:00Z", "end": END_ISO},
        "scope": {"runs": ["run_a", "run_b"], "root": "/repo", "worktrees": 2},
        "rows": [orca_row(1), orca_row(2)] if rows is None else rows,
        "asks": [],
        "summary": {"bound_reached": 0, "total_is_lower_bound": False},
        "safety_net": {
            "last_scan_at": "2026-12-03T11:59:00Z",
            "limit_seconds": 600,
            "lapsed": False,
        },
        "report_path": "/repo/.dev/sweeps/20261203-120000-sweep.md",
    }
    out.update(over)
    return out


@pytest.fixture(autouse=True)
def _no_parse_retry_wait(monkeypatch):
    """A read that does not parse is repeated once after a wait; the tests need not wait."""
    monkeypatch.setattr(sweepfile, "PARSE_RETRY_DELAY_S", 0)


def put(folder: Path, name: str, content, mtime_ns: int | None = None) -> Path:
    path = folder / name
    path.write_bytes(
        content if isinstance(content, bytes) else json.dumps(content).encode()
    )
    if mtime_ns is not None:
        os.utime(path, ns=(mtime_ns, mtime_ns))
    return path


def reasons(read: SweepRead) -> tuple[str, str | None]:
    return read.state, read.reason


# -- AC1: states and reasons ---------------------------------------------------------------


def test_absent_folder(tmp_path):
    assert reasons(read_sweep(tmp_path / "nope")) == (ABSENT, "no-file")


def test_empty_folder(tmp_path):
    assert reasons(read_sweep(tmp_path)) == (ABSENT, "no-file")


def test_folder_given_is_a_file(tmp_path):
    f = tmp_path / "plain"
    f.write_text("x")
    # the read goes through the file ("plain/latest.json"), which fails with ENOTDIR
    assert reasons(read_sweep(f)) == (UNAVAILABLE, "unreadable")


def test_only_latest_json_is_read_and_timestamped_reports_are_ignored(tmp_path):
    t = 1_700_000_000_000_000_000
    put(tmp_path, "20261203-120000-sweep.json", doc(report_path="old"), t)
    put(tmp_path, "20261203-120000-sweep-2.json", doc(report_path="old2"), t)
    assert reasons(read_sweep(tmp_path)) == (ABSENT, "no-file")  # no latest.json yet
    put(tmp_path, NAME, doc(report_path="current"), t - 5)  # older mtime, still the one
    got = read_sweep(tmp_path)
    assert got.state == OK and got.report_path == "current"
    assert got.file_name == "latest.json"


def test_the_ask_coverage_key_of_issue_757_is_accepted_and_ignored(tmp_path):
    coverage = {
        "complete": False,
        "unknown_rows": ["transcript:S9"],
        "unscanned_sources": [],
    }
    put(tmp_path, NAME, doc(ask_coverage=coverage))
    got = read_sweep(tmp_path)
    assert got.state == OK and got.sweep_rows == 2


def test_the_reader_never_scans_the_folder(tmp_path, monkeypatch):
    for i in range(10_000):  # far above the old 5000-entry bound
        (tmp_path / f"20261203-{i:06d}-sweep.md").write_text("x")
    put(tmp_path, NAME, doc(report_path="current"))

    def scanned(*_a, **_k):
        raise AssertionError("the reader must not list the folder")

    monkeypatch.setattr(sweepfile.os, "scandir", scanned)
    monkeypatch.setattr(sweepfile.os, "listdir", scanned)
    got = read_sweep(tmp_path)
    assert got.state == OK and got.report_path == "current"


def test_latest_name_is_the_name_the_sweep_writes():
    from superclaude.cli.sweep import commands as sweep_commands

    assert LATEST_NAME == sweep_commands.LATEST_NAME == "latest.json"


def test_tmp_file_is_ignored(tmp_path):
    put(tmp_path, ".20261203-120000-sweep.json.tmp", doc())
    put(tmp_path, ".latest.json.1.2.tmp", doc())
    put(tmp_path, "20261203-120000-sweep.md", b"# report")
    assert reasons(read_sweep(tmp_path)) == (ABSENT, "no-file")


def test_symlink_is_not_read(tmp_path):
    target = tmp_path / "elsewhere.json"
    target.write_text(json.dumps(doc()))
    folder = tmp_path / "sweeps"
    folder.mkdir()
    (folder / NAME).symlink_to(target)
    # O_NOFOLLOW refuses the link (ELOOP); this is also the symlink-swapped-in case
    assert reasons(read_sweep(folder)) == (UNAVAILABLE, "not-regular")


def test_directory_named_latest_json_is_not_read(tmp_path):
    (tmp_path / NAME).mkdir()
    assert reasons(read_sweep(tmp_path)) == (UNAVAILABLE, "not-regular")


def test_opened_descriptor_must_be_regular(tmp_path, monkeypatch):
    put(tmp_path, NAME, doc())
    monkeypatch.setattr(sweepfile.stat, "S_ISREG", lambda _mode: False)
    assert reasons(read_sweep(tmp_path)) == (UNAVAILABLE, "not-regular")


def test_open_flags(tmp_path, monkeypatch):
    put(tmp_path, NAME, doc())
    seen = []
    real = os.open
    monkeypatch.setattr(
        sweepfile.os, "open", lambda p, fl, *a: (seen.append(fl), real(p, fl, *a))[1]
    )
    assert read_sweep(tmp_path).state == OK
    assert seen == [os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK | os.O_CLOEXEC]


def test_fifo_without_a_writer_does_not_block(tmp_path):
    import threading

    os.mkfifo(tmp_path / NAME)
    out = []
    worker = threading.Thread(
        target=lambda: out.append(reasons(read_sweep(tmp_path))), daemon=True
    )
    worker.start()
    worker.join(5)
    assert not worker.is_alive(), "reading a FIFO named latest.json blocked"
    assert out == [(UNAVAILABLE, "not-regular")]


def test_oversize_file(tmp_path, monkeypatch):
    monkeypatch.setattr(sweepfile, "SWEEP_FILE_MAX_BYTES", 100)
    put(tmp_path, NAME, b" " * 101)
    assert reasons(read_sweep(tmp_path)) == (UNAVAILABLE, "too-large")
    put(
        tmp_path, NAME, b" " * 100
    )  # exactly the limit is read (and then fails to parse)
    assert reasons(read_sweep(tmp_path)) == (UNAVAILABLE, "parse")


def test_read_never_goes_past_the_limit_plus_one(tmp_path, monkeypatch):
    monkeypatch.setattr(sweepfile, "SWEEP_FILE_MAX_BYTES", 100)
    put(tmp_path, NAME, b"x" * 1000)
    asked = []
    real = os.read
    monkeypatch.setattr(
        sweepfile.os, "read", lambda fd, n: (asked.append(n), real(fd, n))[1]
    )
    read_sweep(tmp_path)
    assert sum(asked) <= 101


def test_file_unreadable(tmp_path, monkeypatch):
    put(tmp_path, NAME, doc())

    def boom(*_a, **_k):
        raise PermissionError

    monkeypatch.setattr(sweepfile.os, "open", boom)
    assert reasons(read_sweep(tmp_path)) == (UNAVAILABLE, "unreadable")


def test_a_file_the_sweep_holds_locked_is_busy_after_the_wait(tmp_path, monkeypatch):
    import fcntl

    path = put(tmp_path, NAME, doc())
    monkeypatch.setattr(sweepfile, "LOCK_WAIT_S", 0.1)
    holder = os.open(path, os.O_RDWR)
    fcntl.flock(holder, fcntl.LOCK_EX)  # what the sweep holds while it rewrites
    try:
        assert reasons(read_sweep(tmp_path)) == (UNAVAILABLE, "busy")
    finally:
        os.close(holder)
    assert read_sweep(tmp_path).state == OK  # the lock is gone, the file reads again


def test_a_read_waits_for_a_short_lock_and_then_reads_the_whole_file(tmp_path):
    import fcntl
    import threading
    import time

    path = put(tmp_path, NAME, doc(report_path="current"))
    holder = os.open(path, os.O_RDWR)
    fcntl.flock(holder, fcntl.LOCK_EX)

    def release():
        time.sleep(0.15)
        os.close(holder)

    threading.Thread(target=release).start()

    got = read_sweep(tmp_path)

    assert got.state == OK and got.report_path == "current"


def test_a_read_that_does_not_parse_is_repeated_once(tmp_path, monkeypatch):
    good = json.dumps(doc(report_path="whole")).encode()
    answers = iter([(good[:40], None), (good, None)])
    monkeypatch.setattr(sweepfile, "_read_bytes", lambda _path: next(answers))

    got = read_sweep(tmp_path)

    assert got.state == OK and got.report_path == "whole"


def test_a_read_that_still_does_not_parse_is_reported_after_exactly_one_repeat(
    tmp_path, monkeypatch
):
    calls = []

    def torn(_path):
        calls.append(1)
        return b"{not json", None

    monkeypatch.setattr(sweepfile, "_read_bytes", torn)

    assert reasons(read_sweep(tmp_path)) == (UNAVAILABLE, "parse")
    assert len(calls) == 2


def test_readers_never_accept_a_half_rewritten_file(tmp_path):
    """The real writer rewrites latest.json in place, short and long, while readers read it."""
    import threading

    from superclaude.cli.sweep import commands as sweep_commands

    small = json.dumps(doc(rows=[orca_row(1)])) + "\n"
    large = json.dumps(doc(rows=[orca_row(i) for i in range(1, 60)])) + "\n"
    put(tmp_path, NAME, small.encode())
    done = threading.Event()
    seen: list[tuple[str, str | None, int]] = []
    writes: list[str | None] = []  # what each write returned

    def writer():
        try:
            for i in range(60):
                writes.append(
                    sweep_commands._publish_latest(
                        large if i % 2 == 0 else small, tmp_path
                    )
                )
        finally:
            done.set()

    def reader():
        while not done.is_set():
            got = read_sweep(tmp_path)
            seen.append((got.state, got.reason, got.sweep_rows))

    threads = [threading.Thread(target=reader) for _ in range(3)]
    threads.append(threading.Thread(target=writer))
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join(60)

    # readers that hold the file past the writer's lock wait make it skip that write (issue 1699)
    assert set(writes) <= {None, f"{sweep_commands.LATEST_NAME} is locked"}
    assert None in writes, "no write succeeded"
    assert seen, "the readers never ran"
    # Every read is a whole old or whole new document: never a parse failure, never a mix. A
    # reader that did not get the lock in time says "busy", which is a refusal and not a read.
    reads = [s for s in seen if s[:2] != (UNAVAILABLE, "busy")]
    assert reads, "every reader was busy"
    assert [s for s in reads if s[0] != OK] == []
    assert {rows for _, _, rows in reads} <= {1, 59}


def test_malformed_json(tmp_path):
    put(tmp_path, NAME, b"{not json")
    assert reasons(read_sweep(tmp_path)) == (UNAVAILABLE, "parse")
    put(tmp_path, NAME, b"\xff\xfe\x00")
    assert reasons(read_sweep(tmp_path)) == (UNAVAILABLE, "parse")
    put(tmp_path, NAME, b'{"schema_version": NaN}')
    assert reasons(read_sweep(tmp_path)) == (UNAVAILABLE, "parse")
    put(tmp_path, NAME, b"[" * 100000)
    assert reasons(read_sweep(tmp_path)) == (UNAVAILABLE, "parse")


def test_duplicate_keys(tmp_path):
    good = json.dumps(doc())
    put(
        tmp_path,
        NAME,
        ('{"schema_version": 1, "schema_version": 1, ' + good[1:]).encode(),
    )
    assert reasons(read_sweep(tmp_path)) == (UNAVAILABLE, "duplicate-key")
    nested = good.replace('"lapsed": false', '"lapsed": false, "lapsed": true')
    put(tmp_path, NAME, nested.encode())
    assert reasons(read_sweep(tmp_path)) == (UNAVAILABLE, "duplicate-key")


@pytest.mark.parametrize(
    "bad",
    [
        {"schema_version": 2},
        {"schema_version": "1"},
        {"schema_version": True},
        {"schema_version": 1.0 + 0.5},
        {"rows": "orca:disp"},
        {"rows": {"a": 1}},
        {"collected": None},
        {"collected": "2026"},
        {"scope": ["run_a"]},
        {"scope": 3},
        {"observed_at": 5},
        {"observed_at": None},
    ],
)
def test_schema_type_errors(tmp_path, bad):
    put(tmp_path, NAME, doc(**bad))
    assert reasons(read_sweep(tmp_path)) == (UNAVAILABLE, "schema")


@pytest.mark.parametrize(
    "key", ["schema_version", "observed_at", "collected", "scope", "rows"]
)
def test_missing_required_key(tmp_path, key):
    d = doc()
    del d[key]
    put(tmp_path, NAME, d)
    assert reasons(read_sweep(tmp_path)) == (UNAVAILABLE, "schema")


def test_top_level_not_an_object(tmp_path):
    put(tmp_path, NAME, b"[1, 2]")
    assert reasons(read_sweep(tmp_path)) == (UNAVAILABLE, "schema")


def test_reason_never_quotes_the_file(tmp_path):
    put(tmp_path, NAME, ('{"schema_version": 1, "' + MARKER + '": ').encode())
    got = read_sweep(tmp_path)
    assert got.state == UNAVAILABLE
    assert MARKER not in repr(got)


# -- AC2: asks are dropped ------------------------------------------------------------------


def test_asks_never_held(tmp_path):
    asks = [
        {
            "ask_id": MARKER,
            "question": MARKER,
            "options": [{"label": MARKER, "description": MARKER}],
            "row_id": "orca:disp_0001",
        }
    ]
    put(tmp_path, NAME, doc(asks=asks))
    got = read_sweep(tmp_path)
    assert got.state == OK
    assert MARKER not in repr(got)
    assert not any(MARKER in str(v) for v in vars(got).values())


# -- AC3: sanitizing ---------------------------------------------------------------------------


def test_strings_are_sanitized(tmp_path):
    row = orca_row(
        1,
        evidence=f"ev{ESC}idence{OSC}",
        policy=f"po{ESC}licy",
        safe_to_close={"terminal": False, "worktree": False, "reason": f"re{OSC}ason"},
    )
    row["detail"]["worktree_path"] = f"/wt{ESC}/path{OSC}"
    row["detail"]["summary"] = f"sum{ESC}mary"
    row["detail"]["branch"] = f"br{ESC}anch"
    put(
        tmp_path,
        NAME,
        doc(
            rows=[row],
            report_path=f"/repo/{ESC}rep{OSC}ort.md",
            scope={"runs": [f"run{ESC}1"], "root": f"/r{OSC}oot"},
        ),
    )
    got = read_sweep(tmp_path)
    facts = got.rows["disp_0001"]
    assert got.report_path == "/repo/report.md"
    assert facts.worktree_path == "/wt/path"
    assert facts.evidence == "evidence"
    assert facts.policy == "policy"
    assert facts.safe_to_close_reason == "reason"
    assert facts.summary == "summary"
    assert facts.branch == "branch"
    assert got.scope_runs == ("run1",) and got.scope_root == "/root"
    blob = repr(got)
    assert "\x1b" not in blob and "\\x1b" not in blob and "\\x07" not in blob


# -- AC4: row accounting ----------------------------------------------------------------------


def test_row_counts(tmp_path):
    rows = [
        orca_row(1),
        person_row(2),
        "text",
        5,
        None,
        {"no": "row_id"},
        {"row_id": 7},
    ]
    put(tmp_path, NAME, doc(rows=rows))
    got = read_sweep(tmp_path)
    assert got.state == OK
    assert got.sweep_rows == 2  # the orca row and the transcript row
    assert got.bad_rows == 5
    assert set(got.rows) == {"disp_0001"}  # the transcript row is not in the join map


def test_repeated_row_id_is_dropped_for_both(tmp_path):
    rows = [orca_row(1), orca_row(2), orca_row(1, evidence="other")]
    put(tmp_path, NAME, doc(rows=rows))
    got = read_sweep(tmp_path)
    assert set(got.rows) == {"disp_0002"}
    assert (got.sweep_rows, got.bad_rows) == (1, 0)


# -- AC5: facts and collected_end ----------------------------------------------------------------


def test_facts_and_collected_end(tmp_path):
    row = orca_row(7)
    row["notes"] = [sweepfile._DUPLICATE_NOTE]
    put(tmp_path, NAME, doc(rows=[row]))
    got = read_sweep(tmp_path)
    assert got.collected_end == END_EPOCH
    assert got.file_name == NAME
    assert got.scope_runs == ("run_a", "run_b") and got.scope_root == "/repo"
    assert got.ask_relay_scan == "2026-12-03T11:59:00Z"
    assert got.ask_relay_lapsed is False
    assert got.cut is False
    assert got.rows["disp_0007"].recommendation is None  # the helper rows carry none
    assert got.rows["disp_0007"] == SweepRowFacts(
        cls="working",
        rule="R3",
        evidence="worker 7 active, last output 30s ago",
        policy="leave-running",
        safe_to_close_reason="the worker is still running",
        lifecycle="running",
        health="ok",
        result="none",
        summary="working: worker 7 active, last output 30s ago",
        worktree_path="/home/coder/workspaces/worktrees/IronClaude/issue-7",
        branch="ironbelly/issue-7-words",
        issue_number=7,
        issue_url="https://github.com/IronbellyOrg/IronClaude/issues/7",
        duplicate_note=sweepfile._DUPLICATE_NOTE,
    )


def test_recommendation_is_kept_sanitized_and_unknown_without_a_string(tmp_path):
    # added only to the rows of this test, not to orca_row: the size test measures a file built
    # from that helper
    with_text = orca_row(1)
    with_text["detail"]["recommendation"] = f"read the {ESC}transcript{OSC} lines"
    without_key = orca_row(2)
    not_a_string = orca_row(3)
    not_a_string["detail"]["recommendation"] = 5
    no_detail = orca_row(4)
    del no_detail["detail"]
    put(tmp_path, NAME, doc(rows=[with_text, without_key, not_a_string, no_detail]))
    got = read_sweep(tmp_path)
    assert got.state == OK and got.bad_rows == 0
    assert got.rows["disp_0001"].recommendation == "read the transcript lines"
    for key in ("disp_0002", "disp_0003", "disp_0004"):
        assert got.rows[key].recommendation is None, key
    assert "\x1b" not in repr(got) and "\\x07" not in repr(got)


def test_the_fixture_sweep_file_carries_a_recommendation():
    folder = Path(sweepfile.__file__).parent / "fixtures" / "sweeps"
    got = read_sweep(folder)
    assert got.state == OK
    assert got.rows["disp_fixture_0001"].recommendation == (
        "read the worker's last transcript lines to confirm it is active"
    )


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("2026-12-03T12:00:05Z", END_EPOCH),
        ("2026-12-03T12:00:05+00:00", END_EPOCH),
        ("2026-12-03T14:00:05+02:00", END_EPOCH),
        ("2026-12-03T12:00:05", END_EPOCH),  # no zone: read as UTC
        ("not a time", None),
        ("", None),
        (None, None),
    ],
)
def test_epoch_reads_the_sweep_time_forms_without_the_python_311_z_support(
    text, expected
):
    # Python 3.10's fromisoformat rejects a trailing "Z"; the sweep writes "Z" (issue 706).
    assert sweepfile._epoch(text) == expected


def test_duplicate_note_text_matches_the_sweep():
    from superclaude.cli.sweep.classify import NOTE_DUPLICATE_DISPATCH

    assert sweepfile._DUPLICATE_NOTE == NOTE_DUPLICATE_DISPATCH


@pytest.mark.parametrize(
    "summary",
    [{"bound_reached": 2}, {"total_is_lower_bound": True}],
)
def test_cut(tmp_path, summary):
    put(tmp_path, NAME, doc(summary=summary))
    assert read_sweep(tmp_path).cut is True


def test_bad_end_text_gives_no_epoch(tmp_path):
    put(tmp_path, NAME, doc(collected={"end": "yesterday"}))
    got = read_sweep(tmp_path)
    assert got.state == OK and got.collected_end is None


def test_read_is_frozen(tmp_path):
    put(tmp_path, NAME, doc())
    got = read_sweep(tmp_path)
    with pytest.raises(Exception):
        got.state = "X"  # type: ignore[misc]
    with pytest.raises(TypeError):
        got.rows["x"] = SweepRowFacts()  # type: ignore[index]


# -- AC6: rows without detail --------------------------------------------------------------------


def test_rows_without_detail_are_unknown_not_bad(tmp_path):
    rows = []
    for i in (1, 2):
        row = orca_row(i)
        del row["detail"]
        rows.append(row)
    put(tmp_path, NAME, doc(rows=rows))
    got = read_sweep(tmp_path)
    assert got.state == OK and got.bad_rows == 0 and got.sweep_rows == 2
    facts = got.rows["disp_0001"]
    assert facts.cls == "working" and facts.policy == "leave-running"
    for name in (
        "lifecycle",
        "health",
        "result",
        "summary",
        "worktree_path",
        "branch",
        "issue_number",
        "issue_url",
        "duplicate_note",
    ):
        assert getattr(facts, name) is None, name


# -- AC7: observed_at ------------------------------------------------------------------------------


def test_observed_at_missing_or_wrong_type(tmp_path):
    d = doc()
    del d["observed_at"]
    put(tmp_path, NAME, d)
    assert reasons(read_sweep(tmp_path)) == (UNAVAILABLE, "schema")
    put(tmp_path, NAME, doc(observed_at=["2026-12-03"]))
    assert reasons(read_sweep(tmp_path)) == (UNAVAILABLE, "schema")


# -- AC8: folder choice -------------------------------------------------------------------------------


def test_no_folder_and_no_search_is_not_configured_even_with_an_ancestor(tmp_path):
    sweeps = tmp_path / ".dev" / "sweeps"
    sweeps.mkdir(parents=True)
    put(sweeps, NAME, doc())
    deep = tmp_path / "a" / "b"
    deep.mkdir(parents=True)
    got = read_sweep(None, auto_search=False, cwd=str(deep))
    assert got.state == NOT_CONFIGURED and got.reason is None
    assert read_sweep(None, auto_search=True, cwd=str(deep)).state == OK


def test_search_finds_nearest_ancestor_and_none_gives_not_configured(tmp_path):
    outer = tmp_path / ".dev" / "sweeps"
    inner = tmp_path / "proj" / ".dev" / "sweeps"
    outer.mkdir(parents=True)
    inner.mkdir(parents=True)
    put(outer, NAME, doc(report_path="outer"))
    put(inner, NAME, doc(report_path="inner"))
    deep = tmp_path / "proj" / "x"
    deep.mkdir()
    assert read_sweep(None, True, str(deep)).report_path == "inner"
    assert sweepfile.find_sweep_dir(None, True, "/proc/self/fdinfo") is None


def test_explicit_folder_wins_over_search(tmp_path):
    sweeps = tmp_path / ".dev" / "sweeps"
    sweeps.mkdir(parents=True)
    put(sweeps, NAME, doc(report_path="auto"))
    mine = tmp_path / "mine"
    mine.mkdir()
    put(mine, NAME, doc(report_path="mine"))
    assert read_sweep(mine, True, str(tmp_path)).report_path == "mine"


# -- size constants -----------------------------------------------------------------------------------


def _largest_cell_fixture() -> bytes:
    """100 sessions over 10 Runs: 60 worker rows with `detail`, 40 person rows with
    `transcript:` ids, 30 open asks with long question text, and the other top-level keys."""
    rows = []
    for i in range(60):
        row = orca_row(i)
        row["evidence"] = "e" * 300
        row["detail"]["summary"] = "s" * 340
        rows.append(row)
    rows += [person_row(i) for i in range(40)]
    asks = [
        {
            "ask_id": f"ask_{i}",
            "kind": "question",
            "row_id": f"orca:disp_{i:04d}",
            "question": "q" * 2000,
            "options": [
                {"label": "yes", "description": "d" * 200},
                {"label": "no", "description": "d" * 200},
            ],
            "record_time": END_ISO,
            "age_seconds": 12,
            "past_limit": False,
            "past_degraded_limit": False,
            "moved_on": False,
            "multi_select": False,
            "alias": None,
            "project_key": "-home-coder-workspaces-IronClaude",
        }
        for i in range(30)
    ]
    runs = [f"run_{i:012x}" for i in range(10)]
    worktrees = [
        {
            "path": f"/home/coder/workspaces/worktrees/IronClaude/issue-{i}",
            "status_read": True,
            "uncommitted": 0,
            "unpushed": 0,
            "dev_tasks_unsaved": False,
            "frozen": False,
            "packages": [],
            "shared_package_ids": [],
            "removable": False,
            "removable_reason": "r" * 100,
            "branch": f"ironbelly/issue-{i}",
            "origin_repo": "ironbellyorg/ironclaude",
        }
        for i in range(60)
    ]
    d = doc(rows=rows, asks=asks, worktrees=worktrees)
    d["scope"] = {"runs": runs, "root": "/repo", "worktrees": 60}
    return json.dumps(d).encode()


def test_file_limit_is_a_stated_multiple_of_the_measured_fixture(tmp_path):
    data = _largest_cell_fixture()
    measured = len(data)
    # Recorded measure of the 100-session, 10-Run fixture with asks and detail on every row:
    # 224,719 bytes. 8 x 224,719 = 1,797,752 <= 2 MiB (2,097,152) = SWEEP_FILE_MAX_BYTES.
    assert abs(measured - 224_719) < 2_000, measured
    assert SWEEP_FILE_MAX_BYTES >= measured * SWEEP_FILE_FACTOR
    assert SWEEP_FILE_FACTOR == 8
    put(tmp_path, NAME, data)
    got = read_sweep(tmp_path)
    assert got.state == OK and got.sweep_rows == 100 and got.bad_rows == 0
    assert len(got.rows) == 60


# -- AC9: no process calls -----------------------------------------------------------------------------

# Every import of `subprocess` and every call of `subprocess.*`, `os.system`, `os.popen` in
# src/superclaude/cli/observe/ when this task was written. The adapter is the one place that
# runs Orca; the sweep-file reader adds nothing.
PROCESS_BASELINE = frozenset(
    {
        "adapter.py:import subprocess",
        "adapter.py:call subprocess.Popen",
    }
)


def _process_uses() -> set[str]:
    folder = Path(sweepfile.__file__).parent
    found: set[str] = set()
    for path in sorted(folder.glob("*.py")):
        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
            if isinstance(node, ast.Import):
                found.update(
                    f"{path.name}:import {a.name}"
                    for a in node.names
                    if a.name.split(".")[0] == "subprocess"
                )
            elif isinstance(node, ast.ImportFrom):
                if (node.module or "").split(".")[0] == "subprocess":
                    names = ",".join(a.name for a in node.names)
                    found.add(f"{path.name}:from {node.module} import {names}")
            elif isinstance(node, ast.Call):
                f = node.func
                if isinstance(f, ast.Attribute) and isinstance(f.value, ast.Name):
                    if f.value.id == "subprocess" or (
                        f.value.id == "os" and f.attr in ("system", "popen")
                    ):
                        found.add(f"{path.name}:call {f.value.id}.{f.attr}")
    return found


def test_no_new_process_use_in_the_observer_package():
    assert _process_uses() == set(PROCESS_BASELINE)


def test_sweepfile_itself_runs_nothing():
    assert not [u for u in _process_uses() if u.startswith("sweepfile.py")]


# --------------------------------------------------------------------------- issue 1173

_PR = {
    "number": 7,
    "url": "https://github.com/ironbellyorg/ironclaude/pull/7",
    "draft": True,
    "title": "a title",
}


def _read_one(pull, **row_over):
    row = orca_row(1, **row_over)
    row["detail"]["links"]["pull_request"] = pull
    data = json.dumps(doc([row])).encode()
    return sweepfile.parse_sweep(data).rows["disp_0001"]


def test_pull_request_waiting_and_retry_values_are_read():
    row = orca_row(1, waiting_kind="a")
    row["detail"]["links"]["pull_request"] = _PR
    row["detail"]["dimensions"]["retry"] = "hung"
    facts = sweepfile.parse_sweep(json.dumps(doc([row])).encode()).rows["disp_0001"]
    assert (facts.pr_number, facts.pr_url, facts.pr_draft, facts.pr_title) == (
        7,
        _PR["url"],
        True,
        "a title",
    )
    assert (facts.waiting_kind, facts.retry) == ("a", "hung")


@pytest.mark.parametrize(
    "pull",
    [
        None,
        "x",
        {"number": True, "url": "http://github.com/a/b/pull/1", "draft": 1, "title": 2},
        {"url": "https://github.com.evil.example/a/b/pull/1"},
        {"url": "https://github.com/a/b/pull/1\n"},
    ],
)
def test_absent_or_wrong_type_pull_request_values_read_none(pull):
    facts = _read_one(pull)
    assert (facts.pr_number, facts.pr_url, facts.pr_draft, facts.pr_title) == (
        None,
        None,
        None,
        None,
    )
    assert facts.retry is None


def test_a_wrong_type_waiting_kind_or_retry_reads_none_and_a_long_title_is_cut():
    row = orca_row(1, waiting_kind=3)
    row["detail"]["dimensions"]["retry"] = ["hung"]
    row["detail"]["links"]["pull_request"] = {**_PR, "title": "t" * 500}
    facts = sweepfile.parse_sweep(json.dumps(doc([row])).encode()).rows["disp_0001"]
    assert (facts.waiting_kind, facts.retry) == (None, None)
    assert facts.pr_title == "t" * 120


@pytest.mark.parametrize("code", [errno.ELOOP, errno.EMLINK])
def test_a_symlink_error_number_reads_as_not_regular(tmp_path, monkeypatch, code):
    def refuse(*_):
        raise OSError(code, "link")

    monkeypatch.setattr(os, "open", refuse)
    assert sweepfile._read_bytes(tmp_path / NAME) == (None, "not-regular")
