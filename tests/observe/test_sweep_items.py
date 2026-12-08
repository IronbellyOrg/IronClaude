"""The collapsible sweep items, the keys r, w and x and the open-session line (issue 706, stage 2,
task 6)."""

from __future__ import annotations

import dataclasses

import pytest
from rich.cells import cell_len

import superclaude.cli.observe.view as view_module
from superclaude.cli.observe.sweepfile import SweepRead
from superclaude.cli.observe.view import (
    INSPECTOR_HELP,
    INSPECTOR_HELP_SWEEP,
    OPEN_SESSION_LINE,
    SWEEP_NO_ROW,
    SWEEP_UNAVAILABLE,
    Key,
    Session,
    apply_key,
    build_view,
)
from tests.observe import test_adapter
from tests.observe.test_render import framed_screen_lines, policy_for
from tests.observe.test_sweep_join import (
    LIMIT,
    RECOMMENDATION,
    _facts,
    _failed_after,
    _read,
    _result,
)


@pytest.fixture(autouse=True)
def join_on(monkeypatch):
    monkeypatch.setattr(view_module, "JOIN_ENABLED", True)


def _view(
    clock,
    read,
    session=None,
    limit=None,
    show=True,
    dispatches=("w-001", "w-002"),
    **kw,
):
    result = dataclasses.replace(_result(clock, dispatches, **kw), sweep=read)
    return build_view(result, session or Session(), clock, limit, show)


def _inspecting(clock, read, expanded=frozenset(), dispatch="w-001", **kw):
    first = _view(clock, read, **kw)
    identity = next(r.identity for r in first.all_rows if r.dispatch_id == dispatch)
    session = Session(focus="inspector", selected=identity, expanded=expanded)
    return session, _view(clock, read, session, **kw)


def _lines(view):
    return [text for label, text in view.inspector if label == "sweep"]


def _press(session, view, clock, char):
    new, effect = apply_key(session, Key("text", char), view, clock)
    return new


def test_a_new_session_shows_both_items_collapsed_on_one_short_line_each(fake_clock):
    read = _read(fake_clock, {"w-001": _facts(1)})
    assert Session().expanded == frozenset()
    _, view = _inspecting(fake_clock, read)
    lines = _lines(view)
    assert "> recommendation (r to open)" in lines
    assert "> watcher state (w to open)" in lines
    flat = "\n".join(lines)
    assert RECOMMENDATION not in flat and "ask relay" not in flat
    assert not any(t.startswith("v ") for t in lines)


def test_r_w_and_x_toggle_only_in_inspector_focus_and_the_choice_survives_a_move(
    fake_clock,
):
    read = _read(fake_clock, {"w-001": _facts(1)})
    session, view = _inspecting(fake_clock, read)
    session = _press(session, view, fake_clock, "r")
    assert session.expanded == {"recommendation"}
    session = _press(session, view, fake_clock, "w")
    assert session.expanded == {"recommendation", "watcher state"}
    moved = _press(session, view, fake_clock, "j")  # another row: the choice is kept
    assert moved.expanded == session.expanded
    session = _press(session, view, fake_clock, "r")  # a second r collapses it
    assert session.expanded == {"watcher state"}
    session = _press(session, view, fake_clock, "x")  # x collapses all
    assert session.expanded == frozenset()
    # list focus: the keys do nothing
    listing = _view(fake_clock, read)
    for char in "rwx":
        assert _press(Session(), listing, fake_clock, char) == Session()


def test_the_keys_do_nothing_when_the_group_is_not_shown(fake_clock):
    for read, show in (
        (_read(fake_clock, {"w-001": _facts(1)}), False),
        (SweepRead(state="NOT_CONFIGURED"), True),
    ):
        first = _view(fake_clock, read, show=show)
        identity = first.all_rows[0].identity
        session = Session(focus="inspector", selected=identity)
        view = _view(fake_clock, read, session, show=show)
        assert view.sweep_keys is False and view.inspector_help == INSPECTOR_HELP
        for char in "rwx":
            assert _press(session, view, fake_clock, char) == session


def test_the_expanded_recommendation_is_the_matched_rows_and_unknown_when_unmatched(
    fake_clock,
):
    read = _read(fake_clock, {"w-001": _facts(1)})
    both = frozenset({"recommendation"})
    _, view = _inspecting(fake_clock, read, both)
    lines = _lines(view)
    assert lines[lines.index("v recommendation") + 1] == f"  {RECOMMENDATION}"
    _, other = _inspecting(fake_clock, read, both, dispatch="w-002")  # no sweep row
    lines = _lines(other)
    assert lines[lines.index("v recommendation") + 1] == f"  {SWEEP_NO_ROW}"


