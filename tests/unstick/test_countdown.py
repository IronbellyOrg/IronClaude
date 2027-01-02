"""The sender sends nothing while the client waits out a long retry time (issue 1264)."""

from __future__ import annotations

import json
import re
from datetime import timedelta
from pathlib import Path

import pytest

from superclaude.cli.engine import orca
from superclaude.cli.unstick import act as acting
from superclaude.cli.unstick.act import client_waits
from tests.sweep.test_request_loop_facts import T0

from .test_act import BUSY, KEY, KEYS, Terminal, run

SKILLS = Path(__file__).parents[1] / "skills" / "fixtures"
RETRY = SKILLS / "unstick_retry"
FOOTER = BUSY["tail"][-1]


def live(wait: str) -> str:
    """The retry line of the normal screen mode, as captured."""
    return f"✻ API error · retrying in {wait} · attempt 1/10"


def plain(wait: str) -> str:
    """The retry line of the screen-reader mode: no spinner sign, and it stands still."""
    return f"Request timed out · retrying in {wait} · attempt 7/10"


def _tail(name: str) -> list[str]:
    return json.loads((RETRY / name).read_text())["screen"]["tail"]


@pytest.mark.parametrize(
    ("tail", "age", "waits"),
    [
        ([live("36s")], 0, False),
        ([live("60s")], 0, False),
        ([live("61s")], 0, True),
        ([live("10s")], 290, True),  # the end of a long ordered wait
        ([live("5m 0s")], 0, True),
        ([live("1h")], 0, True),
        ([live("soon")], 0, True),  # a number that cannot be read
        ([live("1.5s")], 0, True),
        ([live("0s")], 290, False),
        (["✻ API error · retrying… · attempt 1/10"], 290, False),
        ([plain("37s")], 600, False),  # a left-over line that stands still
        ([plain("61s")], 0, True),
        (["* main", plain("37s")], 600, False),  # a sign on an unrelated line above
        (["✻ API error · retrying", "  in 5m 0s"], 0, True),
        (["✻ API error ·", "  retrying in 10s"], 290, True),
        (["RETRYING IN 90s"], 0, True),
        ([live("10s"), live("90s")], 0, True),
        ([live("10s"), live("soon")], 0, True),
        ([live("1m 1s")], 0, True),  # minutes and seconds are added
        ([live("1m 0s")], 0, False),
        ([plain("1m 1.5s")], 0, True),  # read in part is unreadable
        ([plain("1m 30")], 0, True),
        ([plain("60s")], 0, False),
        (["no countdown"], 9999, False),
    ],
)
def test_the_countdown_is_read(tail, age, waits):
    assert client_waits([*tail, "", FOOTER], age) is waits


def test_only_the_last_fifteen_lines_with_text_are_read():
    filler = [f"line {n}" for n in range(14)]
    spaced = [x for line in filler for x in (line, "")]
    assert client_waits([plain("90s"), "", *spaced], 0) is True  # the 15th
    assert client_waits([plain("90s"), "", *spaced, "one more"], 0) is False


@pytest.mark.parametrize(
    "name",
    [
        "probe-retry-error-after-countdown.json",
        "probe-retry-rate_limit-45-after-countdown.json",
    ],
)
def test_a_captured_finished_countdown_is_no_wait(name):
    assert client_waits(_tail(name), 290) is False


@pytest.mark.parametrize(
    ("name", "number"),
    [
        ("probe-retry-error-countdown.json", 1),
        ("probe-retry-rate_limit-45-countdown.json", 55),
        ("probe-retry-rate_limit-45-countdown-later.json", 44),
    ],
)
def test_a_captured_countdown_is_read_to_its_number(name, number):
    tail = _tail(name)
    assert client_waits(tail, 60 - number) is False
    assert client_waits(tail, 61 - number) is True


def test_the_screen_reader_capture_is_read_to_its_number(monkeypatch):
    raw = (SKILLS / "api_retry_hang" / "silent-2-hang.pty").read_bytes()
    text = re.sub(r"\x1b\[[0-9;?]*[A-Za-z]", "", raw.decode("utf-8", "replace"))
    tail = [x for x in text.replace("\r", "\n").split("\n") if x.strip()]
    assert any("retrying in 37s" in x for x in tail[-15:])
    assert client_waits(tail, 9999) is False
    monkeypatch.setattr(acting, "RETRY_WAIT_MAX_S", 36)
    assert client_waits(tail, 0) is True
    monkeypatch.setattr(acting, "RETRY_WAIT_MAX_S", 37)
    assert client_waits(tail, 9999) is False


@pytest.fixture
def term(tmp_path, monkeypatch) -> Terminal:
    fake = Terminal(tmp_path / "project")
    monkeypatch.setattr(orca, "orca_runner", fake)
    return fake


@pytest.mark.parametrize("send", [True, False], ids=["switch on", "switch off"])
def test_a_long_countdown_sends_no_key(term, tmp_path, send):
    term.screen = {**BUSY, "tail": [live("5m 0s"), *BUSY["tail"]]}
    result, state = run(term, tmp_path, send=send)
    assert (result.outcome, result.clause) == ("not_sent", "client_waits")
    assert (term.sent, state.has_step(KEY)) == ([], False)
    assert state.record().failed == frozenset({KEY})


def test_a_short_countdown_of_a_request_just_made_is_sent_to(term, tmp_path):
    # the newest request of the fixture log is at second 2800
    term.now = T0 + timedelta(seconds=2801)
    term.screen = {**BUSY, "tail": [live("36s"), *BUSY["tail"]]}
    result, _ = run(term, tmp_path)
    assert (result.outcome, term.sent) == ("resumed", KEYS)


def test_the_age_of_the_newest_request_is_added_to_a_counting_number(term, tmp_path):
    term.now = T0 + timedelta(seconds=2800 + 290)
    term.screen = {**BUSY, "tail": [live("10s"), *BUSY["tail"]]}
    result, _ = run(term, tmp_path)
    assert (result.clause, term.sent) == ("client_waits", [])
