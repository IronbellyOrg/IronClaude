"""The sweep group and its collapsible items on the rendered inspector (issue 706, stage 2,
task 9): widths 160, 116 and 80, NO_COLOR and ASCII, group present and absent, items collapsed
and expanded, the failed read, the skewed read, the open-session line and the watcher outcomes."""

from __future__ import annotations

import dataclasses

import pytest
from rich.cells import cell_len

import superclaude.cli.observe.view as view_module
from superclaude.cli.observe.sweepfile import SweepRead
from superclaude.cli.observe.view import (
    OPEN_SESSION_LINE,
    SWEEP_NO_ROW,
    SWEEP_UNAVAILABLE,
    Session,
    build_view,
)
from tests.observe.test_render import WIDTHS, framed_screen_lines, policy_for, printed
from tests.observe.test_sweep_items import _inspecting
from tests.observe.test_sweep_join import (
    LIMIT,
    RECOMMENDATION,
    _facts,
    _failed_after,
    _read,
)

BOTH = frozenset({"recommendation", "watcher state"})
# colour and glyph modes: (ascii, no_color)
MODES = ((False, False), (True, False), (False, True), (True, True))
INSPECTOR_HEIGHT = 120  # tall enough that no group line is scrolled off


@pytest.fixture(autouse=True)
def join_on(monkeypatch):
    monkeypatch.setattr(view_module, "JOIN_ENABLED", True)


def _screen(
    clock, read, width, ascii=False, no_color=False, expanded=frozenset(), **kw
):
    session, view = _inspecting(clock, read, expanded, **kw)
    policy = policy_for(width, height=INSPECTOR_HEIGHT, ascii=ascii, no_color=no_color)
    return framed_screen_lines(view, policy), view, policy


def _flat(lines):
    """The screen as words only: frames, padding and line breaks dropped."""
    return " ".join(
        "".join(ch for ch in line if ch not in "│┃║|+-─═╭╮╰╯┌┐└┘").split()
        for line in lines
    )


def _words(lines):
    return " ".join(
        " ".join(ln.replace("│", " ").replace("|", " ").split()) for ln in lines
    )


@pytest.mark.parametrize("width", WIDTHS)
@pytest.mark.parametrize("ascii, no_color", MODES)
@pytest.mark.parametrize("expanded", (frozenset(), BOTH))
def test_the_group_reads_by_text_alone_and_fits_the_width(
    fake_clock, width, ascii, no_color, expanded
):
    read = _read(fake_clock, {"w-001": _facts(1)})
    lines, view, policy = _screen(fake_clock, read, width, ascii, no_color, expanded)
    assert all(cell_len(ln) <= width for ln in lines)
    text = _words(lines)
    for needed in ("lifecycle: running", "recommendation", "watcher state"):
        assert needed in text, needed
    assert (OPEN_SESSION_LINE in text) or ("open session: cannot open" in text)
    if expanded:
        assert "v recommendation" in text and "v watcher state" in text
        assert RECOMMENDATION.split()[0] in text and "ask relay" in text
        assert "> recommendation" not in text
    else:
        assert "> recommendation (r to open)" in text
        assert "> watcher state (w to open)" in text
        assert "ask relay" not in text and RECOMMENDATION not in text.replace("  ", " ")
    shown = printed(view, policy)
    if no_color:
        assert "\x1b" not in shown  # the text is the same without colour
    if ascii:
        assert all(ord(ch) < 128 for ch in shown)


@pytest.mark.parametrize("width", WIDTHS)
@pytest.mark.parametrize("ascii, no_color", MODES)
def test_the_screen_without_the_group_has_no_sweep_item_text(
    fake_clock, width, ascii, no_color
):
    read = _read(fake_clock, {"w-001": _facts(1)})
    lines, view, _ = _screen(fake_clock, read, width, ascii, no_color, show=False)
    text = _words(lines)
    assert "recommendation" not in text and "watcher state" not in text
    assert "open session" not in text and "sweep rows" not in text
    assert view.inspector_help.startswith("Esc back")
    assert "r rec" not in view.inspector_help
    assert all(cell_len(ln) <= width for ln in lines)


@pytest.mark.parametrize("width", WIDTHS)
def test_a_failed_read_after_a_good_read_with_and_without_a_limit(fake_clock, width):
    good = _read(fake_clock, {"w-001": _facts(1)}, age=60)
    with_limit, _, _ = _screen(
        fake_clock, _failed_after(good), width, expanded=BOTH, limit=LIMIT
    )
    text = _words(with_limit)
    assert "stale (last good, read 1m ago)" in text and "join: matched" in text
    assert all(cell_len(ln) <= width for ln in with_limit)
    without, _, _ = _screen(fake_clock, _failed_after(good), width, expanded=BOTH)
    text = _words(without)
    assert SWEEP_UNAVAILABLE in text and "last good" not in text.split("sweep file")[-1]
    assert "join: matched" not in text
    assert all(cell_len(ln) <= width for ln in without)


@pytest.mark.parametrize("width", WIDTHS)
def test_a_skewed_read_says_so_and_still_joins(fake_clock, width):
    read = _read(fake_clock, {"w-001": _facts(1)}, age=-3600)
    lines, _, _ = _screen(fake_clock, read, width, expanded=BOTH)
    text = _words(lines)
    assert "clock skew" in text and "join: matched" in text
    assert all(cell_len(ln) <= width for ln in lines)


@pytest.mark.parametrize("width", WIDTHS)
def test_the_unmatched_row_reads_unknown_under_the_open_recommendation(
    fake_clock, width
):
    read = _read(fake_clock, {"w-001": _facts(1)})
    lines, _, _ = _screen(fake_clock, read, width, expanded=BOTH, dispatch="w-002")
    text = _words(lines)
    assert (
        "join: " + SWEEP_NO_ROW in text
        and "v recommendation sweep: " + SWEEP_NO_ROW in text
    )
    assert OPEN_SESSION_LINE.split(":")[0] in text  # for an unjoined row too


@pytest.mark.parametrize("width", WIDTHS)
@pytest.mark.parametrize(
    "over, expected",
    [
        (
            dict(ask_relay_scan="2026-11-08T11:50:00Z", ask_relay_lapsed=False),
            "on time as of the sweep run",
        ),
        (
            dict(ask_relay_scan="2026-11-08T11:50:00Z", ask_relay_lapsed=True),
            "overdue as of the sweep run",
        ),
        (
            dict(ask_relay_scan="2026-11-08T11:50:00Z", ask_relay_lapsed=None),
            "delivery state unknown",
        ),
        (
            dict(ask_relay_scan=None, ask_relay_lapsed=None),
            "no ask relay scan recorded",
        ),
    ],
)
def test_the_four_watcher_state_outcomes_render(fake_clock, width, over, expected):
    read = _read(fake_clock, {"w-001": _facts(1)}, **over)
    lines, _, _ = _screen(
        fake_clock, read, width, expanded=frozenset({"watcher state"})
    )
    assert expected in _words(lines)
    assert all(cell_len(ln) <= width for ln in lines)


def test_the_helpers_are_not_confused_by_the_dataclass_import():
    assert dataclasses.is_dataclass(SweepRead) and Session().expanded == frozenset()
    assert build_view  # imported for the module's own type checks