def test_the_recommendation_is_unknown_for_every_row_with_the_join_off(
    fake_clock, monkeypatch
):
    monkeypatch.setattr(view_module, "JOIN_ENABLED", False)
    read = _read(fake_clock, {"w-001": _facts(1)})
    _, view = _inspecting(fake_clock, read, frozenset({"recommendation"}))
    lines = _lines(view)
    assert lines[lines.index("v recommendation") + 1] == f"  {SWEEP_NO_ROW}"


@pytest.mark.parametrize(
    "over, expected",
    [
        (
            dict(ask_relay_scan="2026-11-08T11:50:00Z", ask_relay_lapsed=False),
            "ask relay: last complete scan 2026-11-08T11:50:00Z, "
            "delivery on time as of the sweep run",
        ),
        (
            dict(ask_relay_scan="2026-11-08T11:50:00Z", ask_relay_lapsed=True),
            "ask relay: last complete scan 2026-11-08T11:50:00Z, "
            "delivery overdue as of the sweep run",
        ),
        (
            dict(ask_relay_scan="2026-11-08T11:50:00Z", ask_relay_lapsed=None),
            "ask relay: last complete scan 2026-11-08T11:50:00Z, "
            "delivery state unknown",
        ),
        (
            dict(ask_relay_scan=None, ask_relay_lapsed=None),
            "unavailable (no ask relay scan recorded)",
        ),
    ],
)
def test_the_watcher_state_is_the_file_level_read_for_every_row_and_join_setting(
    fake_clock, monkeypatch, over, expected
):
    read = _read(fake_clock, {"w-001": _facts(1)}, **over)
    both = frozenset({"watcher state"})
    for join in (True, False):
        monkeypatch.setattr(view_module, "JOIN_ENABLED", join)
        for dispatch in ("w-001", "w-002"):  # matched (when joined) and unmatched
            _, view = _inspecting(fake_clock, read, both, dispatch=dispatch)
            lines = _lines(view)
            assert lines[lines.index("v watcher state") + 1] == f"  {expected}"
    _, empty = _inspecting(fake_clock, read, both, missing=("w-002",))
    assert f"  {expected}" in _lines(empty)  # a row with no dispatch id too


def test_the_watcher_state_under_last_good_is_labelled_and_without_a_read_unavailable(
    fake_clock,
):
    good = _read(
        fake_clock,
        {"w-001": _facts(1)},
        age=60,
        ask_relay_scan="2026-11-08T11:50:00Z",
        ask_relay_lapsed=False,
    )
    both = frozenset({"watcher state"})
    _, view = _inspecting(fake_clock, _failed_after(good), both, limit=LIMIT)
    lines = _lines(view)
    shown = lines[lines.index("v watcher state") + 1]
    assert shown.endswith(
        "delivery on time as of the sweep run (stale (last good, read 1m ago))"
    )
    _, none = _inspecting(
        fake_clock,
        SweepRead(state="UNAVAILABLE", reason="parse", folder=good.folder),
        both,
    )
    lines = _lines(none)
    assert (
        lines[lines.index("v watcher state") + 1]
        == f"  unavailable ({SWEEP_UNAVAILABLE})"
    )


def test_the_open_session_line_shows_for_a_joined_and_an_unjoined_row(fake_clock):
    read = _read(fake_clock, {"w-001": _facts(1)})
    for dispatch in ("w-001", "w-002"):
        _, view = _inspecting(fake_clock, read, dispatch=dispatch)
        lines = _lines(view)
        assert OPEN_SESSION_LINE in lines
        assert lines[-1].startswith("sweep rows ")  # the counts line stays last
        assert lines.index(OPEN_SESSION_LINE) == len(lines) - 2


def test_no_key_reaches_the_adapter_and_the_forbidden_prefixes_are_the_stored_copy():
    test_adapter.test_allowed_shapes_forbidden_prefixes_and_call_cap_are_the_stored_copy()


@pytest.mark.parametrize("width", (160, 116, 80))
def test_the_inspector_footer_names_the_keys_only_with_the_group_and_still_fits(
    fake_clock, width
):
    read = _read(fake_clock, {"w-001": _facts(1)})
    policy = policy_for(width, height=40)
    for show, expected in ((True, INSPECTOR_HELP_SWEEP), (False, INSPECTOR_HELP)):
        session, _ = _inspecting(fake_clock, read, show=show)
        view = _view(fake_clock, read, session, show=show)
        lines = framed_screen_lines(view, policy)
        footer = next(ln for ln in reversed(lines) if ln.strip())
        assert footer.strip() == expected
        assert "q quit" in footer and cell_len(footer) <= width
    assert cell_len(INSPECTOR_HELP_SWEEP) <= 80
    plain, grouped = (
        _view(fake_clock, read, show=False),
        _view(fake_clock, read, show=True),
    )
    assert plain.help_line == grouped.help_line  # the list footer is unchanged
