"""The sweep line of the view: age, "clock skew", "stale", last good (issue 706, Task 12)."""

from __future__ import annotations

import dataclasses
import json

import pytest

from superclaude.cli.observe.adapter import LiveSource
from superclaude.cli.observe.collector import Collector
from superclaude.cli.observe.export import record_text, snapshot_json
from superclaude.cli.observe.sweepfile import SweepRead
from superclaude.cli.observe.view import SKEW_TOLERANCE_S, Session, build_view
from tests.observe.conftest import (
    FakeClock,
    FakeDiscover,
    FakeRunner,
    make_envelope,
    make_rows,
)

LIMIT = 600.0
FOLDER = "/repo/.dev/sweeps"


def _result(clock, **kw):
    runner = FakeRunner([], [(0, json.dumps(make_envelope(make_rows(2, 1), total=2)))])
    collector = Collector(LiveSource(runner, FakeDiscover([])), clock, **kw)
    return collector.run_once()


def good(clock, age, runs=("run-0",), folder=FOLDER, name="latest.json"):
    return SweepRead(
        state="OK",
        file_name=name,
        collected_end=clock.wall() - age,
        scope_runs=runs,
        folder=folder,
    )


def failed(last_good=None, state="UNAVAILABLE", folder=FOLDER, reason="parse"):
    return SweepRead(state=state, reason=reason, folder=folder, last_good=last_good)


def view_of(clock, sweep, limit=None, show=True):
    result = dataclasses.replace(_result(clock), sweep=sweep)
    return build_view(result, Session(), clock, limit, show)


def text(clock, sweep, limit=None):
    return view_of(clock, sweep, limit).sweep_text


def _record_without_sweep(view):
    """The record with the three allowed sweep export fields taken out (the root line and the
    ``sweepLifecycle`` part of each row line)."""
    out = []
    for line in record_text(view).splitlines():
        if line.startswith("sweepState="):
            continue
        out.append(line.replace(" | sweepLifecycle=", "\x00").split("\x00")[0])
    return out


def _snapshot_without_sweep(view):
    data = json.loads(snapshot_json(view))
    data.pop("sweepState", None)
    data.pop("sweepAgeSeconds", None)
    for row in data["rows"]:
        row.pop("sweepLifecycle", None)
    return data


def orca_part(view):
    """Everything Orca-derived, with the sweep text taken out of the screen strip and the
    three allowed export fields (sweepState, sweepAgeSeconds, sweepLifecycle) left out."""
    strip = view.screen_header2
    if view.sweep_text:
        strip = strip.replace("  " + view.sweep_text, "")
    return (
        view.header1,
        view.header2,
        view.freshness_cells,
        view.counts_tokens,
        view.screen_counts_tokens,
        strip,
        _record_without_sweep(view),
        _snapshot_without_sweep(view),
        tuple(
            tuple(f for f in rv.inspector if f[0] != "sweep") for rv in view.all_rows
        ),
    )


# -- the states ------------------------------------------------------------------------------


def test_the_fixed_texts_for_not_configured_absent_and_unavailable(fake_clock):
    assert (
        text(fake_clock, SweepRead(state="NOT_CONFIGURED"))
        == "sweep file: not configured"
    )
    assert text(fake_clock, SweepRead(state="ABSENT", reason="no-file")) == (
        "sweep file: none found"
    )
    assert text(fake_clock, failed(reason="schema")).startswith(
        "sweep data unavailable (schema)"
    )


def test_no_sweep_read_adds_nothing(fake_clock):
    assert text(fake_clock, None) is None
    view = view_of(fake_clock, None)
    assert all(f[0] != "sweep" for rv in view.all_rows for f in rv.inspector)


def test_a_good_read_under_the_limit_shows_its_age_and_no_label(fake_clock):
    shown = text(fake_clock, good(fake_clock, 120), LIMIT)
    assert shown == "sweep file: age 2m"
    assert "stale" not in shown and "no age limit" not in shown


def test_a_good_read_over_the_limit_is_labelled_stale(fake_clock):
    shown = text(fake_clock, good(fake_clock, LIMIT + 60), LIMIT)
    assert shown == "sweep file: age 11m, stale"


