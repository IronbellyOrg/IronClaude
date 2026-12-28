"""The report's list of recovery outcomes, read from the sender's record (issue 1264)."""

from __future__ import annotations

import json
from dataclasses import replace
from datetime import timedelta

import pytest

from superclaude.cli.engine.state import engine_dir, root_key
from superclaude.cli.sweep import contract, report
from superclaude.cli.sweep.classify import classify_all
from superclaude.cli.unstick import record

from .test_classify import at, make_ctx, sweep_input
from .test_request_loop_facts import T0, _record, _tail, request

NOW = at(12)


@pytest.fixture
def outcomes(tmp_path, monkeypatch):
    monkeypatch.setenv("XDG_STATE_HOME", str(tmp_path))
    folder = engine_dir(root_key(make_ctx(NOW).root)) / "unstick"
    folder.mkdir(parents=True)
    return folder / record.FILE_NAME


def entry(hours_ago: float, row_id: str, **changes) -> str:
    fields = {
        "at": (NOW - timedelta(hours=hours_ago)).isoformat(),
        "row_id": row_id,
        "kind": "unknown",
        "outcome": "resumed",
        "clause": None,
        "escapes": 1,
        "typed": True,
    }
    return json.dumps({**fields, **changes}) + "\n"


def rendered() -> str:
    ctx = make_ctx(NOW)
    return report._sessions(classify_all(sweep_input(NOW), ctx), ctx)


def test_the_last_24_hours_are_listed_also_with_no_marked_row(outcomes):
    outcomes.write_text(
        entry(25, "transcript:old")
        + entry(23, "transcript:s1")
        + entry(1, "orca:D1", outcome="not_sent", clause="box_not_empty", typed=False)
    )
    text = rendered()
    assert report.RECOVERY_HEADING.format(n=2) in text
    assert "1800 seconds" in text
    assert "transcript:s1" in text and "not_sent (box_not_empty)" in text
    assert "transcript:old" not in text


def test_no_file_prints_nothing_and_a_bad_one_prints_one_line(outcomes):
    plain = rendered()
    assert "recovery" not in plain.lower()
    outcomes.write_text("{half\n")
    assert rendered() == plain + "\n\n" + report.RECOVERY_UNREAD
    outcomes.unlink()
    outcomes.mkdir()
    assert rendered() == plain + "\n\n" + report.RECOVERY_UNREAD


def test_the_new_limits_are_printed_and_the_list_is_in_no_watched_value(outcomes):
    for words in (
        "did not read completely",
        "no single recorded terminal",
        "only in a helper log",
    ):
        assert any(words in line for line in report.REQUEST_LOOP_LIMITS)
    ctx = make_ctx(NOW)
    result = classify_all(sweep_input(NOW), ctx)
    before = contract.fingerprint(report.to_json(result, ctx, ""))
    outcomes.write_text(entry(1, "transcript:s1"))
    assert contract.fingerprint(report.to_json(result, ctx, "")) == before


def hung_report(runs: tuple[str, ...] = ("R1",)) -> str:
    """A report whose one session is marked."""
    records = [_record("user", 0), *(request(s) for s in range(100, 1901, 300))]
    log = replace(_tail(records), session_id="s1")
    now = T0 + timedelta(seconds=1960)
    ctx = make_ctx(now, runs=runs)
    return report._sessions(classify_all(sweep_input(now, transcripts=[log]), ctx), ctx)


@pytest.mark.parametrize("runs", [("R1",), ()], ids=["with a Run", "without a Run"])
def test_marked_then_cleared_still_shows_the_outcome(outcomes, runs):
    ctx = make_ctx(NOW, runs=runs)
    outcomes.write_text(
        entry(1, "transcript:s1", at=(T0 + timedelta(seconds=1900)).isoformat())
    )
    marked = hung_report(runs)
    assert "Sessions in a request loop" in marked
    assert "did not read completely" in marked
    assert report.RECOVERY_HEADING.format(n=1) in marked
    cleared = report._sessions(classify_all(sweep_input(NOW), ctx), ctx)
    assert "Sessions in a request loop" not in cleared
    assert report.RECOVERY_HEADING.format(n=1) in cleared


def test_what_is_not_known_reads_as_unknown(outcomes):
    outcomes.write_text(entry(1, "transcript:s1", typed=None, escapes_unknown=1))
    assert "1 (+1 unknown)" in rendered()
    assert "| unknown |" in rendered()
