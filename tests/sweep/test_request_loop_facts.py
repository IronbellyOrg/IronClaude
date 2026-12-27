"""``detail.request_loop``: the facts the sender's proof reads off a sweep row (issue 1264)."""

from __future__ import annotations

import json
import os
from dataclasses import replace
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

from superclaude.cli.coord_watch.observation import _retry_of
from superclaude.cli.sweep import contract, probes, report
from superclaude.cli.sweep.classify import classify_all
from superclaude.cli.sweep.models import SourceCoverage

from .test_classify import (  # noqa: F401  (path_b is a fixture, used by name)
    HOUR,
    at,
    by_id,
    entry,
    make_ctx,
    pane_row,
    path_b,
    sweep_input,
    tail,
)
from .test_module_stages import world  # noqa: F401  (world is a fixture)

T0 = datetime(2026, 11, 8, 11, 0, tzinfo=timezone.utc)
NOW = at(12)


def _iso(value: datetime) -> str:
    return value.strftime("%Y-%m-%dT%H:%M:%S.000Z")


def _record(kind: str, at_s: float, **extra) -> dict:
    stamp = _iso(T0 + timedelta(seconds=at_s))
    return {"type": kind, "sessionId": "s1", "timestamp": stamp, **extra}


def request(at_s: float) -> dict:
    return _record("api-request", at_s)


def reply(at_s: float, model: str = "claude-opus-5-6", **extra) -> dict:
    return _record("assistant", at_s, message={"model": model}, **extra)


def _tail(records: list[dict], complete: bool = True):
    data = "\n".join(json.dumps(r) for r in records).encode()
    return probes._tail_from_bytes(Path("/logs/s1.jsonl"), data, complete, T0)


def _facts(result, row_id: str) -> dict:
    return report._row_detail(by_id(result)[row_id], {})["request_loop"]


@pytest.mark.usefixtures("path_b")
def test_a_worker_row_and_rows_with_one_and_no_terminal_record():
    worker = tail("s-worker", at(11))
    one = tail("s-one", at(11))
    none = tail("s-none", at(11))
    two = tail("s-two", at(11))
    result = classify_all(
        sweep_input(
            NOW,
            orca_rows=[pane_row("D1", at(10))],
            transcripts=[worker, one, none, two],
            tab_map=[
                entry("s-worker", handle="term_w"),
                entry("s-one", pane="p1", handle="term_1"),
                entry("s-two", pane="p2", handle="term_2b"),
                entry("s-two", pane="p3", handle="term_2a"),
            ],
        ),
        make_ctx(NOW),
    )
    got = {
        row: _facts(result, row)
        for row in (
            "orca:D1",
            "transcript:s-one",
            "transcript:s-none",
            "transcript:s-two",
        )
    }
    assert [
        (f["session_id"], f["log_path"], f["terminals"], f["kind"])
        for f in got.values()
    ] == [
        ("s-worker", str(worker.path), ["term_w"], "worker"),
        ("s-one", str(one.path), ["term_1"], "unknown"),
        ("s-none", str(none.path), [], "unknown"),
        ("s-two", str(two.path), ["term_2a", "term_2b"], "unknown"),
    ]


@pytest.mark.usefixtures("path_b")
def test_a_row_without_a_log_has_empty_facts():
    result = classify_all(
        sweep_input(NOW, orca_rows=[pane_row("D1", at(10))]), make_ctx(NOW)
    )
    assert _facts(result, "orca:D1") == {
        "session_id": None,
        "log_path": None,
        "terminals": [],
        "kind": "worker",
        "log_complete": None,
        "first_request_at": None,
        "newest_request_at": None,
        "last_reply_at": None,
        "helper_newest_write_at": None,
        "helpers_complete": False,
        "replaced": None,
    }


def test_log_complete_needs_the_first_byte_or_a_turn_before_the_run():
    requests = [request(100), request(400)]
    assert _tail(requests, complete=True).log_complete is True
    assert _tail([_record("user", 0), *requests], complete=False).log_complete is True
    assert _tail(requests, complete=False).log_complete is False
    side = _record("assistant", 0, isSidechain=True, message={"model": "m"})
    assert _tail([side, *requests], complete=False).log_complete is False
    assert _tail([request(100)], complete=True).log_complete is True


def test_a_log_that_could_not_be_read_is_not_complete(tmp_path):
    missing = probes._transcript(tmp_path / "gone.jsonl", tmp_path)[0]
    assert (missing.readable, missing.log_complete) == (False, None)


