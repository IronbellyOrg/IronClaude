"""The current run of ``api-request`` records of a session log and its helper logs (issue 1264).

The hang captures are the ones kept in ``tests/skills/fixtures/api_retry_hang/``.
"""

from __future__ import annotations

import json
import os
from dataclasses import replace
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

from superclaude.cli.sweep import probes, report
from superclaude.cli.sweep.classify import classify_all, hung_helpers, retry_of
from superclaude.cli.sweep.models import (
    CLASSES,
    REQUEST_GAP_MAX_S,
    REQUEST_RUN_AGE_S,
    AskEvidence,
    OrcaObservation,
    RequestRun,
    SessionRow,
)

from .test_classify import (  # noqa: F401  (path_b is a fixture)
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
from .test_module_stages import run_sweep, world  # noqa: F401  (world is a fixture)

CAPTURES = Path(__file__).parents[1] / "skills" / "fixtures" / "api_retry_hang"
T0 = datetime(2026, 12, 25, 5, 0, tzinfo=timezone.utc)


def _record(kind: str, at_s: float | None = 0, **extra) -> dict:
    base: dict = {"type": kind, "sessionId": "s1"}
    if at_s is not None:
        stamp = T0 + timedelta(seconds=at_s)
        base["timestamp"] = stamp.strftime("%Y-%m-%dT%H:%M:%S.000Z")
    return {**base, **extra}


def request(at_s: float | None) -> dict:
    return _record("api-request", at_s)


def _run(records: list[dict], path: Path = Path("s1.jsonl")) -> RequestRun | None:
    data = "\n".join(json.dumps(r) for r in records).encode()
    return probes._tail_from_bytes(path, data, True, T0).request_run


def _capture_run(name: str) -> RequestRun | None:
    path = CAPTURES / name
    return probes._tail_from_bytes(path, path.read_bytes(), True, T0).request_run


def test_the_silent_capture_gives_a_run_of_eight_requests():
    path = CAPTURES / "silent-session.jsonl"
    stamps = [
        probes.parse_time(json.loads(line)["timestamp"])
        for line in path.read_text().splitlines()
        if json.loads(line)["type"] == "api-request"
    ]
    assert _capture_run("silent-session.jsonl") == RequestRun(
        "silent-session.jsonl", stamps[0], stamps[-1], 8
    )


@pytest.mark.parametrize("name", ["error-session.jsonl", "slow-session.jsonl"])
def test_a_capture_whose_last_request_is_followed_by_an_assistant_record_has_no_run(
    name,
):
    assert _capture_run(name) is None


TWO = [request(0), request(300)]


def test_a_reply_empties_the_run():
    reply = _record("assistant", 310, message={"model": "claude-opus-5-6"})
    assert _run([*TWO, reply]) is None


def test_a_synthetic_assistant_notice_empties_the_run():
    notice = _record("assistant", 310, message={"model": "<synthetic>"})
    assert _run([*TWO, notice]) is None


def test_a_tool_result_empties_the_run():
    content = [{"type": "tool_result", "tool_use_id": "toolu_1"}]
    assert _run([*TWO, _record("user", 310, message={"content": content})]) is None


def test_an_interrupt_notice_empties_the_run():
    content = [{"type": "text", "text": "[Request interrupted by user]"}]
    assert _run([*TWO, _record("user", 310, message={"content": content})]) is None


def test_a_typed_continue_empties_the_run():
    assert _run([*TWO, _record("user", 310, message={"content": "continue"})]) is None


def test_a_sidechain_record_does_not_empty_the_run_in_a_session_log():
    side = _record("assistant", 310, isSidechain=True)
    run = _run([*TWO, side, request(600)])
    assert run is not None and run.count == 3


def test_a_request_after_a_long_gap_starts_the_run_anew():
    late = 300 + REQUEST_GAP_MAX_S + 1
    run = _run([*TWO, request(late)])
    assert run == RequestRun(
        "s1.jsonl", T0 + timedelta(seconds=late), T0 + timedelta(seconds=late), 1
    )


def test_records_of_other_types_leave_the_run_unchanged():
    between = [_record("attachment", 100), _record("system", 200), {"type": "mode"}]
    run = _run([request(0), *between, request(300)])
    assert run == RequestRun("s1.jsonl", T0, T0 + timedelta(seconds=300), 2)


def test_a_request_without_a_parseable_timestamp_is_not_counted():
    bad = _record("api-request", None, timestamp="not a time")
    run = _run([*TWO, request(None), bad])
    assert run is not None and run.count == 2


# --- helper logs ---------------------------------------------------------------------------

NOW = datetime(2026, 12, 25, 6, 0, tzinfo=timezone.utc)
SINCE = NOW - timedelta(hours=24)


@pytest.fixture
def session(tmp_path, monkeypatch):
    """A project folder under a fake home with one session log; returns (worktree, log)."""
    monkeypatch.setattr(Path, "home", lambda: tmp_path)
    worktree = tmp_path / "work"
    folder = tmp_path / ".claude" / "projects" / probes._project_key(worktree)
    folder.mkdir(parents=True)
    log = folder / "s1.jsonl"
    log.write_text(json.dumps(_record("user", 0)) + "\n")
    return worktree, log


def _helper(log: Path, name: str, age_s: float, sub: str = "") -> Path:
    folder = log.parent / log.stem / "subagents" / sub
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / name
    path.write_text("\n".join(json.dumps(r) for r in TWO) + "\n")
    at = (NOW - timedelta(seconds=age_s)).timestamp()
    os.utime(path, (at, at))
    return path


def _read(worktree: Path):
    sources: list = []
    tails = probes._read_transcripts((worktree,), sources, None, since=SINCE)
    return tails[0], [s for s in sources if s.name == "helper logs"]


def test_the_twenty_newest_helper_logs_are_read_and_the_rest_is_counted(session):
    worktree, log = session
    # agent-11 is the newest and agent-10 the oldest, so the log left out is in the middle of
    # the name order: no sort by name, in either direction, picks the same 20.
    for i in range(21):
        _helper(log, f"agent-{i:02d}.jsonl", age_s=60 * ((i - 11) % 21 + 1))
    # before the window: not a candidate, so not in the count either
    _helper(log, "agent-old.jsonl", age_s=25 * 3600)
    tail, rows = _read(worktree)
    assert sorted(r.log for r in tail.helper_request_runs) == [
        f"agent-{i:02d}.jsonl" for i in range(21) if i != 10
    ]
    assert [(r.coverage, r.unscanned) for r in rows] == [
        ("1 not read", "not all helper logs in the window were read")
    ]


def test_a_helper_log_older_than_the_window_is_neither_read_nor_counted(session):
    worktree, log = session
    _helper(log, "agent-old.jsonl", age_s=25 * 3600)
    tail, rows = _read(worktree)
    assert tail.helper_request_runs == () and rows == []


def test_helper_logs_of_the_same_time_are_picked_by_file_name(session):
    worktree, log = session
    for i in range(21):
        _helper(log, f"agent-{i:02d}.jsonl", age_s=60)
    tail, _ = _read(worktree)
    assert sorted(r.log for r in tail.helper_request_runs) == [
        f"agent-{i:02d}.jsonl" for i in range(20)
    ]


def test_every_user_record_ends_the_run_of_a_helper_log(session):
    worktree, log = session
    path = _helper(log, "agent-a.jsonl", age_s=60)
    side = _record("user", 310, isSidechain=True)
    path.write_text("\n".join(json.dumps(r) for r in [*TWO, side]) + "\n")
    tail, rows = _read(worktree)
    assert tail.helper_request_runs == () and rows == []


def test_a_helper_log_in_a_workflow_folder_is_read(session):
    worktree, log = session
    _helper(log, "agent-w.jsonl", age_s=60, sub="workflows/review")
    tail, rows = _read(worktree)
    assert tail.helper_request_runs == (
        RequestRun("agent-w.jsonl", T0, T0 + timedelta(seconds=300), 2),
    )
    assert rows == []


def test_a_failed_listing_is_one_unscanned_row(session):
    worktree, log = session
    (log.parent / "elsewhere").mkdir()
    (log.parent / log.stem).mkdir()
    (log.parent / log.stem / "subagents").symlink_to(log.parent / "elsewhere")
    tail, rows = _read(worktree)
    assert tail.helper_request_runs == ()
    assert [(r.coverage, r.unscanned) for r in rows] == [
        ("0 not read", "listing failed")
    ]


def test_without_a_window_no_helper_log_is_read(session):
    worktree, log = session
    _helper(log, "agent-a.jsonl", age_s=60)
    sources: list = []
    (tail,) = probes._read_transcripts((worktree,), sources, None)
    assert tail.helper_request_runs == ()


class _Spent:
    def spent(self) -> bool:
        return True

    def budget_reason(self) -> str:
        return "unscanned: time budget reached (1 s)"


def test_helper_logs_of_a_session_log_the_budget_skipped_are_counted(session):
    worktree, log = session
    _helper(log, "agent-a.jsonl", age_s=60)
    _helper(log, "agent-b.jsonl", age_s=120, sub="workflows/review")
    sources: list = []
    tails = probes._read_transcripts((worktree,), sources, _Spent(), since=SINCE)
    assert tails == ()
    assert [(s.coverage, s.unscanned) for s in sources if s.name == "helper logs"] == [
        ("2 not read", "not all helper logs in the window were read")
    ]


def test_helper_logs_of_an_unreadable_session_log_are_counted_and_not_opened(session):
    worktree, log = session
    log.write_text("not json\n")  # no record with a timestamp and a session id
    _helper(log, "agent-a.jsonl", age_s=60)
    tail, rows = _read(worktree)
    assert not tail.readable and tail.helper_request_runs == ()
    assert [(r.coverage, r.unscanned) for r in rows] == [
        ("1 not read", "not all helper logs in the window were read")
    ]


def test_a_workflow_folder_removed_during_the_listing_does_not_end_it(
    session, monkeypatch
):
    worktree, log = session
    _helper(log, "agent-a.jsonl", age_s=60, sub="workflows/a-gone")
    _helper(log, "agent-b.jsonl", age_s=60, sub="workflows/b-kept")
    real = os.scandir

    def scandir(where):
        if Path(where).name == "a-gone":
            raise FileNotFoundError(where)
        return real(where)

    monkeypatch.setattr(probes.os, "scandir", scandir)
    tail, rows = _read(worktree)
    assert [r.log for r in tail.helper_request_runs] == ["agent-b.jsonl"]
    assert rows == []


@pytest.mark.parametrize(("extra", "count"), [(0, 2), (1, 1)])
def test_a_cut_helper_read_keeps_a_record_that_starts_exactly_at_the_cut(
    session, extra, count
):
    # extra 0: the two records fill the last 64 KiB exactly, so the first starts at the cut and
    # is kept. extra 1: the first starts one byte before it, outside the bytes promised.
    worktree, log = session
    path = _helper(log, "agent-a.jsonl", age_s=60)
    first = json.dumps(request(0)) + "\n"
    bare = len(json.dumps({**request(300), "pad": ""})) + 1
    pad = "a" * (probes.HELPER_RUN_TAIL + extra - len(first) - bare)
    second = json.dumps({**request(300), "pad": pad}) + "\n"
    assert len(first) + len(second) == probes.HELPER_RUN_TAIL + extra
    path.write_text(json.dumps({"type": "mode"}) + "\n" + first + second)
    at = (NOW - timedelta(seconds=60)).timestamp()
    os.utime(path, (at, at))
    tail, rows = _read(worktree)
    assert [r.count for r in tail.helper_request_runs] == [count] and rows == []


@pytest.mark.parametrize("budget", [None, "spent"])
def test_a_session_folder_with_more_entries_than_the_bound_is_a_failed_listing(
    session, monkeypatch, budget
):
    worktree, log = session
    monkeypatch.setattr(probes, "HELPER_LIST_MAX", 3)
    _helper(log, "agent-a.jsonl", age_s=60)
    _helper(log, "agent-b.jsonl", age_s=60)
    # the "workflows" folder is the third entry, its "review" folder the fourth
    _helper(log, "agent-c.jsonl", age_s=60, sub="workflows/review")
    sources: list = []
    probes._read_transcripts(
        (worktree,), sources, _Spent() if budget else None, since=SINCE
    )
    assert [(s.coverage, s.unscanned) for s in sources if s.name == "helper logs"] == [
        ("0 not read", "listing failed")
    ]


def test_a_session_folder_at_the_bound_is_still_listed(session, monkeypatch):
    worktree, log = session
    monkeypatch.setattr(probes, "HELPER_LIST_MAX", 3)
    _helper(log, "agent-a.jsonl", age_s=60)
    _helper(log, "agent-b.jsonl", age_s=60)
    _helper(log, "notes.txt", age_s=60)
    tail, rows = _read(worktree)
    assert len(tail.helper_request_runs) == 2 and rows == []


@pytest.mark.parametrize("separator", ["\u2028", "\u2029", "\u0085"])
def test_a_reply_holding_a_unicode_line_separator_still_ends_the_run(separator):
    # Claude Code writes these characters raw inside a JSON string; only "\n" ends a record.
    reply = _record("assistant", 60, message={"content": f"a{separator}b"})
    data = "\n".join(
        json.dumps(r, ensure_ascii=False) for r in [request(0), reply, request(120)]
    )
    run = probes._tail_from_bytes(Path("s1.jsonl"), data.encode(), True, T0).request_run
    assert run is not None and run.count == 1


def test_a_helper_reply_holding_a_unicode_line_separator_still_ends_the_run(session):
    worktree, log = session
    path = _helper(log, "agent-a.jsonl", age_s=60)
    reply = _record("assistant", 310, message={"content": "a\u2028b"})
    path.write_text(
        "\n".join(json.dumps(r, ensure_ascii=False) for r in [*TWO, reply]) + "\n"
    )
    at = (NOW - timedelta(seconds=60)).timestamp()
    os.utime(path, (at, at))
    tail, _ = _read(worktree)
    assert tail.helper_request_runs == ()


# --- the retry state of a row (Task 3) ------------------------------------------------------

LOOP = RequestRun(
    "s1.jsonl", NOW - timedelta(seconds=1000), NOW - timedelta(seconds=60), 5
)


def _row(run: RequestRun | None = None, helpers=(), **kw) -> SessionRow:
    base: dict = dict(
        id="x",
        person_started=False,
        orca=None,
        contract=None,
        transcript_path=None,
        transcript_readable=True,
        last_activity=None,
        gate_policy=None,
        row_id="orca:D1",
        request_run=run,
        helper_request_runs=tuple(helpers),
    )
    return SessionRow(**{**base, **kw})


def _state(run: RequestRun | None, now: datetime = NOW, kind=None, **kw) -> str:
    return retry_of(_row(run, **kw), kind, now)


def test_a_confirmed_loop_is_hung():
    assert _state(LOOP) == "hung"


def _silent() -> RequestRun:
    run = _capture_run("silent-session.jsonl")
    assert run is not None
    return run


def test_the_silent_capture_is_hung_once_old_enough_and_still_recent():
    run = _silent()
    assert run.newest_ts >= run.first_ts + timedelta(seconds=REQUEST_RUN_AGE_S)
    assert _state(run, run.newest_ts) == "hung"
    assert _state(run, run.newest_ts + timedelta(seconds=REQUEST_GAP_MAX_S)) == "hung"


def test_a_run_whose_newest_request_is_after_the_scan_is_not_marked():
    ahead = RequestRun(
        "s1.jsonl", NOW - timedelta(seconds=1000), NOW + timedelta(seconds=300), 5
    )
    assert _state(ahead) == "none"
    assert _state(replace(ahead, newest_ts=NOW + timedelta(seconds=1))) == "none"
    assert hung_helpers(_row(helpers=[replace(ahead, log="agent-a.jsonl")]), NOW) == ()
    edge = RequestRun("s1.jsonl", NOW - timedelta(seconds=REQUEST_RUN_AGE_S), NOW, 2)
    assert _state(edge) == "hung"


def test_the_silent_capture_scanned_under_900_seconds_after_its_first_request_is_not_marked():
    run = _silent()
    when = run.first_ts + timedelta(seconds=REQUEST_RUN_AGE_S - 1)
    assert _state(run, when) == "none"


def test_the_silent_capture_scanned_over_420_seconds_after_its_newest_request_is_not_marked():
    run = _silent()
    when = run.newest_ts + timedelta(seconds=REQUEST_GAP_MAX_S + 1)
    assert when >= run.first_ts + timedelta(seconds=REQUEST_RUN_AGE_S)
    assert _state(run, when) == "none"


@pytest.mark.parametrize("name", ["error-session.jsonl", "slow-session.jsonl"])
def test_the_error_and_slow_captures_are_not_marked(name):
    assert _state(_capture_run(name), T0 + timedelta(hours=1)) == "none"


def test_two_requests_hours_apart_with_nothing_between_are_not_marked():
    run = _run([request(0), request(7200)])
    assert run is not None and run.count == 1
    assert _state(run, T0 + timedelta(seconds=7260)) == "none"


@pytest.mark.parametrize("age_s", [10, 1000, 100_000])
def test_a_single_request_of_any_age_is_not_marked(age_s):
    assert _state(_run([request(0)]), T0 + timedelta(seconds=age_s)) == "none"


LONG = [request(0), request(300), request(600), request(900)]
AT_LONG = T0 + timedelta(seconds=960)


def test_the_long_loop_of_the_next_cases_is_hung_as_it_stands():
    assert _state(_run(LONG), AT_LONG) == "hung"


@pytest.mark.parametrize("model", ["claude-opus-5-6", "<synthetic>"])
def test_a_loop_ended_by_a_reply_or_by_the_synthetic_notice_is_not_marked(model):
    end = _record("assistant", 910, message={"model": model})
    assert _state(_run([*LONG, end]), AT_LONG) == "none"


@pytest.mark.parametrize(
    "content",
    [[{"type": "text", "text": "[Request interrupted by user]"}], "continue"],
    ids=["interrupt-notice", "typed-continue"],
)
def test_a_run_emptied_by_an_interrupt_notice_or_a_typed_continue_is_not_marked(
    content,
):
    end = _record("user", 910, message={"content": content})
    assert _state(_run([*LONG, end]), AT_LONG) == "none"


def test_a_row_with_an_open_ask_is_not_marked():
    ask = AskEvidence(ask_id="a1", kind="marker", question="Merge it?")
    assert _state(LOOP, asks=(ask,)) == "none"


@pytest.mark.parametrize("kind", ["a", "b"], ids=["person-prompt", "permission-prompt"])
def test_a_row_at_a_person_or_permission_prompt_is_not_marked(kind):
    assert _state(LOOP, kind=kind) == "none"


def test_a_settled_row_is_not_marked():
    assert _state(LOOP, lifecycle="settled") == "none"


@pytest.mark.parametrize(
    "origin",
    [
        dict(person_started=False, orca=OrcaObservation(dispatch="D1", run="R1")),
        dict(person_started=True, row_id="transcript:s1"),
        dict(person_started=None, row_id="transcript:s1"),
    ],
    ids=["worker", "person-started", "origin-unknown"],
)
def test_a_worker_a_person_started_and_an_unknown_row_are_all_hung_on_the_same_evidence(
    origin,
):
    assert _state(LOOP, **origin) == "hung"


HELPER = RequestRun(
    "agent-a.jsonl", NOW - timedelta(seconds=1000), NOW - timedelta(seconds=60), 4
)


def test_a_hung_helper_under_a_silent_parent_is_helper_hung():
    silent_since = NOW - timedelta(seconds=1200)
    assert _state(None, helpers=[HELPER], last_activity=silent_since) == "helper_hung"


def test_a_hung_helper_under_a_parent_that_wrote_since_is_not_marked():
    wrote = HELPER.newest_ts + timedelta(seconds=1)
    assert _state(None, helpers=[HELPER], last_activity=wrote) == "none"
    assert hung_helpers(_row(helpers=[HELPER], last_activity=wrote), NOW) == ()


def test_unrelated_bookkeeping_records_between_the_requests_leave_the_loop_hung():
    between = [_record("attachment", 100), _record("system", 400), {"type": "mode"}]
    run = _run(
        [request(0), *between, request(300), *between, request(600), request(900)]
    )
    assert run is not None and run.count == 4
    assert _state(run, AT_LONG) == "hung"


def _scan(tails, rows=(), tab_map=()):
    """``classify_all`` at 12:00 on 2026-11-08 over the given logs (builders of test_classify)."""
    now = at(12)
    ctx = make_ctx(now)
    inp = sweep_input(now, orca_rows=rows, transcripts=tails, tab_map=tab_map)
    return classify_all(inp, ctx), ctx


def _worker():
    return pane_row("D1", at(10), None, "dispatched", outcome="in_progress")


def test_two_hung_helpers_are_both_listed_in_the_report_section(path_b):  # noqa: F811
    now = at(12)
    helpers = tuple(
        RequestRun(name, now - timedelta(seconds=1000), now - timedelta(seconds=30), 3)
        for name in ("agent-a.jsonl", "agent-b.jsonl")
    )
    stale = RequestRun("agent-c.jsonl", now - 3 * HOUR, now - 2 * HOUR, 9)
    parent = replace(
        tail("S", now - timedelta(seconds=1200), first=at(10, 5)),
        helper_request_runs=(*helpers, stale),
    )
    result, ctx = _scan([parent], [_worker()], (entry("S"),))

    row = by_id(result)["orca:D1"].row
    assert row.retry == "helper_hung"
    assert [h.log for h in row.helper_request_runs] == [
        "agent-a.jsonl",
        "agent-b.jsonl",
    ]
    text = report.render(result, ctx)
    assert report.REQUEST_LOOP_HEADING.format(n=1) in text
    line = next(
        ln for ln in text.splitlines() if ln.startswith("| orca:D1 | helper_hung")
    )
    assert "agent-a.jsonl (3 requests" in line and "agent-b.jsonl (3 requests" in line
    assert "agent-c.jsonl" not in text
    assert report.REQUEST_LOOP_LINE in text
    for limit in report.REQUEST_LOOP_LIMITS:
        assert f"- {limit}" in text
    # the report cannot import the cap, so its limit writes the number: keep the two equal
    assert f"{probes.HELPER_RUN_LOGS} newest helper logs" in text
    data = report.to_json(result, ctx, "")
    assert [r["detail"]["dimensions"]["retry"] for r in data["rows"]] == ["helper_hung"]
    assert "agent-a.jsonl" not in json.dumps(data)  # the runs are report text only


def test_a_scan_with_no_marked_row_prints_no_request_loop_section(path_b):  # noqa: F811
    quiet = tail("S", at(11, 59), first=at(10, 5))
    result, ctx = _scan([quiet], [_worker()], (entry("S"),))
    assert by_id(result)["orca:D1"].row.retry == "none"
    assert "request loop" not in report.render(result, ctx)


def test_the_mark_adds_no_class_and_no_note_and_keeps_the_rows_class_and_rule(
    path_b,  # noqa: F811
):
    now = at(12)
    plain = tail("S", now - timedelta(seconds=30), first=at(10, 5), reply=at(11, 40))
    loop = RequestRun(
        "S.jsonl", now - timedelta(seconds=1000), now - timedelta(seconds=30), 4
    )
    marked = replace(plain, request_run=loop)
    one = by_id(_scan([plain], [_worker()], (entry("S"),))[0])["orca:D1"]
    two = by_id(_scan([marked], [_worker()], (entry("S"),))[0])["orca:D1"]
    assert (one.row.retry, two.row.retry) == ("none", "hung")
    assert one.classification == two.classification
    assert len(CLASSES) == 9


# --- nothing new is started or written, and the helper read stays inside the time limit -----

SID_C = "00000000-0000-4000-8000-0000000000c3"


def _stamp(when: datetime) -> str:
    return when.strftime("%Y-%m-%dT%H:%M:%S.000Z")


def _session_log(world, hung: bool) -> Path:  # noqa: F811
    """One session log of the fake world: a user record, then four requests when ``hung``."""
    first = world.now - timedelta(seconds=1000)
    records = [
        {"type": "user", "uuid": "u1", "sessionId": SID_C, "timestamp": _stamp(first)}
    ]
    for age in (1000, 700, 400, 100) if hung else ():
        when = _stamp(world.now - timedelta(seconds=age))
        records.append({"type": "api-request", "sessionId": SID_C, "timestamp": when})
    raw = ("\n".join(json.dumps(r) for r in records) + "\n").encode()
    return world.sweep_root.transcript(session_id=SID_C, raw=raw)


def _files(root: Path) -> dict[str, bytes]:
    return {str(p): p.read_bytes() for p in sorted(root.rglob("*")) if p.is_file()}


def _calls(*fakes) -> list:
    return [c["args"] for fake in fakes for c in fake.calls]


def test_a_scan_with_a_marked_row_starts_no_other_call_and_writes_only_sweep_files(
    world,  # noqa: F811
    tmp_path,
    patch_orca,
    patch_git,
    monkeypatch,
):
    # the collection end is read from the real clock; pin it to the scan time of the fixture
    monkeypatch.setattr(probes, "_utcnow", lambda: world.now)
    _session_log(world, hung=False)
    assert run_sweep(world).exit_code == 0
    unmarked = _calls(patch_orca, patch_git)
    patch_orca.calls.clear()
    patch_git.calls.clear()

    _session_log(world, hung=True)
    before = _files(tmp_path)
    # the autouse guard of conftest.py fails any real process start in this run
    assert run_sweep(world).exit_code == 0

    assert unmarked and _calls(patch_orca, patch_git) == unmarked
    after = _files(tmp_path)
    changed = [p for p in after if before.get(p) != after[p]]
    # besides the reports, only the saved readings of the scan reuse
    changed = [p for p in changed if "/superclaude/sweep-cache/" not in p]
    assert changed and all(p.startswith(str(world.sweeps)) for p in changed)
    assert not set(before) - set(after)
    latest = json.loads((world.sweeps / "latest.json").read_text())
    scan = json.loads(Path(latest["report_path"]).with_suffix(".json").read_text())
    assert [r["detail"]["dimensions"]["retry"] for r in scan["rows"]] == ["hung"]


def test_thirty_sessions_with_twenty_helper_logs_each_are_read_inside_the_time_limit(
    tmp_path, monkeypatch
):
    monkeypatch.setattr(Path, "home", lambda: tmp_path)
    worktree = tmp_path / "work"
    folder = tmp_path / ".claude" / "projects" / probes._project_key(worktree)
    folder.mkdir(parents=True)
    for s in range(30):
        log = folder / f"s{s:02d}.jsonl"
        first = {**_record("user", 0), "sessionId": f"s{s:02d}"}
        log.write_text(json.dumps(first) + "\n")
        for h in range(20):
            _helper(log, f"agent-{h:02d}.jsonl", age_s=60 + h)
    budget = probes.Budget()  # the sweep's own limit: 90 seconds in all
    sources: list = []
    tails = probes._read_transcripts((worktree,), sources, budget, since=SINCE)

    assert not budget.spent()
    assert len(tails) == 30
    assert all(len(t.helper_request_runs) == 20 for t in tails)
    assert [s for s in sources if s.name == "helper logs"] == []
