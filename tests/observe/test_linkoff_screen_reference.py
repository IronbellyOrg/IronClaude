"""The link-off questions screen is byte-identical to the one captured before R3 (T64).

With the questions on and the link switch off, the keys line stays ``QUESTIONS_KEYS_LINE`` and
``screen_lines`` at 160, 116 and 80 columns (height 40, the fake clock) equals
``golden_questions_linkoff.json``, which was generated from the code before the link change.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from superclaude.cli.observe.adapter import LiveSource
from superclaude.cli.observe.collector import Collector
from superclaude.cli.observe.render import screen_lines
from superclaude.cli.observe.terminal import resolve_policy
from superclaude.cli.observe.view import QUESTIONS_KEYS_LINE, Session, build_view
from tests.observe.conftest import (
    QRUN,
    FakeDiscover,
    FakeRunner,
    make_envelope,
    make_question_envelope,
    make_question_rows,
    make_rows,
    routed_runner_responses,
)

GOLDEN = Path(__file__).parent / "golden_questions_linkoff.json"
HEIGHT = 40
WIDTHS = (160, 116, 80)
# The shown key list (Task 15): the dropped keys (Up/Down, Esc, m, d/u) still work.
KEYS_LITERAL = "j/k move  Enter open  / filter  h hist  v view  e export  q quit"


def _view(clock, rows):
    worker = (0, json.dumps(make_envelope(make_rows(4, 1), total=4)))
    message = (0, json.dumps(make_question_envelope(rows)))
    runner = FakeRunner([], [routed_runner_responses(worker, message)])
    collector = Collector(
        LiveSource(runner, FakeDiscover([])), clock, run_id=QRUN, questions=True
    )
    return build_view(collector.run_once(), Session(), clock)


def capture(clock):
    scenarios = {
        "five": make_question_rows(5),
        "long_subject": make_question_rows(3, subject="x" * 300),
    }
    out = {}
    for name, rows in scenarios.items():
        view = _view(clock, rows)
        out[name] = {
            str(width): screen_lines(
                view, resolve_policy({}, "utf-8", {"ascii": False}, width, HEIGHT)
            )
            for width in WIDTHS
        }
    return out


def test_the_link_off_keys_line_is_the_pinned_literal(fake_clock):
    assert QUESTIONS_KEYS_LINE == KEYS_LITERAL and len(KEYS_LITERAL) == 64
    assert _view(fake_clock, make_question_rows(2)).help_line == KEYS_LITERAL


@pytest.mark.parametrize("scenario", ("five", "long_subject"))
def test_the_link_off_questions_screen_equals_the_reference(fake_clock, scenario):
    golden = json.loads(GOLDEN.read_text(encoding="utf-8"))
    assert capture(fake_clock)[scenario] == golden[scenario]


@pytest.mark.parametrize("width", WIDTHS)
def test_the_link_off_questions_screen_never_shows_a_plan_hash(fake_clock, width):
    """D-6: a run of 32 or more hexadecimal characters is not shown on the questions screen,
    with the link off as with it on; the rest of the subject stays."""
    plan_hash = "a1b2c3d4" * 8
    view = _view(
        fake_clock, make_question_rows(2, subject=f"Approve plan {plan_hash}?")
    )
    lines = screen_lines(
        view, resolve_policy({}, "utf-8", {"ascii": False}, width, HEIGHT)
    )
    assert not any(plan_hash in line for line in lines)
    assert any("Approve plan" in line for line in lines)