def test_a_log_that_changes_under_both_reads_is_not_complete(tmp_path, monkeypatch):
    path = tmp_path / "s1.jsonl"
    path.write_text(json.dumps(_record("user", 0)) + "\n")

    def changed(*args):
        raise probes.ReadFailed("changed while reading")

    monkeypatch.setattr(probes, "_stable", changed)
    read, reason = probes._transcript(path, tmp_path)
    assert (reason, read.log_complete) == ("changed while reading", False)


def test_the_last_reply_is_a_models_own_and_a_later_run_does_not_move_it():
    answered = [reply(10), request(100), request(400)]
    assert _tail(answered).model_reply_ts == T0 + timedelta(seconds=10)
    notice = [_record("user", 0), reply(20, model="<synthetic>")]
    assert _tail(notice).model_reply_ts is None
    assert _tail([reply(10), reply(20, isSidechain=True)]).model_reply_ts == (
        T0 + timedelta(seconds=10)
    )


def _helpers(log: Path, count: int) -> None:
    folder = log.parent / log.stem / "subagents"
    folder.mkdir(parents=True)
    for n in range(count):
        path = folder / f"agent-{n}.jsonl"
        path.write_text("{}\n")
        os.utime(path, (T0.timestamp() + n, T0.timestamp() + n))


def test_twenty_one_helper_logs_are_a_complete_listing(tmp_path):
    log = tmp_path / "s1.jsonl"
    _helpers(log, 21)
    since = T0 - timedelta(hours=1)
    for read in (True, False):
        _, unread, unlisted, newest = probes._helper_request_runs(
            log, tmp_path, since, None, read=read
        )
        assert (unlisted, newest) == (False, T0 + timedelta(seconds=20))
    assert unread == 21


def test_a_failed_listing_is_not_complete(tmp_path, monkeypatch):
    monkeypatch.setattr(probes, "_helper_run_logs", lambda *a: None)
    got = probes._helper_request_runs(tmp_path / "s1.jsonl", tmp_path, T0, None)
    assert got == ((), 0, True, None)


@pytest.mark.parametrize("listing_fails", [False, True])
def test_rows_built_from_log_files_carry_the_facts(world, monkeypatch, listing_fails):  # noqa: F811
    stamp = world.now - timedelta(seconds=2000)
    records = [
        {"type": "user", "sessionId": "s-file", "timestamp": _iso(stamp)},
        {
            "type": "assistant",
            "sessionId": "s-file",
            "timestamp": _iso(stamp + timedelta(seconds=5)),
            "message": {"model": "claude-opus-5-6"},
        },
        {
            "type": "api-request",
            "sessionId": "s-file",
            "timestamp": _iso(stamp + timedelta(seconds=10)),
        },
    ]
    raw = "".join(json.dumps(r) + "\n" for r in records).encode()
    log = world.sweep_root.transcript(session_id="s-file", raw=raw)
    _helpers(log, 21)
    if listing_fails:
        monkeypatch.setattr(probes, "_helper_run_logs", lambda *a: None)
    since = world.now - timedelta(days=400)

    def rows(budget=None) -> list[dict]:
        tails = probes._read_transcripts((world.root,), [], budget, since)
        result = classify_all(
            sweep_input(world.now, transcripts=list(tails)), make_ctx(world.now)
        )
        return [report._row_detail(c, {})["request_loop"] for c in result.rows]

    (got,) = rows()
    assert got["log_complete"] is True
    assert got["helpers_complete"] is not listing_fails
    assert got["helper_newest_write_at"] == (
        None if listing_fails else (T0 + timedelta(seconds=20)).isoformat()
    )
    assert got["last_reply_at"] == (stamp + timedelta(seconds=5)).isoformat()
    assert got["first_request_at"] == (stamp + timedelta(seconds=10)).isoformat()

    class Spent:
        def spent(self):
            return True

        def budget_reason(self):
            return "time budget spent"

    assert rows(Spent()) == []  # out of time: the log is skipped, so no row