def test_a_good_read_with_no_collected_end_never_says_stale(fake_clock):
    # Augment review of pull request 1151: an unknown age is not an old age.
    unknown = dataclasses.replace(good(fake_clock, 0), collected_end=None)
    assert text(fake_clock, unknown, LIMIT) == "sweep file: age unknown"


def test_a_skewed_read_says_clock_skew_and_shows_no_age(fake_clock):
    future = dataclasses.replace(
        good(fake_clock, 0), collected_end=fake_clock.wall() + SKEW_TOLERANCE_S + 1
    )
    for limit in (None, LIMIT):
        shown = text(fake_clock, future, limit)
        assert shown == "sweep file: clock skew"
    within = dataclasses.replace(
        good(fake_clock, 0), collected_end=fake_clock.wall() + SKEW_TOLERANCE_S
    )
    assert "clock skew" not in text(fake_clock, within, LIMIT)


def test_no_limit_shows_the_age_and_the_note_and_never_stale(fake_clock):
    shown = text(fake_clock, good(fake_clock, 86400), None)
    assert shown == "sweep file: age 24h (no age limit set)"
    assert "stale" not in shown


def test_a_failed_read_with_no_limit_is_unknown_at_once(fake_clock):
    # no limit: the collector keeps no last good, so none can be attached
    shown = text(fake_clock, failed(), None)
    assert shown == "sweep data unavailable (parse); age unknown (no age limit set)"
    assert "stale" not in shown and "20261108" not in shown
    # even a last good that is somehow attached is never shown without a limit
    shown = text(fake_clock, failed(good(fake_clock, 30)), None)
    assert "stale" not in shown and "20261108" not in shown
    assert "no age limit set" in shown


# -- last good ---------------------------------------------------------------------------------


def test_last_good_is_stale_until_four_times_the_limit_then_unknown(fake_clock):
    under = text(fake_clock, failed(good(fake_clock, 4 * LIMIT - 1)), LIMIT)
    assert "stale (last good, read 39m ago)" in under
    assert "latest.json" in under
    over = text(fake_clock, failed(good(fake_clock, 4 * LIMIT)), LIMIT)
    assert over == "sweep data unavailable (parse); age unknown"


def test_last_good_also_labels_an_absent_file(fake_clock):
    shown = text(
        fake_clock,
        failed(good(fake_clock, 90), state="ABSENT", reason="no-file"),
        LIMIT,
    )
    assert shown.startswith("sweep file: none found; last good")
    assert "stale (last good, read 1m ago)" in shown


def test_a_skewed_read_then_a_failed_read_is_unknown_and_shows_no_skewed_facts(
    fake_clock,
):
    skewed = dataclasses.replace(
        good(fake_clock, 0, name="SKEWED.json"),
        collected_end=fake_clock.wall() + 3600,
    )
    shown = text(fake_clock, failed(skewed), LIMIT)
    assert shown == "sweep data unavailable (parse); age unknown"
    assert "SKEWED" not in shown and "stale" not in shown


def test_last_good_is_dropped_when_the_folder_differs(fake_clock):
    other = good(fake_clock, 60, folder="/elsewhere/.dev/sweeps")
    assert text(fake_clock, failed(other), LIMIT).endswith("; age unknown")
    assert "stale" not in text(fake_clock, failed(other), LIMIT)
    nowhere = SweepRead(state="NOT_CONFIGURED", last_good=good(fake_clock, 60))
    assert text(fake_clock, nowhere, LIMIT) == "sweep file: not configured"


def test_last_good_is_dropped_when_the_run_sets_differ(fake_clock):
    # the observer shows exactly run-0 (make_rows(2, 1)); the sets must be equal
    assert "last good" in text(
        fake_clock, failed(good(fake_clock, 60, runs=("run-0",))), LIMIT
    )
    for runs in (("run-0", "run-9"), ("run-9",), ()):
        shown = text(fake_clock, failed(good(fake_clock, 60, runs=runs)), LIMIT)
        assert shown.endswith("; age unknown") and "stale" not in shown


