"""The time helpers live in ``engine.clock``; the old import paths give the same objects (issue 1210)."""

from __future__ import annotations

from datetime import datetime, timezone

from superclaude.cli.engine import clock
from superclaude.cli.sweep import ledger, probes


def test_the_old_import_paths_are_the_same_objects():
    assert ledger.iso_utc is clock.iso_utc
    assert ledger.utc_now is clock.utc_now
    assert probes.parse_time is clock.parse_time


def test_parse_time_reads_a_valid_and_an_invalid_string():
    assert clock.parse_time("2026-12-11T12:00:00Z") == datetime(
        2026, 12, 11, 12, 0, 0, tzinfo=timezone.utc
    )
    assert clock.parse_time("2026-12-11 12:00:00") == datetime(
        2026, 12, 11, 12, 0, 0, tzinfo=timezone.utc
    )
    assert clock.parse_time("2026-12-11") is None  # date only
    assert clock.parse_time("not a time") is None
    assert clock.parse_time(None) is None


def test_iso_utc_and_utc_now_round_trip():
    now = clock.utc_now()
    assert now.tzinfo is not None
    text = clock.iso_utc(now)
    assert clock.parse_time(text) == now.replace(microsecond=0)