@pytest.mark.usefixtures("path_b")
def test_a_newer_request_changes_no_watched_value():
    """Two scans 300 s apart of one hung session: only the sender's own field moves."""

    def scan(last_s: int):
        records = [_record("user", 0)]
        records += [request(at_s) for at_s in range(100, last_s + 1, 300)]
        log = replace(_tail(records), session_id="s1")
        now = T0 + timedelta(seconds=last_s + 60)
        ctx = make_ctx(now, window=6 * HOUR)
        result = classify_all(sweep_input(now, transcripts=[log]), ctx)
        return (
            report._row_detail(by_id(result)["transcript:s1"], {}),
            contract.fingerprint(report.to_json(result, ctx, "")),
        )

    (first, print_one), (second, print_two) = scan(1000), scan(1300)
    retry = (first["dimensions"]["retry"], second["dimensions"]["retry"])
    assert retry == ("hung", "hung")
    assert print_one == print_two
    assert first["request_loop"] != second["request_loop"]
    assert first["dimensions"] == second["dimensions"]
    assert _retry_of(first["dimensions"]) == _retry_of(second["dimensions"])
    watched = (*contract.WATCH_CONSUMED_FIELDS, *contract.QUIET_FINGERPRINT_FIELDS)
    assert not [p for p in watched if "request_loop" in p]


@pytest.mark.usefixtures("path_b")
def test_every_sender_path_is_in_the_row_detail():
    result = classify_all(
        sweep_input(NOW, transcripts=[tail("s1", at(11))]), make_ctx(NOW)
    )
    facts = _facts(result, "transcript:s1")
    assert [p.rsplit(".", 1)[1] for p in contract.UNSTICK_CONSUMED_FIELDS] == list(
        facts
    )


@pytest.mark.usefixtures("path_b")
def test_a_replaced_attempt_is_published_as_replaced():
    """P6: a later attempt of the same Task, or a retry link, marks the older one."""
    old = pane_row("D1", at(9), task_id="t1")
    later = pane_row("D2", at(10), task_id="t1", join="p9")
    linked = pane_row("D3", at(8), task_id="t3", join="p8")
    retry = pane_row("D4", at(11), task_id="t4", join="p7", retry_of_dispatch="D3")
    unshown = pane_row("D5", None, join="p6")

    def replaced_of(rows: list) -> dict:
        result = classify_all(sweep_input(NOW, orca_rows=rows), make_ctx(NOW))
        return {
            o.dispatch: _facts(result, f"orca:{o.dispatch}")["replaced"] for o in rows
        }

    read = [old, later, linked, retry]
    assert replaced_of(read) == {"D1": True, "D2": False, "D3": True, "D4": False}
    # an unread attempt of another Task changes nothing
    other = pane_row("D5", None, join="p6", task_id="t9")
    assert replaced_of([*read, other])["D2"] is False
    # an unread attempt of the same Task: which one is newer is not known
    assert replaced_of([*read, replace(other, task_id="t4")])["D4"] is None
    # an attempt with no Task id at all: "not replaced" can no longer be claimed
    assert replaced_of([*read, unshown])["D2"] is None


@pytest.mark.usefixtures("path_b")
def test_a_log_row_is_unsure_only_for_an_unread_attempt_at_its_terminal():
    log = tail("s-one", at(11))

    def replaced_of(*rows) -> object:
        inp = sweep_input(
            NOW,
            transcripts=[log],
            tab_map=[entry("s-one", handle="term_1")],
            orca_rows=list(rows),
        )
        return _facts(classify_all(inp, make_ctx(NOW)), "transcript:s-one")["replaced"]

    unread = pane_row("D9", None, join="p9", task_id="t9", listed_terminal="term_9")
    assert replaced_of() is False
    assert replaced_of(unread) is False
    assert replaced_of(replace(unread, listed_terminal="term_1")) is None
    assert replaced_of(replace(unread, task_id=None)) is None


def test_partly_read_terminal_records_publish_no_terminal():
    inp = sweep_input(
        NOW,
        transcripts=[tail("s-one", at(11))],
        tab_map=[entry("s-one", handle="term_1")],
        sources=(SourceCoverage("ccsession orca-tabs", "unscanned", None, "bad file"),),
    )
    result = classify_all(inp, make_ctx(NOW))
    assert _facts(result, "transcript:s-one")["terminals"] == []


def test_a_reply_that_holds_a_line_separator_still_counts():
    """A raw U+2028 cuts a record into pieces; the whole record is still the reply."""
    said = reply(20)
    said["message"]["content"] = "one\u2028two"
    line = json.dumps(said, ensure_ascii=False).encode()
    assert "\u2028".encode() in line
    data = json.dumps(_record("user", 0)).encode() + b"\n" + line
    read = probes._tail_from_bytes(Path("/logs/s1.jsonl"), data, True, T0)
    assert read.model_reply_ts == T0 + timedelta(seconds=20)