# -- age on every cycle, no file, Orca lines ---------------------------------------------------


def test_a_cycle_whose_read_was_skipped_still_gets_a_newer_age(tmp_path, fake_clock):
    (tmp_path / "latest.json").write_text(
        json.dumps(
            {
                "schema_version": 1,
                "observed_at": "2026-11-08T11:59:00Z",
                "collected": {
                    "start": "2026-11-08T11:58:00Z",
                    "end": "2026-11-08T11:59:00Z",
                },
                "scope": {"runs": ["run-0"], "root": "/repo"},
                "rows": [],
            }
        ),
        encoding="utf-8",
    )
    runner = FakeRunner([], [(0, json.dumps(make_envelope(make_rows(2, 1), total=2)))])
    collector = Collector(
        LiveSource(runner, FakeDiscover([])), fake_clock, sweep_dir=tmp_path
    )
    first = collector.run_once()
    one = build_view(first, Session(), fake_clock, None, True).sweep_text
    fake_clock.advance(600)
    second = collector.run_once()
    assert second.sweep is first.sweep  # the file was not read again
    two = build_view(second, Session(), fake_clock, None, True).sweep_text
    assert one == "sweep file: age 1m (no age limit set)"
    assert two == "sweep file: age 11m (no age limit set)"


def test_from_a_folder_with_no_ancestor_sweeps_the_screen_says_not_configured(
    tmp_path, monkeypatch, fake_clock
):
    monkeypatch.chdir(tmp_path)
    result = _result(fake_clock, sweep_auto_search=True)
    view = build_view(result, Session(), fake_clock, None, True)
    assert view.sweep_text == "sweep file: not configured"
    assert "sweep file: not configured" in view.screen_header2
    from superclaude.cli.observe.render import screen_lines
    from superclaude.cli.observe.terminal import resolve_policy

    lines = screen_lines(view, resolve_policy({}, "utf-8", {"ascii": False}, 160, 40))
    assert any("sweep file: not configured" in line for line in lines)


@pytest.mark.parametrize(
    "make",
    (
        lambda c: SweepRead(state="NOT_CONFIGURED"),
        lambda c: SweepRead(state="ABSENT", reason="no-file"),
        lambda c: failed(),
        lambda c: good(c, 120),
        lambda c: good(c, 5000),
        lambda c: dataclasses.replace(good(c, 0), collected_end=c.wall() + 99),
        lambda c: failed(good(c, 60)),
    ),
)
@pytest.mark.parametrize("limit", (None, LIMIT))
def test_orca_derived_lines_are_identical_in_every_case(make, limit):
    clock = FakeClock()
    base = orca_part(view_of(clock, None, limit, show=False))
    assert orca_part(view_of(clock, make(clock), limit)) == base


def test_the_record_and_the_snapshot_carry_only_the_three_allowed_sweep_fields(
    fake_clock,
):
    view = view_of(fake_clock, good(fake_clock, 120), LIMIT)
    record, snapshot = record_text(view), json.loads(snapshot_json(view))
    # the only places the word "sweep" appears: the root line and the row suffix
    assert [ln for ln in record.splitlines() if "sweep" in ln.lower()] == [
        "sweepState=ok | sweepAgeSeconds=120",
        *(
            ln
            for ln in record.splitlines()
            if ln.startswith("dispatchId=") and "sweep" in ln.lower()
        ),
    ]
    assert {k for k in snapshot if "sweep" in k.lower()} == {
        "sweepState",
        "sweepAgeSeconds",
    }
    assert all(
        {k for k in row if "sweep" in k.lower()} == {"sweepLifecycle"}
        for row in snapshot["rows"]
    )
    # none of the sweep file's text, only the closed words
    assert "latest.json" not in record and "latest.json" not in json.dumps(snapshot)


def test_the_inspector_carries_the_same_line(fake_clock):
    view = view_of(fake_clock, good(fake_clock, 120), LIMIT)
    assert ("sweep", "sweep file: age 2m") in view.all_rows[0].inspector
